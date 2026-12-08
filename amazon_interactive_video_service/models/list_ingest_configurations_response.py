from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingest_configuration_summary import IngestConfigurationSummary, IngestConfigurationSummaryDict


class ListIngestConfigurationsResponse(SdkBaseModel):
    ingest_configurations: list[IngestConfigurationSummary] = Field(alias="ingestConfigurations")
    """List of the matching ingest configurations (summary information only)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more IngestConfigurations than maxResults, use nextToken in the request to get the next set."""


class ListIngestConfigurationsResponseDict(TypedDict):
    ingest_configurations: list[IngestConfigurationSummaryDict]
    next_token: NotRequired[str]
