from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLoggingConfigurationsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first logging configurations to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of logging configurations to return. Default: 50."""


class ListLoggingConfigurationsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
