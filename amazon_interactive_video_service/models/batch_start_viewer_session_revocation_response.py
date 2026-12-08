from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_start_viewer_session_revocation_error import (
    BatchStartViewerSessionRevocationError,
    BatchStartViewerSessionRevocationErrorDict,
)


class BatchStartViewerSessionRevocationResponse(SdkBaseModel):
    access_control_allow_origin: Optional[str] = Field(default=UNSET, alias="accessControlAllowOrigin")
    """See Access-Control-Allow-Origin in the MDN Web Docs."""

    access_control_expose_headers: Optional[str] = Field(default=UNSET, alias="accessControlExposeHeaders")
    """See Access-Control-Expose-Headers in the MDN Web Docs."""

    cache_control: Optional[str] = Field(default=UNSET, alias="cacheControl")
    """See Cache-Control in the MDN Web Docs."""

    content_security_policy: Optional[str] = Field(default=UNSET, alias="contentSecurityPolicy")
    """See Content-Security-Policy in the MDN Web Docs."""

    strict_transport_security: Optional[str] = Field(default=UNSET, alias="strictTransportSecurity")
    """See Strict-Transport-Security in the MDN Web Docs."""

    x_content_type_options: Optional[str] = Field(default=UNSET, alias="xContentTypeOptions")
    """See X-Content-Type-Options in the MDN Web Docs."""

    x_frame_options: Optional[str] = Field(default=UNSET, alias="xFrameOptions")
    """See X-Frame-Options in the MDN Web Docs."""

    errors: Optional[list[BatchStartViewerSessionRevocationError]] = UNSET
    """Each error object is related to a specific channelArn and viewerId pair in the request."""


class BatchStartViewerSessionRevocationResponseDict(TypedDict):
    access_control_allow_origin: NotRequired[str]
    access_control_expose_headers: NotRequired[str]
    cache_control: NotRequired[str]
    content_security_policy: NotRequired[str]
    strict_transport_security: NotRequired[str]
    x_content_type_options: NotRequired[str]
    x_frame_options: NotRequired[str]
    errors: NotRequired[list[BatchStartViewerSessionRevocationErrorDict]]
