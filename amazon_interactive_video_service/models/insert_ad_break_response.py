from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class InsertAdBreakResponse(SdkBaseModel):
    ad_break_id: Optional[str] = Field(default=UNSET, alias="adBreakId")
    """Unique identifier for the ad break that was inserted into the playlist."""

    target_start_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="targetStartAt")
    """Target start time for the inserted ad break."""


class InsertAdBreakResponseDict(TypedDict):
    ad_break_id: NotRequired[str]
    target_start_at: NotRequired[RFC3339DateTime]
