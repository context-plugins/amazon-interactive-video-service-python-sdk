from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParticipantReplica(SdkBaseModel):
    source_stage_arn: str = Field(alias="sourceStageArn")
    """ARN of the stage from which this participant is replicated."""

    participant_id: str = Field(alias="participantId")
    """Participant ID of the publisher that will be replicated. This is assigned by IVS and returned by
    CreateParticipantToken or the jti (JWT ID) used to create a self signed token."""

    source_session_id: str = Field(alias="sourceSessionId")
    """ID of the session within the source stage."""

    destination_stage_arn: str = Field(alias="destinationStageArn")
    """ARN of the stage where the participant is replicated."""

    destination_session_id: str = Field(alias="destinationSessionId")
    """ID of the session within the destination stage."""

    replication_state: str = Field(alias="replicationState")
    """Replica’s current replication state."""


class ParticipantReplicaDict(TypedDict):
    source_stage_arn: str
    participant_id: str
    source_session_id: str
    destination_stage_arn: str
    destination_session_id: str
    replication_state: str
