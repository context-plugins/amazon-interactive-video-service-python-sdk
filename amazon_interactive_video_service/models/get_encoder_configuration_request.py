from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEncoderConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the EncoderConfiguration resource."""


class GetEncoderConfigurationRequestDict(TypedDict):
    arn: str
