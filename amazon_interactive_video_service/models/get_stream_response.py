from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream import Stream, StreamDict


class GetStreamResponse(SdkBaseModel):
    stream: Optional[Stream] = UNSET


class GetStreamResponseDict(TypedDict):
    stream: NotRequired[StreamDict]
