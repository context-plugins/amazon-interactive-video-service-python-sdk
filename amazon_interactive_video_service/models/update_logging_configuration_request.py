from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ivschat_destination_configuration import IvschatDestinationConfiguration, IvschatDestinationConfigurationDict


class UpdateLoggingConfigurationRequest(SdkBaseModel):
    identifier: str
    """Identifier of the logging configuration to be updated."""

    name: Optional[str] = UNSET
    """Logging-configuration name. The value does not need to be unique."""

    destination_configuration: Optional[IvschatDestinationConfiguration] = Field(
        default=UNSET, alias="destinationConfiguration"
    )
    """Exactly one member is set."""


class UpdateLoggingConfigurationRequestDict(TypedDict):
    identifier: str
    name: NotRequired[str]
    destination_configuration: NotRequired[IvschatDestinationConfigurationDict]
