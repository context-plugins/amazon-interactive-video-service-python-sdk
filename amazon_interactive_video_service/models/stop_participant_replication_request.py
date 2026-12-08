from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopParticipantReplicationRequest(SdkBaseModel):
    source_stage_arn: str = Field(alias="sourceStageArn")
    """ARN of the stage where the participant is publishing."""

    destination_stage_arn: str = Field(alias="destinationStageArn")
    """ARN of the stage where the participant has been replicated."""

    participant_id: str = Field(alias="participantId")
    """Participant ID of the publisher that has been replicated. This is assigned by IVS and returned by
    CreateParticipantToken or the jti (JWT ID) used to create a self signed token."""


class StopParticipantReplicationRequestDict(TypedDict):
    source_stage_arn: str
    destination_stage_arn: str
    participant_id: str
