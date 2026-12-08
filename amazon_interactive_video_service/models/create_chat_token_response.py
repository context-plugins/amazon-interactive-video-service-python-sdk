from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateChatTokenResponse(SdkBaseModel):
    token: Optional[str] = UNSET
    """The issued client token, encrypted."""

    token_expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="tokenExpirationTime")
    """Time after which the token is no longer valid and cannot be used to connect to a room. This is an ISO 8601
    timestamp; note that this is returned as a string."""

    session_expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="sessionExpirationTime")
    """Time after which an end user's session is no longer valid. This is an ISO 8601 timestamp; note that this is
    returned as a string."""


class CreateChatTokenResponseDict(TypedDict):
    token: NotRequired[str]
    token_expiration_time: NotRequired[RFC3339DateTime]
    session_expiration_time: NotRequired[RFC3339DateTime]
