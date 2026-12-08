from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recording_configuration_summary import RecordingConfigurationSummary, RecordingConfigurationSummaryDict


class ListRecordingConfigurationsResponse(SdkBaseModel):
    recording_configurations: list[RecordingConfigurationSummary] = Field(alias="recordingConfigurations")
    """List of the matching recording configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more recording configurations than maxResults, use nextToken in the request to get the next set."""


class ListRecordingConfigurationsResponseDict(TypedDict):
    recording_configurations: list[RecordingConfigurationSummaryDict]
    next_token: NotRequired[str]
