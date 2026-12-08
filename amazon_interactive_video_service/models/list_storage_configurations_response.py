from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_configuration_summary import StorageConfigurationSummary, StorageConfigurationSummaryDict


class ListStorageConfigurationsResponse(SdkBaseModel):
    storage_configurations: list[StorageConfigurationSummary] = Field(alias="storageConfigurations")
    """List of the matching storage configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more storage configurations than maxResults, use nextToken in the request to get the next set."""


class ListStorageConfigurationsResponseDict(TypedDict):
    storage_configurations: list[StorageConfigurationSummaryDict]
    next_token: NotRequired[str]
