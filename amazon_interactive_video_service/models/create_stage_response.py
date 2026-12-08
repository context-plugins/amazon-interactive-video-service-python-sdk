from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_token import ParticipantToken, ParticipantTokenDict
from .stage import Stage, StageDict


class CreateStageResponse(SdkBaseModel):
    stage: Optional[Stage] = UNSET
    participant_tokens: Optional[list[ParticipantToken]] = Field(default=UNSET, alias="participantTokens")
    """Participant tokens attached to the stage. These correspond to the participants in the request."""


class CreateStageResponseDict(TypedDict):
    stage: NotRequired[StageDict]
    participant_tokens: NotRequired[list[ParticipantTokenDict]]
