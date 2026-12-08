from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteStorageConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the storage configuration to be deleted."""


class DeleteStorageConfigurationRequestDict(TypedDict):
    arn: str
