from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_participant_recording_configuration import (
    AutoParticipantRecordingConfiguration,
    AutoParticipantRecordingConfigurationDict,
)
from .stage_endpoints import StageEndpoints, StageEndpointsDict


class Stage(SdkBaseModel):
    arn: str
    """Stage ARN."""

    name: Optional[str] = UNSET
    """Stage name."""

    active_session_id: Optional[str] = Field(default=UNSET, alias="activeSessionId")
    """ID of the active session within the stage."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""

    auto_participant_recording_configuration: Optional[AutoParticipantRecordingConfiguration] = Field(
        default=UNSET, alias="autoParticipantRecordingConfiguration"
    )
    endpoints: Optional[StageEndpoints] = UNSET


class StageDict(TypedDict):
    arn: str
    name: NotRequired[str]
    active_session_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    auto_participant_recording_configuration: NotRequired[AutoParticipantRecordingConfigurationDict]
    endpoints: NotRequired[StageEndpointsDict]
