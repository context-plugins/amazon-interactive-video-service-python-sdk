from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .playback_key_pair import PlaybackKeyPair, PlaybackKeyPairDict


class ImportPlaybackKeyPairResponse(SdkBaseModel):
    key_pair: Optional[PlaybackKeyPair] = Field(default=UNSET, alias="keyPair")


class ImportPlaybackKeyPairResponseDict(TypedDict):
    key_pair: NotRequired[PlaybackKeyPairDict]
