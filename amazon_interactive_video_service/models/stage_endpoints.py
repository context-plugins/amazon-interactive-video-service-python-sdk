from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StageEndpoints(SdkBaseModel):
    events: Optional[str] = UNSET
    """Events endpoint."""

    whip: Optional[str] = UNSET
    """The endpoint to be used for IVS real-time streaming using the WHIP protocol."""

    rtmp: Optional[str] = UNSET
    """The endpoint to be used for IVS real-time streaming using the RTMP protocol."""

    rtmps: Optional[str] = UNSET
    """The endpoint to be used for IVS real-time streaming using the RTMPS protocol."""


class StageEndpointsDict(TypedDict):
    events: NotRequired[str]
    whip: NotRequired[str]
    rtmp: NotRequired[str]
    rtmps: NotRequired[str]
