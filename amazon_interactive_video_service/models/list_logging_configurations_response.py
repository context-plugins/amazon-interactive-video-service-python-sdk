from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logging_configuration_summary import LoggingConfigurationSummary, LoggingConfigurationSummaryDict


class ListLoggingConfigurationsResponse(SdkBaseModel):
    logging_configurations: list[LoggingConfigurationSummary] = Field(alias="loggingConfigurations")
    """List of the matching logging configurations (summary information only). There is only one type of destination
    (cloudWatchLogs, firehose, or s3) in a destinationConfiguration."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more logging configurations than maxResults, use nextToken in the request to get the next set."""


class ListLoggingConfigurationsResponseDict(TypedDict):
    logging_configurations: list[LoggingConfigurationSummaryDict]
    next_token: NotRequired[str]
