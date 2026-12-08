from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPlaybackKeyPairsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first key pair to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of key pairs to return. Default: your service quota or 100, whichever is smaller."""


class ListPlaybackKeyPairsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
