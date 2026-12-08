from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetChannelRequest(SdkBaseModel):
    arn: str
    """ARN of the channel for which the configuration is to be retrieved."""


class GetChannelRequestDict(TypedDict):
    arn: str
