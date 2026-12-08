from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ivsrealtime_destination_configuration import (
    IvsrealtimeDestinationConfiguration,
    IvsrealtimeDestinationConfigurationDict,
)
from .layout_configuration import LayoutConfiguration, LayoutConfigurationDict


class StartCompositionRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """ARN of the stage to be used for compositing."""

    idempotency_token: Optional[str] = Field(default=UNSET, alias="idempotencyToken")
    """Idempotency token."""

    layout: Optional[LayoutConfiguration] = UNSET
    destinations: list[IvsrealtimeDestinationConfiguration]
    """Array of destination configuration."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class StartCompositionRequestDict(TypedDict):
    stage_arn: str
    idempotency_token: NotRequired[str]
    layout: NotRequired[LayoutConfigurationDict]
    destinations: list[IvsrealtimeDestinationConfigurationDict]
    tags: NotRequired[dict[str, str]]
