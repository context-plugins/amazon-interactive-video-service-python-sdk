from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.protocol import ProtocolOrStr


class Participant(SdkBaseModel):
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

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to encode into the token and attach to a stage. Map keys and values can contain
    UTF-8 encoded text. The maximum length of this field is 1 KB total. This field is exposed to all stage participants
    and should not be used for personally identifying, confidential, or sensitive information."""

    published: Optional[bool] = UNSET
    """Whether the participant ever published to the stage session."""

    isp_name: Optional[str] = Field(default=UNSET, alias="ispName")
    """The participant’s Internet Service Provider."""

    os_name: Optional[str] = Field(default=UNSET, alias="osName")
    """The participant’s operating system."""

    os_version: Optional[str] = Field(default=UNSET, alias="osVersion")
    """The participant’s operating system version."""

    browser_name: Optional[str] = Field(default=UNSET, alias="browserName")
    """The participant’s browser."""

    browser_version: Optional[str] = Field(default=UNSET, alias="browserVersion")
    """The participant’s browser version."""

    sdk_version: Optional[str] = Field(default=UNSET, alias="sdkVersion")
    """The participant’s SDK version."""

    recording_s3_bucket_name: Optional[str] = Field(default=UNSET, alias="recordingS3BucketName")
    """Name of the S3 bucket to where the participant is being recorded, if individual participant recording is enabled,
    or "" (empty string), if recording is not enabled."""

    recording_s3_prefix: Optional[str] = Field(default=UNSET, alias="recordingS3Prefix")
    """S3 prefix of the S3 bucket where the participant is being recorded, if individual participant recording is
    enabled, or "" (empty string), if recording is not enabled. If individual participant recording merge is enabled,
    and if a stage publisher disconnects from a stage and then reconnects, IVS tries to record to the same S3 prefix as
    the previous session. See Merge Fragmented Individual Participant Recordings."""

    recording_state: Optional[str] = Field(default=UNSET, alias="recordingState")
    """The participant’s recording state."""

    protocol: Optional[ProtocolOrStr] = UNSET
    """Type of ingest protocol that the participant employs for broadcasting."""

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


class ParticipantDict(TypedDict):
    participant_id: NotRequired[str]
    user_id: NotRequired[str]
    state: NotRequired[str]
    first_join_time: NotRequired[RFC3339DateTime]
    attributes: NotRequired[dict[str, str]]
    published: NotRequired[bool]
    isp_name: NotRequired[str]
    os_name: NotRequired[str]
    os_version: NotRequired[str]
    browser_name: NotRequired[str]
    browser_version: NotRequired[str]
    sdk_version: NotRequired[str]
    recording_s3_bucket_name: NotRequired[str]
    recording_s3_prefix: NotRequired[str]
    recording_state: NotRequired[str]
    protocol: NotRequired[ProtocolOrStr]
    replication_type: NotRequired[str]
    replication_state: NotRequired[str]
    source_stage_arn: NotRequired[str]
    source_session_id: NotRequired[str]
    redundant_ingest: NotRequired[bool]
    ingest_configuration_arn: NotRequired[str]
