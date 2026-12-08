from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_key_summary import PublicKeySummary, PublicKeySummaryDict


class ListPublicKeysResponse(SdkBaseModel):
    public_keys: list[PublicKeySummary] = Field(alias="publicKeys")
    """List of the matching public keys (summary information only)."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more public keys than maxResults, use nextToken in the request to get the next set."""


class ListPublicKeysResponseDict(TypedDict):
    public_keys: list[PublicKeySummaryDict]
    next_token: NotRequired[str]
