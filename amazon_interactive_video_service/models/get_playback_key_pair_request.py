from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPlaybackKeyPairRequest(SdkBaseModel):
    arn: str
    """ARN of the key pair to be returned."""


class GetPlaybackKeyPairRequestDict(TypedDict):
    arn: str
