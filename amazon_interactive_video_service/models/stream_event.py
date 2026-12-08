from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StreamEvent(SdkBaseModel):
    name: Optional[str] = UNSET
    """Name that identifies the stream event within a type."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Logical group for certain events."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="eventTime")
    """Time when the event occurred. This is an ISO 8601 timestamp; note that this is returned as a string."""

    code: Optional[str] = UNSET
    """Provides additional details about the stream event. There are several values; the long descriptions are provided
    in the IVS console but not delivered through the IVS API or EventBridge. Multitrack-related codes are used only for
    certain Session Ended events. MultitrackInputNotAllowed — The broadcast client attempted to connect with multitrack
    input, but multitrack input was not enabled on the channel. Check your broadcast software settings or set
    MultitrackInputConfiguration.Policy to ALLOW or REQUIRE. MultitrackInputRequired — The broadcast client attempted to
    connect with single-track video,"""


class StreamEventDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    event_time: NotRequired[RFC3339DateTime]
    code: NotRequired[str]
