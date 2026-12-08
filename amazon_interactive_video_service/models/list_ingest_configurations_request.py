from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIngestConfigurationsRequest(SdkBaseModel):
    filter_by_stage_arn: Optional[str] = Field(default=UNSET, alias="filterByStageArn")
    """Filters the response list to match the specified stage ARN. Only one filter (by stage ARN or by state) can be
    used at a time."""

    filter_by_state: Optional[str] = Field(default=UNSET, alias="filterByState")
    """Filters the response list to match the specified state. Only one filter (by stage ARN or by state) can be used at
    a time."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first IngestConfiguration to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return. Default: 50."""


class ListIngestConfigurationsRequestDict(TypedDict):
    filter_by_stage_arn: NotRequired[str]
    filter_by_state: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
