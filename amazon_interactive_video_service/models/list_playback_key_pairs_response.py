from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .playback_key_pair_summary import PlaybackKeyPairSummary, PlaybackKeyPairSummaryDict


class ListPlaybackKeyPairsResponse(SdkBaseModel):
    key_pairs: list[PlaybackKeyPairSummary] = Field(alias="keyPairs")
    """List of key pairs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more key pairs than maxResults, use nextToken in the request to get the next set."""


class ListPlaybackKeyPairsResponseDict(TypedDict):
    key_pairs: list[PlaybackKeyPairSummaryDict]
    next_token: NotRequired[str]
