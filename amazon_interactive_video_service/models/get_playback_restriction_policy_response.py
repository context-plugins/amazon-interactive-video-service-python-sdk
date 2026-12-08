from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .playback_restriction_policy import PlaybackRestrictionPolicy, PlaybackRestrictionPolicyDict


class GetPlaybackRestrictionPolicyResponse(SdkBaseModel):
    playback_restriction_policy: Optional[PlaybackRestrictionPolicy] = Field(
        default=UNSET, alias="playbackRestrictionPolicy"
    )


class GetPlaybackRestrictionPolicyResponseDict(TypedDict):
    playback_restriction_policy: NotRequired[PlaybackRestrictionPolicyDict]
