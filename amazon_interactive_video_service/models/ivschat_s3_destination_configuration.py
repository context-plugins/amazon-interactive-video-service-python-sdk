from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IvschatS3DestinationConfiguration(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """Name of the Amazon S3 bucket where chat activity will be logged."""


class IvschatS3DestinationConfigurationDict(TypedDict):
    bucket_name: str
