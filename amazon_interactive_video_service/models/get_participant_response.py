from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant import Participant, ParticipantDict


class GetParticipantResponse(SdkBaseModel):
    participant: Optional[Participant] = UNSET


class GetParticipantResponseDict(TypedDict):
    participant: NotRequired[ParticipantDict]
