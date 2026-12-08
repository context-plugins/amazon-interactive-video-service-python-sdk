from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failover_slate_configuration import FailoverSlateConfiguration, FailoverSlateConfigurationDict


class GetFailoverSlateConfigurationResponse(SdkBaseModel):
    failover_slate_configuration: FailoverSlateConfiguration = Field(alias="failoverSlateConfiguration")


class GetFailoverSlateConfigurationResponseDict(TypedDict):
    failover_slate_configuration: FailoverSlateConfigurationDict
