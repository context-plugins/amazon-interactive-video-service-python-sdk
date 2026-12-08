from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class IvschatValidationExceptionError(SdkBaseModel):
    message: str
    reason: str
    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")


class IvschatValidationExceptionErrorDict(TypedDict):
    message: str
    reason: str
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
