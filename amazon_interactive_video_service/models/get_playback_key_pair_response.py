from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .playback_key_pair import PlaybackKeyPair, PlaybackKeyPairDict


class GetPlaybackKeyPairResponse(SdkBaseModel):
    key_pair: Optional[PlaybackKeyPair] = Field(default=UNSET, alias="keyPair")


class GetPlaybackKeyPairResponseDict(TypedDict):
    key_pair: NotRequired[PlaybackKeyPairDict]
