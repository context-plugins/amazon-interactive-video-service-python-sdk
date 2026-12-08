from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class CreateStorageConfigurationResponse(SdkBaseModel):
    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")


class CreateStorageConfigurationResponseDict(TypedDict):
    storage_configuration: NotRequired[StorageConfigurationDict]
