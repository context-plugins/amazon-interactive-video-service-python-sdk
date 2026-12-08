from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failover_slate_configuration_summary import (
    FailoverSlateConfigurationSummary,
    FailoverSlateConfigurationSummaryDict,
)


class ListFailoverSlateConfigurationsResponse(SdkBaseModel):
    failover_slate_configurations: list[FailoverSlateConfigurationSummary] = Field(alias="failoverSlateConfigurations")
    """List of the matching failover slate configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more failover slate configurations than maxResults, use nextToken in the request to get the next
    set."""


class ListFailoverSlateConfigurationsResponseDict(TypedDict):
    failover_slate_configurations: list[FailoverSlateConfigurationSummaryDict]
    next_token: NotRequired[str]
