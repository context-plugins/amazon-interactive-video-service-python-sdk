from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetFailoverSlateConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the failover slate configuration to be retrieved."""


class GetFailoverSlateConfigurationRequestDict(TypedDict):
    arn: str
