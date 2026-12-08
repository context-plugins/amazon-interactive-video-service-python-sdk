from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MediaTailorPlaybackConfiguration(SdkBaseModel):
    playback_configuration_arn: Optional[str] = Field(default=UNSET, alias="playbackConfigurationArn")
    """ARN of the customer-created EMT PlaybackConfiguration resource in the same region and account."""


class MediaTailorPlaybackConfigurationDict(TypedDict):
    playback_configuration_arn: NotRequired[str]
