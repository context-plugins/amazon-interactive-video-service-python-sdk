from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encoder_configuration import EncoderConfiguration, EncoderConfigurationDict


class CreateEncoderConfigurationResponse(SdkBaseModel):
    encoder_configuration: Optional[EncoderConfiguration] = Field(default=UNSET, alias="encoderConfiguration")


class CreateEncoderConfigurationResponseDict(TypedDict):
    encoder_configuration: NotRequired[EncoderConfigurationDict]
