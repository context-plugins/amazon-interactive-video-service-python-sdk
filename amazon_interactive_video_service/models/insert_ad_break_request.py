from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InsertAdBreakRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """ARN of the channel into which the ad break is inserted."""

    duration_seconds: int = Field(alias="durationSeconds")
    """Duration of the ad break, in seconds."""

    ad_break_id: Optional[str] = Field(default=UNSET, alias="adBreakId")
    """Caller-specified unique identifier for the ad break to insert into the playlist."""

    target_start_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="targetStartAt")
    """Target time at which the ad break starts."""


class InsertAdBreakRequestDict(TypedDict):
    channel_arn: str
    duration_seconds: int
    ad_break_id: NotRequired[str]
    target_start_at: NotRequired[RFC3339DateTime]
