from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_summary import ParticipantSummary, ParticipantSummaryDict


class ListParticipantsResponse(SdkBaseModel):
    participants: list[ParticipantSummary]
    """List of the matching participants (summary information only)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more participants than maxResults, use nextToken in the request to get the next set."""


class ListParticipantsResponseDict(TypedDict):
    participants: list[ParticipantSummaryDict]
    next_token: NotRequired[str]
