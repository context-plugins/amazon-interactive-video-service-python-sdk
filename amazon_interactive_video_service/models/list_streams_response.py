from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_summary import StreamSummary, StreamSummaryDict


class ListStreamsResponse(SdkBaseModel):
    streams: list[StreamSummary]
    """List of streams."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more streams than maxResults, use nextToken in the request to get the next set."""


class ListStreamsResponseDict(TypedDict):
    streams: list[StreamSummaryDict]
    next_token: NotRequired[str]
