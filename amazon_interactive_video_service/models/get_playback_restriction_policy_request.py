from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPlaybackRestrictionPolicyRequest(SdkBaseModel):
    arn: str
    """ARN of the playback restriction policy to be returned."""


class GetPlaybackRestrictionPolicyRequestDict(TypedDict):
    arn: str
