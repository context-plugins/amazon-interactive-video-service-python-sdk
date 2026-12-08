from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEncoderConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the EncoderConfiguration."""


class DeleteEncoderConfigurationRequestDict(TypedDict):
    arn: str
