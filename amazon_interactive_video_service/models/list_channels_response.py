from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_summary import ChannelSummary, ChannelSummaryDict


class ListChannelsResponse(SdkBaseModel):
    channels: list[ChannelSummary]
    """List of the matching channels."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more channels than maxResults, use nextToken in the request to get the next set."""


class ListChannelsResponseDict(TypedDict):
    channels: list[ChannelSummaryDict]
    next_token: NotRequired[str]
