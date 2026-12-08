from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ingest_protocol import IngestProtocolOrStr


class IngestConfigurationSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """Ingest name."""

    arn: str
    """Ingest configuration ARN."""

    ingest_protocol: IngestProtocolOrStr = Field(alias="ingestProtocol")
    """Type of ingest protocol that the user employs for broadcasting."""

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


class IngestConfigurationSummaryDict(TypedDict):
    name: NotRequired[str]
    arn: str
    ingest_protocol: IngestProtocolOrStr
    stage_arn: str
    participant_id: str
    state: str
    user_id: NotRequired[str]
    redundant_ingest: NotRequired[bool]
