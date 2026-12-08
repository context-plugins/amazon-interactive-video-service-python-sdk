from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteMessageRequest(SdkBaseModel):
    room_identifier: str = Field(alias="roomIdentifier")
    """Identifier of the room where the message should be deleted. Currently this must be an ARN."""

    id: str
    """ID of the message to be deleted. This is the Id field in the received message (see Message (Subscribe) in the
    Chat Messaging API)."""

    reason: Optional[str] = UNSET
    """Reason for deleting the message."""


class DeleteMessageRequestDict(TypedDict):
    room_identifier: str
    id: str
    reason: NotRequired[str]
