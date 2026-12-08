from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopStreamRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """ARN of the channel for which the stream is to be stopped."""


class StopStreamRequestDict(TypedDict):
    channel_arn: str
