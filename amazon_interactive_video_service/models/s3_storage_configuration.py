from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3StorageConfiguration(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """Location (S3 bucket name) where recorded videos will be stored. Note that the StorageConfiguration and S3 bucket
    must be in the same region as the Composition."""


class S3StorageConfigurationDict(TypedDict):
    bucket_name: str
