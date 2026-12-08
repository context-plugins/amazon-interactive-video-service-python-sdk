from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StreamSessionSummary(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    """Unique identifier for a live or previously live stream in the specified channel."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """Time when the channel went live. This is an ISO 8601 timestamp; note that this is returned as a string."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """Time when the channel went offline. This is an ISO 8601 timestamp; note that this is returned as a string. For
    live streams, this is NULL."""

    has_error_event: Optional[bool] = Field(default=UNSET, alias="hasErrorEvent")
    """If true, this stream encountered a quota breach or failure."""


class StreamSessionSummaryDict(TypedDict):
    stream_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    has_error_event: NotRequired[bool]
