from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetChannelRequest(SdkBaseModel):
    arns: list[str]
    """Array of ARNs, one per channel."""


class BatchGetChannelRequestDict(TypedDict):
    arns: list[str]
