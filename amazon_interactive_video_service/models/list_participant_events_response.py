from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict


class ListParticipantEventsResponse(SdkBaseModel):
    events: list[Event]
    """List of the matching events."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more events than maxResults, use nextToken in the request to get the next set."""


class ListParticipantEventsResponseDict(TypedDict):
    events: list[EventDict]
    next_token: NotRequired[str]
