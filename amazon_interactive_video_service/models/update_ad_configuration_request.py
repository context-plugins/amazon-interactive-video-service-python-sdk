from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_tailor_playback_configuration import MediaTailorPlaybackConfiguration, MediaTailorPlaybackConfigurationDict
from .post_roll_configuration import PostRollConfiguration, PostRollConfigurationDict


class UpdateAdConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the ad configuration to be updated."""

    name: Optional[str] = UNSET
    """Ad configuration name. The value does not need to be unique."""

    media_tailor_playback_configurations: Optional[list[MediaTailorPlaybackConfiguration]] = Field(
        default=UNSET, alias="mediaTailorPlaybackConfigurations"
    )
    """List of integration configurations with MediaTailor resources. The first item in the list is the default playback
    configuration used for the ad configuration. To select a different configuration per viewing session, see Generate
    and Sign IVS Playback Tokens."""

    post_roll_configuration: Optional[PostRollConfiguration] = Field(default=UNSET, alias="postRollConfiguration")


class UpdateAdConfigurationRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    media_tailor_playback_configurations: NotRequired[list[MediaTailorPlaybackConfigurationDict]]
    post_roll_configuration: NotRequired[PostRollConfigurationDict]
