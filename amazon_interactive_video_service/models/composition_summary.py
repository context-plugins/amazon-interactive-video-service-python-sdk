from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .destination_summary import DestinationSummary, DestinationSummaryDict


class CompositionSummary(SdkBaseModel):
    arn: str
    """ARN of the Composition resource."""

    stage_arn: str = Field(alias="stageArn")
    """ARN of the attached stage."""

    destinations: list[DestinationSummary]
    """Array of Destination objects."""

    state: str
    """State of the Composition resource."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """UTC time of the Composition start. This is an ISO 8601 timestamp; note that this is returned as a string."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """UTC time of the Composition end. This is an ISO 8601 timestamp; note that this is returned as a string."""


class CompositionSummaryDict(TypedDict):
    arn: str
    stage_arn: str
    destinations: list[DestinationSummaryDict]
    state: str
    tags: NotRequired[dict[str, str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
