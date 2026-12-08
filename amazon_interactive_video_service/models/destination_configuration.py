from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict


class DestinationConfiguration(SdkBaseModel):
    s3: Optional[S3DestinationConfiguration] = UNSET


class DestinationConfigurationDict(TypedDict):
    s3: NotRequired[S3DestinationConfigurationDict]
