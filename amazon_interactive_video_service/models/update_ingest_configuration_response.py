from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ivsrealtime_ingest_configuration import IvsrealtimeIngestConfiguration, IvsrealtimeIngestConfigurationDict


class UpdateIngestConfigurationResponse(SdkBaseModel):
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

    ingest_configuration: Optional[IvsrealtimeIngestConfiguration] = Field(default=UNSET, alias="ingestConfiguration")


class UpdateIngestConfigurationResponseDict(TypedDict):
    access_control_allow_origin: NotRequired[str]
    access_control_expose_headers: NotRequired[str]
    cache_control: NotRequired[str]
    content_security_policy: NotRequired[str]
    strict_transport_security: NotRequired[str]
    x_content_type_options: NotRequired[str]
    x_frame_options: NotRequired[str]
    ingest_configuration: NotRequired[IvsrealtimeIngestConfigurationDict]
