from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteStreamKeyRequest(SdkBaseModel):
    arn: str
    """ARN of the stream key to be deleted."""


class DeleteStreamKeyRequestDict(TypedDict):
    arn: str
