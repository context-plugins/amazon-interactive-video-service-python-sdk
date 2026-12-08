from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ad_configuration_summary import AdConfigurationSummary, AdConfigurationSummaryDict


class ListAdConfigurationsResponse(SdkBaseModel):
    ad_configurations: list[AdConfigurationSummary] = Field(alias="adConfigurations")
    """List of the matching ad configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more ad configurations than maxResults, use nextToken in the request to get the next set."""


class ListAdConfigurationsResponseDict(TypedDict):
    ad_configurations: list[AdConfigurationSummaryDict]
    next_token: NotRequired[str]
