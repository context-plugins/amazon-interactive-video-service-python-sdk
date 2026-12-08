from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_storage_configuration import S3StorageConfiguration, S3StorageConfigurationDict


class StorageConfigurationSummary(SdkBaseModel):
    arn: str
    """ARN of the storage configuration."""

    name: Optional[str] = UNSET
    """Name of the storage configuration."""

    s3: Optional[S3StorageConfiguration] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class StorageConfigurationSummaryDict(TypedDict):
    arn: str
    name: NotRequired[str]
    s3: NotRequired[S3StorageConfigurationDict]
    tags: NotRequired[dict[str, str]]
