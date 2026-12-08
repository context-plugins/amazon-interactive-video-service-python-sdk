from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_tailor_playback_configuration import MediaTailorPlaybackConfiguration, MediaTailorPlaybackConfigurationDict
from .post_roll_configuration import PostRollConfiguration, PostRollConfigurationDict


class CreateAdConfigurationRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Ad configuration name. Defaults to “”."""

    media_tailor_playback_configurations: list[MediaTailorPlaybackConfiguration] = Field(
        alias="mediaTailorPlaybackConfigurations"
    )
    """List of integration configurations with MediaTailor resources. The first item in the list is the default playback
    configuration used for the ad configuration. To select a different configuration per viewing session, see Generate
    and Sign IVS Playback Tokens."""

    post_roll_configuration: Optional[PostRollConfiguration] = Field(default=UNSET, alias="postRollConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """Array of 1-50 maps, each of the form string:string (key:value). See Best practices and strategies in Tagging
    Amazon Web Services Resources and Tag Editor for details, including restrictions that apply to tags and "Tag naming
    limits and requirements"; Amazon IVS has no service-specific constraints beyond what is documented there."""


class CreateAdConfigurationRequestDict(TypedDict):
    name: NotRequired[str]
    media_tailor_playback_configurations: list[MediaTailorPlaybackConfigurationDict]
    post_roll_configuration: NotRequired[PostRollConfigurationDict]
    tags: NotRequired[dict[str, str]]
