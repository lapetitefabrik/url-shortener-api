"""
URL Shortener API - Data models for URL operations

Pydantic models for request/response validation.
"""

from pydantic import BaseModel, HttpUrl, Field
from typing import Optional
from datetime import datetime


class URLCreateRequest(BaseModel):
    """
    Request model for creating a short URL.
    
    Attributes:
        original_url: The original URL to be shortened (must be a valid HTTP/HTTPS URL)
    """
    original_url: HttpUrl = Field(
        ...,
        description="The original URL to shorten",
        examples=["https://example.com/very/long/url"]
    )


class URLResponse(BaseModel):
    """
    Response model for short URL creation.
    
    Attributes:
        short_id: Unique identifier for the short URL
        short_url: The complete short URL
        original_url: The original URL that was shortened
        created_at: Timestamp when the short URL was created
    """
    short_id: str = Field(
        ...,
        description="Unique short identifier",
        examples=["abc123def"]
    )
    short_url: HttpUrl = Field(
        ...,
        description="The complete short URL",
        examples=["https://links.bs.team/abc123def"]
    )
    original_url: HttpUrl = Field(
        ...,
        description="The original URL",
        examples=["https://example.com/very/long/url"]
    )
    created_at: str = Field(
        ...,
        description="Creation timestamp in ISO format",
        examples=["2024-01-15T10:30:00Z"]
    )


class URLRecord(BaseModel):
    """
    Internal model representing a URL record in the database.
    
    Attributes:
        id: Database record ID (from Grist)
        short_id: Unique short identifier
        original_url: The original URL
        short_url: The complete short URL
        created_at: Creation timestamp
        clicks: Number of times the URL has been accessed
    """
    id: Optional[str] = None
    short_id: str
    original_url: str
    short_url: str
    created_at: str
    clicks: int = 0


class URLStatsResponse(BaseModel):
    """
    Response model for URL statistics.
    
    Attributes:
        short_id: Unique short identifier
        original_url: The original URL
        short_url: The complete short URL
        created_at: Creation timestamp
        clicks: Number of clicks/accesses
    """
    short_id: str
    original_url: str
    short_url: str
    created_at: str
    clicks: int = 0
