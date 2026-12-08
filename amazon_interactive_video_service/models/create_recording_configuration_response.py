from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recording_configuration import RecordingConfiguration, RecordingConfigurationDict


class CreateRecordingConfigurationResponse(SdkBaseModel):
    recording_configuration: Optional[RecordingConfiguration] = Field(default=UNSET, alias="recordingConfiguration")


class CreateRecordingConfigurationResponseDict(TypedDict):
    recording_configuration: NotRequired[RecordingConfigurationDict]
