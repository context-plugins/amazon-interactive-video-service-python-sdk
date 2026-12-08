from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_filters import StreamFilters, StreamFiltersDict


class ListStreamsRequest(SdkBaseModel):
    filter_by: Optional[StreamFilters] = Field(default=UNSET, alias="filterBy")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first stream to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of streams to return. Default: 100."""


class ListStreamsRequestDict(TypedDict):
    filter_by: NotRequired[StreamFiltersDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
