from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encoder_configuration_summary import EncoderConfigurationSummary, EncoderConfigurationSummaryDict


class ListEncoderConfigurationsResponse(SdkBaseModel):
    encoder_configurations: list[EncoderConfigurationSummary] = Field(alias="encoderConfigurations")
    """List of the matching EncoderConfigurations (summary information only)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more encoder configurations than maxResults, use nextToken in the request to get the next set."""


class ListEncoderConfigurationsResponseDict(TypedDict):
    encoder_configurations: list[EncoderConfigurationSummaryDict]
    next_token: NotRequired[str]
