from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListStreamSessionsRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """Channel ARN used to filter the list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first stream to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of streams to return. Default: 100."""


class ListStreamSessionsRequestDict(TypedDict):
    channel_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
