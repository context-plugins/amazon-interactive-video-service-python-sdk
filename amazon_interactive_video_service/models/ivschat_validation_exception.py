from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class IvschatValidationException(SdkBaseModel):
    message: str
    reason: str
    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")


class IvschatValidationExceptionDict(TypedDict):
    message: str
    reason: str
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
