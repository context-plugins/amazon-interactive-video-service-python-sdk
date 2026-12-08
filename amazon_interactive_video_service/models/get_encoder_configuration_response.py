from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encoder_configuration import EncoderConfiguration, EncoderConfigurationDict


class GetEncoderConfigurationResponse(SdkBaseModel):
    encoder_configuration: Optional[EncoderConfiguration] = Field(default=UNSET, alias="encoderConfiguration")


class GetEncoderConfigurationResponseDict(TypedDict):
    encoder_configuration: NotRequired[EncoderConfigurationDict]
