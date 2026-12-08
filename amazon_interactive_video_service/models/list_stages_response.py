from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage_summary import StageSummary, StageSummaryDict


class ListStagesResponse(SdkBaseModel):
    stages: list[StageSummary]
    """List of the matching stages (summary information only)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more stages than maxResults, use nextToken in the request to get the next set."""


class ListStagesResponseDict(TypedDict):
    stages: list[StageSummaryDict]
    next_token: NotRequired[str]
