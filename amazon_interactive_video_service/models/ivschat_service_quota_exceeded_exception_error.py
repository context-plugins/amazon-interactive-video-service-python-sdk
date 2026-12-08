from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IvschatServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    resource_type: str = Field(alias="resourceType")
    limit: int


class IvschatServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    limit: int
