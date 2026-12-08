from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_configuration import DestinationConfiguration, DestinationConfigurationDict


class RecordingConfigurationSummary(SdkBaseModel):
    arn: str
    """Recording-configuration ARN."""

    name: Optional[str] = UNSET
    """Recording-configuration name. The value does not need to be unique."""

    destination_configuration: DestinationConfiguration = Field(alias="destinationConfiguration")
    state: str
    """Indicates the current state of the recording configuration. When the state is ACTIVE, the configuration is ready
    for recording a channel stream."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of 1-50 maps, each of the form string:string (key:value). See Best practices
    and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that
    apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what
    is documented there."""


class RecordingConfigurationSummaryDict(TypedDict):
    arn: str
    name: NotRequired[str]
    destination_configuration: DestinationConfigurationDict
    state: str
    tags: NotRequired[dict[str, str]]
