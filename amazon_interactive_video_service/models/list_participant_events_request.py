from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListParticipantEventsRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """Stage ARN."""

    session_id: str = Field(alias="sessionId")
    """ID of a session within the stage."""

    participant_id: str = Field(alias="participantId")
    """Unique identifier for this participant. This is assigned by IVS and returned by CreateParticipantToken."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first participant event to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return. Default: 50."""


class ListParticipantEventsRequestDict(TypedDict):
    stage_arn: str
    session_id: str
    participant_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
