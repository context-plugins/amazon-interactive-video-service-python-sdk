from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchStartViewerSessionRevocationViewerSession(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """The ARN of the channel associated with the viewer session to revoke."""

    viewer_id: str = Field(alias="viewerId")
    """The ID of the viewer associated with the viewer session to revoke. Do not use this field for personally
    identifying, confidential, or sensitive information."""

    viewer_session_versions_less_than_or_equal_to: Optional[int] = Field(
        default=UNSET, alias="viewerSessionVersionsLessThanOrEqualTo"
    )
    """An optional filter on which versions of the viewer session to revoke. All versions less than or equal to the
    specified version will be revoked. Default: 0."""


class BatchStartViewerSessionRevocationViewerSessionDict(TypedDict):
    channel_arn: str
    viewer_id: str
    viewer_session_versions_less_than_or_equal_to: NotRequired[int]
