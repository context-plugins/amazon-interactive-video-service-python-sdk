from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .composition_summary import CompositionSummary, CompositionSummaryDict


class ListCompositionsResponse(SdkBaseModel):
    compositions: list[CompositionSummary]
    """List of the matching Compositions (summary information only)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more compositions than maxResults, use nextToken in the request to get the next set."""


class ListCompositionsResponseDict(TypedDict):
    compositions: list[CompositionSummaryDict]
    next_token: NotRequired[str]
