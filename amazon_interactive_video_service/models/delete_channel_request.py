from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteChannelRequest(SdkBaseModel):
    arn: str
    """ARN of the channel to be deleted."""


class DeleteChannelRequestDict(TypedDict):
    arn: str
