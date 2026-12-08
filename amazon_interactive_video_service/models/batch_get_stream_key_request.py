from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetStreamKeyRequest(SdkBaseModel):
    arns: list[str]
    """Array of ARNs, one per stream key."""


class BatchGetStreamKeyRequestDict(TypedDict):
    arns: list[str]
