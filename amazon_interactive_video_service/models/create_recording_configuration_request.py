from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict
from .rendition_configuration import RenditionConfiguration, RenditionConfigurationDict
from .thumbnail_configuration import ThumbnailConfiguration, ThumbnailConfigurationDict


class CreateRecordingConfigurationRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Recording-configuration name. The value does not need to be unique."""

    destination_configuration: DestinationConfiguration = Field(alias="destinationConfiguration")
    tags: Optional[dict[str, str]] = UNSET
    """Array of 1-50 maps, each of the form string:string (key:value). See Best practices and strategies in Tagging
    Amazon Web Services Resources and Tag Editor for details, including restrictions that apply to tags and "Tag naming
    limits and requirements"; Amazon IVS has no service-specific constraints beyond what is documented there."""

    thumbnail_configuration: Optional[ThumbnailConfiguration] = Field(default=UNSET, alias="thumbnailConfiguration")
    recording_reconnect_window_seconds: Optional[int] = Field(default=UNSET, alias="recordingReconnectWindowSeconds")
    """If a broadcast disconnects and then reconnects within the specified interval, the multiple streams will be
    considered a single broadcast and merged together. Default: 0."""

    rendition_configuration: Optional[RenditionConfiguration] = Field(default=UNSET, alias="renditionConfiguration")


class CreateRecordingConfigurationRequestDict(TypedDict):
    name: NotRequired[str]
    destination_configuration: DestinationConfigurationDict
    tags: NotRequired[dict[str, str]]
    thumbnail_configuration: NotRequired[ThumbnailConfigurationDict]
    recording_reconnect_window_seconds: NotRequired[int]
    rendition_configuration: NotRequired[RenditionConfigurationDict]
