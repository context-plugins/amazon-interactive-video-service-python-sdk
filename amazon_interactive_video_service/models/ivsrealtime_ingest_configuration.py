from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ingest_protocol import IngestProtocolOrStr
from .redundant_ingest_credential import RedundantIngestCredential, RedundantIngestCredentialDict


class IvsrealtimeIngestConfiguration(SdkBaseModel):
    name: Optional[str] = UNSET
    """Ingest name"""

    arn: str
    """Ingest configuration ARN."""

    ingest_protocol: IngestProtocolOrStr = Field(alias="ingestProtocol")
    """Type of ingest protocol that the user employs for broadcasting."""

    stream_key: str = Field(alias="streamKey")
    """Ingest-key value for the RTMP(S) protocol."""

    stage_arn: str = Field(alias="stageArn")
    """ARN of the stage with which the IngestConfiguration is associated."""

    participant_id: str = Field(alias="participantId")
    """ID of the participant within the stage."""

    state: str
    """State of the ingest configuration. It is ACTIVE if a publisher currently is publishing to the stage associated
    with the ingest configuration."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """Customer-assigned name to help identify the participant using the IngestConfiguration; this can be used to link a
    participant to a user in the customer’s own systems. This can be any UTF-8 encoded text. This field is exposed to
    all stage participants and should not be used for personally identifying, confidential, or sensitive information."""

    redundant_ingest: Optional[bool] = Field(default=UNSET, alias="redundantIngest")
    """Indicates whether redundant ingest is enabled for the ingest configuration."""

    redundant_ingest_credentials: Optional[list[RedundantIngestCredential]] = Field(
        default=UNSET, alias="redundantIngestCredentials"
    )
    """A list of redundant ingest credentials, present only when redundantIngest is set to true. See Redundant Ingest in
    IVS RTMP Publishing for details."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to to store in the IngestConfiguration and attach to a stage. Map keys and values
    can contain UTF-8 encoded text. The maximum length of this field is 1 KB total. This field is exposed to all stage
    participants and should not be used for personally identifying, confidential, or sensitive information."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class IvsrealtimeIngestConfigurationDict(TypedDict):
    name: NotRequired[str]
    arn: str
    ingest_protocol: IngestProtocolOrStr
    stream_key: str
    stage_arn: str
    participant_id: str
    state: str
    user_id: NotRequired[str]
    redundant_ingest: NotRequired[bool]
    redundant_ingest_credentials: NotRequired[list[RedundantIngestCredentialDict]]
    attributes: NotRequired[dict[str, str]]
    tags: NotRequired[dict[str, str]]
