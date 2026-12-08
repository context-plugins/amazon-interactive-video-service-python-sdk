from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .playback_restriction_policy_summary import PlaybackRestrictionPolicySummary, PlaybackRestrictionPolicySummaryDict


class ListPlaybackRestrictionPoliciesResponse(SdkBaseModel):
    playback_restriction_policies: list[PlaybackRestrictionPolicySummary] = Field(alias="playbackRestrictionPolicies")
    """List of the matching policies."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more channels than maxResults, use nextToken in the request to get the next set."""


class ListPlaybackRestrictionPoliciesResponseDict(TypedDict):
    playback_restriction_policies: list[PlaybackRestrictionPolicySummaryDict]
    next_token: NotRequired[str]
