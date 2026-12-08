from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StageSessionSummary(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """ID of the session within the stage."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """ISO 8601 timestamp (returned as a string) when this stage session began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """ISO 8601 timestamp (returned as a string) when the stage session ended. This is null if the stage is active."""


class StageSessionSummaryDict(TypedDict):
    session_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
