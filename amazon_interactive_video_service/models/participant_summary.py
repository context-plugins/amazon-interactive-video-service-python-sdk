from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ParticipantSummary(SdkBaseModel):
    participant_id: Optional[str] = Field(default=UNSET, alias="participantId")
    """Unique identifier for this participant, assigned by IVS."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """Customer-assigned name to help identify the token; this can be used to link a participant to a user in the
    customer’s own systems. This can be any UTF-8 encoded text. This field is exposed to all stage participants and
    should not be used for personally identifying, confidential, or sensitive information."""

    state: Optional[str] = UNSET
    """Whether the participant is connected to or disconnected from the stage."""

    first_join_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstJoinTime")
    """ISO 8601 timestamp (returned as a string) when the participant first joined the stage session."""

    published: Optional[bool] = UNSET
    """Whether the participant ever published to the stage session."""

    recording_state: Optional[str] = Field(default=UNSET, alias="recordingState")
    """The participant’s recording state."""

    replication_type: Optional[str] = Field(default=UNSET, alias="replicationType")
    """Indicates if the participant has been replicated to another stage or is a replica from another stage. Default:
    NONE."""

    replication_state: Optional[str] = Field(default=UNSET, alias="replicationState")
    """The participant's replication state."""

    source_stage_arn: Optional[str] = Field(default=UNSET, alias="sourceStageArn")
    """Source stage ARN from which this participant is replicated, if replicationType is REPLICA."""

    source_session_id: Optional[str] = Field(default=UNSET, alias="sourceSessionId")
    """ID of the session within the source stage, if replicationType is REPLICA."""

    redundant_ingest: Optional[bool] = Field(default=UNSET, alias="redundantIngest")
    """Indicates whether redundant ingest is enabled for the participant."""

    ingest_configuration_arn: Optional[str] = Field(default=UNSET, alias="ingestConfigurationArn")
    """The participant’s ingest configuration."""


class ParticipantSummaryDict(TypedDict):
    participant_id: NotRequired[str]
    user_id: NotRequired[str]
    state: NotRequired[str]
    first_join_time: NotRequired[RFC3339DateTime]
    published: NotRequired[bool]
    recording_state: NotRequired[str]
    replication_type: NotRequired[str]
    replication_state: NotRequired[str]
    source_stage_arn: NotRequired[str]
    source_session_id: NotRequired[str]
    redundant_ingest: NotRequired[bool]
    ingest_configuration_arn: NotRequired[str]
