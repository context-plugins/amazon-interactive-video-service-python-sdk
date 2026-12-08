from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAdConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the ad configuration to be retrieved."""


class GetAdConfigurationRequestDict(TypedDict):
    arn: str
