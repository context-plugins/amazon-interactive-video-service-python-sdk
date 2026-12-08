from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RevokeConnectionTokenRequest(SdkBaseModel):
    token_id: str = Field(alias="tokenId")
    """The ID of the connection token to revoke."""


class RevokeConnectionTokenRequestDict(TypedDict):
    token_id: str
