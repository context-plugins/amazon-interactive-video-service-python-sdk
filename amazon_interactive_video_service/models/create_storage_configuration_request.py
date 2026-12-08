from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_storage_configuration import S3StorageConfiguration, S3StorageConfigurationDict


class CreateStorageConfigurationRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Storage configuration name. The value does not need to be unique."""

    s3: S3StorageConfiguration
    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class CreateStorageConfigurationRequestDict(TypedDict):
    name: NotRequired[str]
    s3: S3StorageConfigurationDict
    tags: NotRequired[dict[str, str]]
