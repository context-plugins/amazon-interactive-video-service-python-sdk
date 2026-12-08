from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .composition_thumbnail_configuration import (
    CompositionThumbnailConfiguration,
    CompositionThumbnailConfigurationDict,
)
from .ivsrealtime_recording_configuration import (
    IvsrealtimeRecordingConfiguration,
    IvsrealtimeRecordingConfigurationDict,
)


class IvsrealtimeS3DestinationConfiguration(SdkBaseModel):
    storage_configuration_arn: str = Field(alias="storageConfigurationArn")
    """ARN of the StorageConfiguration where recorded videos will be stored."""

    encoder_configuration_arns: list[str] = Field(alias="encoderConfigurationArns")
    """ARNs of the EncoderConfiguration resource. The encoder configuration and stage resources must be in the same AWS
    account and region."""

    recording_configuration: Optional[IvsrealtimeRecordingConfiguration] = Field(
        default=UNSET, alias="recordingConfiguration"
    )
    thumbnail_configurations: Optional[list[CompositionThumbnailConfiguration]] = Field(
        default=UNSET, alias="thumbnailConfigurations"
    )
    """A complex type that allows you to enable/disable the recording of thumbnails for a Composition and modify the
    interval at which thumbnails are generated for the live session."""


class IvsrealtimeS3DestinationConfigurationDict(TypedDict):
    storage_configuration_arn: str
    encoder_configuration_arns: list[str]
    recording_configuration: NotRequired[IvsrealtimeRecordingConfigurationDict]
    thumbnail_configurations: NotRequired[list[CompositionThumbnailConfigurationDict]]
