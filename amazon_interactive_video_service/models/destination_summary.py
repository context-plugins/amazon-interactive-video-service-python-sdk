from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DestinationSummary(SdkBaseModel):
    id: str
    """Unique identifier for this destination, assigned by IVS."""

    state: str
    """State of the Composition Destination."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """UTC time of the destination start. This is an ISO 8601 timestamp; note that this is returned as a string."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """UTC time of the destination end. This is an ISO 8601 timestamp; note that this is returned as a string."""


class DestinationSummaryDict(TypedDict):
    id: str
    state: str
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
