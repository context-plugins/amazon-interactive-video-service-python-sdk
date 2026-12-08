from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.media_type import MediaTypeOrStr
from .participant_recording_hls_configuration import (
    ParticipantRecordingHlsConfiguration,
    ParticipantRecordingHlsConfigurationDict,
)
from .participant_thumbnail_configuration import (
    ParticipantThumbnailConfiguration,
    ParticipantThumbnailConfigurationDict,
)


class AutoParticipantRecordingConfiguration(SdkBaseModel):
    storage_configuration_arn: str = Field(alias="storageConfigurationArn")
    """ARN of the StorageConfiguration resource to use for individual participant recording. Default: "" (empty string,
    no storage configuration is specified). Individual participant recording cannot be started unless a storage
    configuration is specified, when a Stage is created or updated. To disable individual participant recording, set
    this to ""; other fields in this object will get reset to their defaults when sending ""."""

    media_types: Optional[list[MediaTypeOrStr]] = Field(default=UNSET, alias="mediaTypes")
    """Types of media to be recorded. Default: AUDIO_VIDEO."""

    thumbnail_configuration: Optional[ParticipantThumbnailConfiguration] = Field(
        default=UNSET, alias="thumbnailConfiguration"
    )
    recording_reconnect_window_seconds: Optional[int] = Field(default=UNSET, alias="recordingReconnectWindowSeconds")
    """If a stage publisher disconnects and then reconnects within the specified interval, the multiple recordings will
    be considered a single recording and merged together. The default value is 0, which disables merging."""

    hls_configuration: Optional[ParticipantRecordingHlsConfiguration] = Field(default=UNSET, alias="hlsConfiguration")
    record_participant_replicas: Optional[bool] = Field(default=UNSET, alias="recordParticipantReplicas")
    """Optional field to disable replica participant recording. If this is set to false when a participant is a replica,
    replica participants are not recorded. Default: true."""


class AutoParticipantRecordingConfigurationDict(TypedDict):
    storage_configuration_arn: str
    media_types: NotRequired[list[MediaTypeOrStr]]
    thumbnail_configuration: NotRequired[ParticipantThumbnailConfigurationDict]
    recording_reconnect_window_seconds: NotRequired[int]
    hls_configuration: NotRequired[ParticipantRecordingHlsConfigurationDict]
    record_participant_replicas: NotRequired[bool]
