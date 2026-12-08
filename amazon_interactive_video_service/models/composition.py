from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .destination import Destination, DestinationDict
from .layout_configuration import LayoutConfiguration, LayoutConfigurationDict


class Composition(SdkBaseModel):
    arn: str
    """ARN of the Composition resource."""

    stage_arn: str = Field(alias="stageArn")
    """ARN of the stage used as input"""

    state: str
    """State of the Composition."""

    layout: LayoutConfiguration
    destinations: list[Destination]
    """Array of Destination objects. A Composition can contain either one destination (channel or s3) or two (one
    channel and one s3)."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """UTC time of the Composition start. This is an ISO 8601 timestamp; note that this is returned as a string."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """UTC time of the Composition end. This is an ISO 8601 timestamp; note that this is returned as a string."""


class CompositionDict(TypedDict):
    arn: str
    stage_arn: str
    state: str
    layout: LayoutConfigurationDict
    destinations: list[DestinationDict]
    tags: NotRequired[dict[str, str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
