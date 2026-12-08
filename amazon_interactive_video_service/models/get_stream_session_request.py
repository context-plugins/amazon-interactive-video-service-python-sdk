from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetStreamSessionRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """ARN of the channel resource"""

    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    """Unique identifier for a live or previously live stream in the specified channel. If no streamId is provided, this
    returns the most recent stream session for the channel, if it exists."""


class GetStreamSessionRequestDict(TypedDict):
    channel_arn: str
    stream_id: NotRequired[str]
