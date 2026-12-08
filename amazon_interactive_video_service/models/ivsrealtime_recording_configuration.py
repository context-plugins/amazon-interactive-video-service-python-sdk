from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .composition_recording_hls_configuration import (
    CompositionRecordingHlsConfiguration,
    CompositionRecordingHlsConfigurationDict,
)


class IvsrealtimeRecordingConfiguration(SdkBaseModel):
    hls_configuration: Optional[CompositionRecordingHlsConfiguration] = Field(default=UNSET, alias="hlsConfiguration")
    format: Optional[str] = UNSET
    """The recording format for storing a recording in Amazon S3."""


class IvsrealtimeRecordingConfigurationDict(TypedDict):
    hls_configuration: NotRequired[CompositionRecordingHlsConfigurationDict]
    format: NotRequired[str]
