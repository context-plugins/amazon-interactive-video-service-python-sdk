from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePlaybackKeyPairRequest(SdkBaseModel):
    arn: str
    """ARN of the key pair to be deleted."""


class DeletePlaybackKeyPairRequestDict(TypedDict):
    arn: str
