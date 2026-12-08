from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPublicKeyRequest(SdkBaseModel):
    arn: str
    """ARN of the public key for which the information is to be retrieved."""


class GetPublicKeyRequestDict(TypedDict):
    arn: str
