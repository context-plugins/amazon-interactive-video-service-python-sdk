from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChannelDestinationConfiguration(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """ARN of the channel to use for broadcasting. The channel and stage resources must be in the same AWS account and
    region. The channel must be offline (not broadcasting)."""

    encoder_configuration_arn: Optional[str] = Field(default=UNSET, alias="encoderConfigurationArn")
    """ARN of the EncoderConfiguration resource. The encoder configuration and stage resources must be in the same AWS
    account and region."""


class ChannelDestinationConfigurationDict(TypedDict):
    channel_arn: str
    encoder_configuration_arn: NotRequired[str]
