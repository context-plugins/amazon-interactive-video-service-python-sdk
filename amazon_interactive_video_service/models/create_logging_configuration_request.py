from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ivschat_destination_configuration import IvschatDestinationConfiguration, IvschatDestinationConfigurationDict


class CreateLoggingConfigurationRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Logging-configuration name. The value does not need to be unique."""

    destination_configuration: IvschatDestinationConfiguration = Field(alias="destinationConfiguration")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags to attach to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that apply to
    tags and "Tag naming limits and requirements"; Amazon IVS Chat has no constraints on tags beyond what is documented
    there."""


class CreateLoggingConfigurationRequestDict(TypedDict):
    name: NotRequired[str]
    destination_configuration: IvschatDestinationConfigurationDict
    tags: NotRequired[dict[str, str]]
