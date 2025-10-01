import logging

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException

from app.schemas import SummarizeRequest, SummarizeResponse
from app.utils import (
    fetch_webpage_content,
    extract_text_from_html,
    generate_summary,
)

# Module logger
logger = logging.getLogger(__name__)

app = FastAPI(title="FastAPI Health Check")


@app.get("/", tags=["root"])
def read_root():
    return {"message": "FastAPI is running"}


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}


@app.post("/summarize", response_model=SummarizeResponse, tags=["summarize"])
async def summarize_webpage(request: SummarizeRequest):
    """
    Summarize a web page using OpenAI via helpers in `app/utils.py`.
    """
    try:
        # Fetch webpage content
        webpage_content = await fetch_webpage_content(str(request.url))

        # Extract text from HTML
        extracted_text = extract_text_from_html(webpage_content["html"])
        if not extracted_text.strip():
            raise HTTPException(
                status_code=400, detail="No text content found on the webpage"
            )

        # Generate summary
        summary = await generate_summary(extracted_text, request.max_length)

        return SummarizeResponse(
            url=str(request.url),
            title=webpage_content["title"],
            summary=summary,
            word_count=len(summary.split()),
        )

    except httpx.HTTPError as e:
        logger.error(f"HTTP error fetching {request.url}: {e}")
        raise HTTPException(status_code=400, detail=f"Failed to fetch webpage: {e}")
    except Exception as e:
        logger.error(f"Error summarizing {request.url}: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {e}")


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
