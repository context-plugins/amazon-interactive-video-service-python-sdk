from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_session import StreamSession, StreamSessionDict


class GetStreamSessionResponse(SdkBaseModel):
    stream_session: Optional[StreamSession] = Field(default=UNSET, alias="streamSession")


class GetStreamSessionResponseDict(TypedDict):
    stream_session: NotRequired[StreamSessionDict]
