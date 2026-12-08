from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePlaybackRestrictionPolicyRequest(SdkBaseModel):
    arn: str
    """ARN of the playback restriction policy to be deleted."""


class DeletePlaybackRestrictionPolicyRequestDict(TypedDict):
    arn: str
