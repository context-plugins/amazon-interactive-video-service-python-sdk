from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_key_summary import StreamKeySummary, StreamKeySummaryDict


class ListStreamKeysResponse(SdkBaseModel):
    stream_keys: list[StreamKeySummary] = Field(alias="streamKeys")
    """List of stream keys."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more stream keys than maxResults, use nextToken in the request to get the next set."""


class ListStreamKeysResponseDict(TypedDict):
    stream_keys: list[StreamKeySummaryDict]
    next_token: NotRequired[str]
