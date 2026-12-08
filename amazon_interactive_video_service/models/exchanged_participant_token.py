from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ExchangedParticipantToken(SdkBaseModel):
    capabilities: Optional[list[str]] = UNSET
    """Set of capabilities that the user is allowed to perform in the stage."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to encode into the token and attach to a stage. Map keys and values can contain
    UTF-8 encoded text. The maximum length of this field is 1 KB total. This field is exposed to all stage participants
    and should not be used for personally identifying, confidential, or sensitive information."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """Customer-assigned name to help identify the token; this can be used to link a participant to a user in the
    customer’s own systems. This can be any UTF-8 encoded text. This field is exposed to all stage participants and
    should not be used for personally identifying, confidential, or sensitive information."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationTime")
    """ISO 8601 timestamp (returned as a string) for when this token expires."""


class ExchangedParticipantTokenDict(TypedDict):
    capabilities: NotRequired[list[str]]
    attributes: NotRequired[dict[str, str]]
    user_id: NotRequired[str]
    expiration_time: NotRequired[RFC3339DateTime]
