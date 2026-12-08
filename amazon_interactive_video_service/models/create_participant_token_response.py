from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_token import ParticipantToken, ParticipantTokenDict


class CreateParticipantTokenResponse(SdkBaseModel):
    participant_token: Optional[ParticipantToken] = Field(default=UNSET, alias="participantToken")


class CreateParticipantTokenResponseDict(TypedDict):
    participant_token: NotRequired[ParticipantTokenDict]
