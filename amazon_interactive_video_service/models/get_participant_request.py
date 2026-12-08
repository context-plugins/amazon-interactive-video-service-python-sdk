from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetParticipantRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """Stage ARN."""

    session_id: str = Field(alias="sessionId")
    """ID of a session within the stage."""

    participant_id: str = Field(alias="participantId")
    """Unique identifier for the participant. This is assigned by IVS and returned by CreateParticipantToken."""


class GetParticipantRequestDict(TypedDict):
    stage_arn: str
    session_id: str
    participant_id: str
