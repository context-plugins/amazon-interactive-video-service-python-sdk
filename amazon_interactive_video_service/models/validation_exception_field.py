from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """Name of the field which failed validation."""

    message: str
    """Explanation of the reason for the validation error."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
