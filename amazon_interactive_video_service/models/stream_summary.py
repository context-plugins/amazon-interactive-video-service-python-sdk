from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StreamSummary(SdkBaseModel):
    channel_arn: Optional[str] = Field(default=UNSET, alias="channelArn")
    """Channel ARN for the stream."""

    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    """Unique identifier for a live or previously live stream in the specified channel."""

    state: Optional[str] = UNSET
    """The stream’s state. Do not rely on the OFFLINE state, as the API may not return it; instead, a "NotBroadcasting"
    error will indicate that the stream is not live."""

    health: Optional[str] = UNSET
    """The stream’s health."""

    viewer_count: Optional[int] = Field(default=UNSET, alias="viewerCount")
    """A count of concurrent views of the stream. Typically, a new view appears in viewerCount within 15 seconds of when
    video playback starts and a view is removed from viewerCount within 1 minute of when video playback ends. A value of
    -1 indicates that the request timed out; in this case, retry."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """Time of the stream’s start. This is an ISO 8601 timestamp; note that this is returned as a string."""


class StreamSummaryDict(TypedDict):
    channel_arn: NotRequired[str]
    stream_id: NotRequired[str]
    state: NotRequired[str]
    health: NotRequired[str]
    viewer_count: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
