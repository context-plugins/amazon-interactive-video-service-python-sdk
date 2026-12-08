from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStreamRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """Channel ARN for stream to be accessed."""


class GetStreamRequestDict(TypedDict):
    channel_arn: str
