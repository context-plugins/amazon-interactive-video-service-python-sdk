from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisconnectUserRequest(SdkBaseModel):
    room_identifier: str = Field(alias="roomIdentifier")
    """Identifier of the room from which the user's clients should be disconnected. Currently this must be an ARN."""

    user_id: str = Field(alias="userId")
    """ID of the user (connection) to disconnect from the room."""

    reason: Optional[str] = UNSET
    """Reason for disconnecting the user."""


class DisconnectUserRequestDict(TypedDict):
    room_identifier: str
    user_id: str
    reason: NotRequired[str]
