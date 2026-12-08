from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListStageSessionsRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """Stage ARN."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first stage session to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return. Default: 50."""


class ListStageSessionsRequestDict(TypedDict):
    stage_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
