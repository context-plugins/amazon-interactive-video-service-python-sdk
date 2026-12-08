from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAdConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the ad configuration to be deleted."""


class DeleteAdConfigurationRequestDict(TypedDict):
    arn: str
