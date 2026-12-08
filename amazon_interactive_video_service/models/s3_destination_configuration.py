from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3DestinationConfiguration(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """Location (S3 bucket name) where recorded videos will be stored."""


class S3DestinationConfigurationDict(TypedDict):
    bucket_name: str
