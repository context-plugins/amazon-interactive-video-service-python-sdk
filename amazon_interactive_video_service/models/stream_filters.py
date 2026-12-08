from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StreamFilters(SdkBaseModel):
    health: Optional[str] = UNSET
    """The stream’s health."""


class StreamFiltersDict(TypedDict):
    health: NotRequired[str]
