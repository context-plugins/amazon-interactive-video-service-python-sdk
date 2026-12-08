from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_participant_recording_configuration import (
    AutoParticipantRecordingConfiguration,
    AutoParticipantRecordingConfigurationDict,
)


class UpdateStageRequest(SdkBaseModel):
    arn: str
    """ARN of the stage to be updated."""

    name: Optional[str] = UNSET
    """Name of the stage to be updated."""

    auto_participant_recording_configuration: Optional[AutoParticipantRecordingConfiguration] = Field(
        default=UNSET, alias="autoParticipantRecordingConfiguration"
    )


class UpdateStageRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    auto_participant_recording_configuration: NotRequired[AutoParticipantRecordingConfigurationDict]
