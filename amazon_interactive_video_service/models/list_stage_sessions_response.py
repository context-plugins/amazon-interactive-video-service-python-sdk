from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage_session_summary import StageSessionSummary, StageSessionSummaryDict


class ListStageSessionsResponse(SdkBaseModel):
    stage_sessions: list[StageSessionSummary] = Field(alias="stageSessions")
    """List of matching stage sessions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more stage sessions than maxResults, use nextToken in the request to get the next set."""


class ListStageSessionsResponseDict(TypedDict):
    stage_sessions: list[StageSessionSummaryDict]
    next_token: NotRequired[str]
