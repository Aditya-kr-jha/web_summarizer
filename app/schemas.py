# Pydantic models
from pydantic import BaseModel, HttpUrl


class SummarizeRequest(BaseModel):
    url: HttpUrl
    max_length: int = 150


class SummarizeResponse(BaseModel):
    url: str
    title: str
    summary: str
    word_count: int
