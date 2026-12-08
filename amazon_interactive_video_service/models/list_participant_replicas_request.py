from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListParticipantReplicasRequest(SdkBaseModel):
    source_stage_arn: str = Field(alias="sourceStageArn")
    """ARN of the stage where the participant is publishing."""

    participant_id: str = Field(alias="participantId")
    """Participant ID of the publisher that has been replicated. This is assigned by IVS and returned by
    CreateParticipantToken or the jti (JWT ID) used to create a self signed token."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first participant to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return. Default: 50."""


class ListParticipantReplicasRequestDict(TypedDict):
    source_stage_arn: str
    participant_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
