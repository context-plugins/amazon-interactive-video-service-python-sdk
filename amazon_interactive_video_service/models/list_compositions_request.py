from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCompositionsRequest(SdkBaseModel):
    filter_by_stage_arn: Optional[str] = Field(default=UNSET, alias="filterByStageArn")
    """Filters the Composition list to match the specified Stage ARN."""

    filter_by_encoder_configuration_arn: Optional[str] = Field(default=UNSET, alias="filterByEncoderConfigurationArn")
    """Filters the Composition list to match the specified EncoderConfiguration attached to at least one of its
    output."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first Composition to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return. Default: 100."""


class ListCompositionsRequestDict(TypedDict):
    filter_by_stage_arn: NotRequired[str]
    filter_by_encoder_configuration_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
