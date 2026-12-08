from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logs_destination_configuration import (
    CloudWatchLogsDestinationConfiguration,
    CloudWatchLogsDestinationConfigurationDict,
)
from .firehose_destination_configuration import FirehoseDestinationConfiguration, FirehoseDestinationConfigurationDict
from .ivschat_s3_destination_configuration import (
    IvschatS3DestinationConfiguration,
    IvschatS3DestinationConfigurationDict,
)


class IvschatDestinationConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[IvschatS3DestinationConfiguration] = UNSET
    cloud_watch_logs: Optional[CloudWatchLogsDestinationConfiguration] = Field(default=UNSET, alias="cloudWatchLogs")
    firehose: Optional[FirehoseDestinationConfiguration] = UNSET


class IvschatDestinationConfigurationDict(TypedDict):
    s3: NotRequired[IvschatS3DestinationConfigurationDict]
    cloud_watch_logs: NotRequired[CloudWatchLogsDestinationConfigurationDict]
    firehose: NotRequired[FirehoseDestinationConfigurationDict]
