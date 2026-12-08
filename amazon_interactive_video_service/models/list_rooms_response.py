from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .room_summary import RoomSummary, RoomSummaryDict


class ListRoomsResponse(SdkBaseModel):
    rooms: list[RoomSummary]
    """List of the matching rooms (summary information only)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more rooms than maxResults, use nextToken in the request to get the next set."""


class ListRoomsResponseDict(TypedDict):
    rooms: list[RoomSummaryDict]
    next_token: NotRequired[str]
