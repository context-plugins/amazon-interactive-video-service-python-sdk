from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchStartViewerSessionRevocationError(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """Channel ARN."""

    viewer_id: str = Field(alias="viewerId")
    """The ID of the viewer session to revoke."""

    code: Optional[str] = UNSET
    """Error code."""

    message: Optional[str] = UNSET
    """Error message, determined by the application."""


class BatchStartViewerSessionRevocationErrorDict(TypedDict):
    channel_arn: str
    viewer_id: str
    code: NotRequired[str]
    message: NotRequired[str]
