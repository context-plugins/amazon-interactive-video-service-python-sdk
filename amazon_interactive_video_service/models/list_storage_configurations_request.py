from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListStorageConfigurationsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first storage configuration to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of storage configurations to return. Default: your service quota or 100, whichever is smaller."""


class ListStorageConfigurationsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
