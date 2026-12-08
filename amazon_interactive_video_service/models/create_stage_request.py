from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_participant_recording_configuration import (
    AutoParticipantRecordingConfiguration,
    AutoParticipantRecordingConfigurationDict,
)
from .participant_token_configuration import ParticipantTokenConfiguration, ParticipantTokenConfigurationDict


class CreateStageRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Optional name that can be specified for the stage being created."""

    participant_token_configurations: Optional[list[ParticipantTokenConfiguration]] = Field(
        default=UNSET, alias="participantTokenConfigurations"
    )
    """Array of participant token configuration objects to attach to the new stage."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""

    auto_participant_recording_configuration: Optional[AutoParticipantRecordingConfiguration] = Field(
        default=UNSET, alias="autoParticipantRecordingConfiguration"
    )


class CreateStageRequestDict(TypedDict):
    name: NotRequired[str]
    participant_token_configurations: NotRequired[list[ParticipantTokenConfigurationDict]]
    tags: NotRequired[dict[str, str]]
    auto_participant_recording_configuration: NotRequired[AutoParticipantRecordingConfigurationDict]
