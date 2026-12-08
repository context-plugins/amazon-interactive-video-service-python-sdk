from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartParticipantReplicationRequest(SdkBaseModel):
    source_stage_arn: str = Field(alias="sourceStageArn")
    """ARN of the stage where the participant is publishing."""

    destination_stage_arn: str = Field(alias="destinationStageArn")
    """ARN of the stage to which the participant will be replicated."""

    participant_id: str = Field(alias="participantId")
    """Participant ID of the publisher that will be replicated. This is assigned by IVS and returned by
    CreateParticipantToken or the jti (JWT ID) used to create a self signed token."""

    reconnect_window_seconds: Optional[int] = Field(default=UNSET, alias="reconnectWindowSeconds")
    """If the participant disconnects and then reconnects within the specified interval, replication will continue to be
    ACTIVE. Default: 0."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to set on the replicated participant in the destination stage. Map keys and
    values can contain UTF-8 encoded text. The maximum length of this field is 1 KB total. This field is exposed to all
    stage participants and should not be used for personally identifying, confidential, or sensitive information. These
    attributes are merged with any attributes set for this participant when creating the token. If there is overlap in
    keys, the values in these attributes are replaced."""


class StartParticipantReplicationRequestDict(TypedDict):
    source_stage_arn: str
    destination_stage_arn: str
    participant_id: str
    reconnect_window_seconds: NotRequired[int]
    attributes: NotRequired[dict[str, str]]
