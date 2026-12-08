from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisconnectParticipantRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """ARN of the stage to which the participant is attached."""

    participant_id: str = Field(alias="participantId")
    """Identifier of the participant to be disconnected. IVS assigns this; it is returned by CreateParticipantToken (for
    streams using WebRTC ingest) or CreateIngestConfiguration (for streams using RTMP ingest)."""

    reason: Optional[str] = UNSET
    """Description of why this participant is being disconnected."""


class DisconnectParticipantRequestDict(TypedDict):
    stage_arn: str
    participant_id: str
    reason: NotRequired[str]
