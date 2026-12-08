from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_session_summary import StreamSessionSummary, StreamSessionSummaryDict


class ListStreamSessionsResponse(SdkBaseModel):
    stream_sessions: list[StreamSessionSummary] = Field(alias="streamSessions")
    """List of stream sessions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more streams than maxResults, use nextToken in the request to get the next set."""


class ListStreamSessionsResponseDict(TypedDict):
    stream_sessions: list[StreamSessionSummaryDict]
    next_token: NotRequired[str]
