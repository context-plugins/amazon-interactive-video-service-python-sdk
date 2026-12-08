from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failover_slate_configuration import FailoverSlateConfiguration, FailoverSlateConfigurationDict


class CreateFailoverSlateConfigurationResponse(SdkBaseModel):
    failover_slate_configuration: FailoverSlateConfiguration = Field(alias="failoverSlateConfiguration")


class CreateFailoverSlateConfigurationResponseDict(TypedDict):
    failover_slate_configuration: FailoverSlateConfigurationDict
