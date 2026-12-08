from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendEventRequest(SdkBaseModel):
    room_identifier: str = Field(alias="roomIdentifier")
    """Identifier of the room to which the event will be sent. Currently this must be an ARN."""

    event_name: str = Field(alias="eventName")
    """Application-defined name of the event to send to clients."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-defined metadata to attach to the event sent to clients. The maximum length of the metadata is 1 KB
    total."""


class SendEventRequestDict(TypedDict):
    room_identifier: str
    event_name: str
    attributes: NotRequired[dict[str, str]]
