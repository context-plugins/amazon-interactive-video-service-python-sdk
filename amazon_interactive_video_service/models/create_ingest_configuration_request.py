from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ingest_protocol_create_ingest_configuration_request import (
    IngestProtocolCreateIngestConfigurationRequestOrStr,
)


class CreateIngestConfigurationRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Optional name that can be specified for the IngestConfiguration being created."""

    stage_arn: Optional[str] = Field(default=UNSET, alias="stageArn")
    """ARN of the stage with which the IngestConfiguration is associated."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """Customer-assigned name to help identify the participant using the IngestConfiguration; this can be used to link a
    participant to a user in the customer’s own systems. This can be any UTF-8 encoded text. This field is exposed to
    all stage participants and should not be used for personally identifying, confidential, or sensitive information."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to store in the IngestConfiguration and attach to a stage. Map keys and values
    can contain UTF-8 encoded text. The maximum length of this field is 1 KB total. This field is exposed to all stage
    participants and should not be used for personally identifying, confidential, or sensitive information."""

    ingest_protocol: IngestProtocolCreateIngestConfigurationRequestOrStr = Field(alias="ingestProtocol")
    """Type of ingest protocol that the user employs to broadcast. If this is set to RTMP, insecureIngest must be set to
    true."""

    insecure_ingest: Optional[bool] = Field(default=UNSET, alias="insecureIngest")
    """Whether the stage allows insecure RTMP ingest. This must be set to true, if ingestProtocol is set to RTMP.
    Default: false."""

    redundant_ingest: Optional[bool] = Field(default=UNSET, alias="redundantIngest")
    """Indicates whether redundant ingest is enabled for the ingest configuration. Default: false."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class CreateIngestConfigurationRequestDict(TypedDict):
    name: NotRequired[str]
    stage_arn: NotRequired[str]
    user_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    ingest_protocol: IngestProtocolCreateIngestConfigurationRequestOrStr
    insecure_ingest: NotRequired[bool]
    redundant_ingest: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
