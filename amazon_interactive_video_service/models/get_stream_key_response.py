from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_key import StreamKey, StreamKeyDict


class GetStreamKeyResponse(SdkBaseModel):
    stream_key: Optional[StreamKey] = Field(default=UNSET, alias="streamKey")


class GetStreamKeyResponseDict(TypedDict):
    stream_key: NotRequired[StreamKeyDict]
