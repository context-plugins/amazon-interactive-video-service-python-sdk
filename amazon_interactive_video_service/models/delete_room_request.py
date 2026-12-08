from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRoomRequest(SdkBaseModel):
    identifier: str
    """Identifier of the room to be deleted. Currently this must be an ARN."""


class DeleteRoomRequestDict(TypedDict):
    identifier: str
