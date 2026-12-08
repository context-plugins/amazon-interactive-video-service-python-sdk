from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateChatTokenRequest(SdkBaseModel):
    room_identifier: str = Field(alias="roomIdentifier")
    """Identifier of the room that the client is trying to access. Currently this must be an ARN."""

    user_id: str = Field(alias="userId")
    """Application-provided ID that uniquely identifies the user associated with this token. This can be any UTF-8
    encoded text."""

    capabilities: Optional[list[str]] = UNSET
    """Set of capabilities that the user is allowed to perform in the room. Default: None (the capability to view
    messages is implicitly included in all requests)."""

    session_duration_in_minutes: Optional[int] = Field(default=UNSET, alias="sessionDurationInMinutes")
    """Session duration (in minutes), after which the session expires. Default: 60 (1 hour)."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to encode into the token and attach to a chat session. Map keys and values can
    contain UTF-8 encoded text. The maximum length of this field is 1 KB total."""


class CreateChatTokenRequestDict(TypedDict):
    room_identifier: str
    user_id: str
    capabilities: NotRequired[list[str]]
    session_duration_in_minutes: NotRequired[int]
    attributes: NotRequired[dict[str, str]]
