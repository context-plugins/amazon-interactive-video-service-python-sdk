from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRoomRequest(SdkBaseModel):
    identifier: str
    """Identifier of the room for which the configuration is to be retrieved. Currently this must be an ARN."""


class GetRoomRequestDict(TypedDict):
    identifier: str
