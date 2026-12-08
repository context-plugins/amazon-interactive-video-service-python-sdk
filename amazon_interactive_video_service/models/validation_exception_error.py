from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationExceptionError(SdkBaseModel):
    access_control_allow_origin: Optional[str] = Field(default=UNSET, alias="accessControlAllowOrigin")
    access_control_expose_headers: Optional[str] = Field(default=UNSET, alias="accessControlExposeHeaders")
    cache_control: Optional[str] = Field(default=UNSET, alias="cacheControl")
    content_security_policy: Optional[str] = Field(default=UNSET, alias="contentSecurityPolicy")
    strict_transport_security: Optional[str] = Field(default=UNSET, alias="strictTransportSecurity")
    x_content_type_options: Optional[str] = Field(default=UNSET, alias="xContentTypeOptions")
    x_frame_options: Optional[str] = Field(default=UNSET, alias="xFrameOptions")
    x_amzn_error_type: Optional[str] = Field(default=UNSET, alias="xAmznErrorType")
    exception_message: Optional[str] = Field(default=UNSET, alias="exceptionMessage")
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""


class ValidationExceptionErrorDict(TypedDict):
    access_control_allow_origin: NotRequired[str]
    access_control_expose_headers: NotRequired[str]
    cache_control: NotRequired[str]
    content_security_policy: NotRequired[str]
    strict_transport_security: NotRequired[str]
    x_content_type_options: NotRequired[str]
    x_frame_options: NotRequired[str]
    x_amzn_error_type: NotRequired[str]
    exception_message: NotRequired[str]
