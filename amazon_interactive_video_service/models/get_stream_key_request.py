from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStreamKeyRequest(SdkBaseModel):
    arn: str
    """ARN for the stream key to be retrieved."""


class GetStreamKeyRequestDict(TypedDict):
    arn: str
