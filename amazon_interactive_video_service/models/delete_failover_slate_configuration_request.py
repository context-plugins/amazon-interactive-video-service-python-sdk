from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFailoverSlateConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the failover slate configuration to be deleted."""


class DeleteFailoverSlateConfigurationRequestDict(TypedDict):
    arn: str
