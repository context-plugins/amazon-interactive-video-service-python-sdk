from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchError(SdkBaseModel):
    arn: Optional[str] = UNSET
    """ARN of an IVS resource; e.g., channel."""

    code: Optional[str] = UNSET
    """Error code."""

    message: Optional[str] = UNSET
    """Error message, determined by the application."""


class BatchErrorDict(TypedDict):
    arn: NotRequired[str]
    code: NotRequired[str]
    message: NotRequired[str]
