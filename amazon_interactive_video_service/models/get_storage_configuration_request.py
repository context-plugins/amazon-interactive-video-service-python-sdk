from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStorageConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the storage configuration to be retrieved."""


class GetStorageConfigurationRequestDict(TypedDict):
    arn: str
