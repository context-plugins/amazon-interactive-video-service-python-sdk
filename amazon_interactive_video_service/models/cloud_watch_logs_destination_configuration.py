from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudWatchLogsDestinationConfiguration(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """Name of the Amazon Cloudwatch Logs destination where chat activity will be logged."""


class CloudWatchLogsDestinationConfigurationDict(TypedDict):
    log_group_name: str
