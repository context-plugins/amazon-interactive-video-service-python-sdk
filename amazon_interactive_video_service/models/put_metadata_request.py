from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutMetadataRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """ARN of the channel into which metadata is inserted. This channel must have an active stream."""

    metadata: str
    """Metadata to insert into the stream. Maximum: 1 KB per request."""


class PutMetadataRequestDict(TypedDict):
    channel_arn: str
    metadata: str
