from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ParticipantToken(SdkBaseModel):
    participant_id: Optional[str] = Field(default=UNSET, alias="participantId")
    """Unique identifier for this participant token, assigned by IVS."""

    token: Optional[str] = UNSET
    """The issued client token, encrypted."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """Customer-assigned name to help identify the token; this can be used to link a participant to a user in the
    customer’s own systems. This can be any UTF-8 encoded text. This field is exposed to all stage participants and
    should not be used for personally identifying, confidential, or sensitive information."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to encode into the token and attach to a stage. Map keys and values can contain
    UTF-8 encoded text. The maximum length of this field is 1 KB total. This field is exposed to all stage participants
    and should not be used for personally identifying, confidential, or sensitive information."""

    duration: Optional[int] = UNSET
    """Duration (in minutes), after which the participant token expires. Default: 720 (12 hours)."""

    capabilities: Optional[list[str]] = UNSET
    """Set of capabilities that the user is allowed to perform in the stage."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationTime")
    """ISO 8601 timestamp (returned as a string) for when this token expires."""


class ParticipantTokenDict(TypedDict):
    participant_id: NotRequired[str]
    token: NotRequired[str]
    user_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    duration: NotRequired[int]
    capabilities: NotRequired[list[str]]
    expiration_time: NotRequired[RFC3339DateTime]
