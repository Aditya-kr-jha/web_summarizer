# python
import logging
from typing import Dict

import httpx
from bs4 import BeautifulSoup
from fastapi import HTTPException
from openai import OpenAI
from starlette.concurrency import run_in_threadpool

from app.config import Settings


settings = Settings()
logger = logging.getLogger(__name__)
client = OpenAI(api_key=settings.OPENAI_API_KEY)

async def fetch_webpage_content(url: str) -> Dict[str, str]:
    """
    Fetch webpage content using httpx and parse the title.
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/91.0.4472.124 Safari/537.36"
        )
    }

    async with httpx.AsyncClient(timeout=settings.REQUEST_TIMEOUT) as http_client:
        response = await http_client.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        title = (
            soup.title.string.strip()
            if soup.title and soup.title.string
            else "No title found"
        )

        return {"html": response.text, "title": title}


def extract_text_from_html(html_content: str) -> str:
    """
    Extract readable text from html, removing noise.
    """
    soup = BeautifulSoup(html_content, "html.parser")

    # Remove script/style and common layout elements
    for tag in soup(["script", "style", "nav", "header", "footer", "aside"]):
        tag.decompose()

    # Prefer main content areas
    main_content = (
        soup.find("main")
        or soup.find("article")
        or soup.find("div", class_="content")
        or soup.body
    )

    text = main_content.get_text() if main_content else soup.get_text()

    # Normalize whitespace
    lines = (line.strip() for line in text.splitlines())
    chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
    text = " ".join(chunk for chunk in chunks if chunk)

    # Keep it bounded
    max_chars = 8000
    if len(text) > max_chars:
        text = text[:max_chars] + "..."

    return text


async def generate_summary(text: str, max_length: int = 150) -> str:
    """
    Summarize text using the OpenAI Responses API without blocking the event loop.
    Uses Starlette's threadpool helper for ASGI-friendly behavior.
    """
    try:
        prompt = (
            "You create concise, informative summaries of web content.\n\n"
            f"Please provide a concise summary of the following text in approximately "
            f"{max_length} words. Focus on the main points and key information:\n\n{text}"
        )

        response = await run_in_threadpool(
            client.responses.create,
            model=settings.OPENAI_MODEL,
            input=prompt,
        )

        print(response.output_text.strip())

        return response.output_text.strip()

    except Exception as e:
        logger.error(f"OpenAI API error: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to generate summary: {e}")
