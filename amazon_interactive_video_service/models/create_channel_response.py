from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel import Channel, ChannelDict
from .stream_key import StreamKey, StreamKeyDict


class CreateChannelResponse(SdkBaseModel):
    channel: Optional[Channel] = UNSET
    stream_key: Optional[StreamKey] = Field(default=UNSET, alias="streamKey")


class CreateChannelResponseDict(TypedDict):
    channel: NotRequired[ChannelDict]
    stream_key: NotRequired[StreamKeyDict]
