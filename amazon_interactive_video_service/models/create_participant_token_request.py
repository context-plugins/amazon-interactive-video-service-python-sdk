from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateParticipantTokenRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """ARN of the stage to which this token is scoped."""

    duration: Optional[int] = UNSET
    """Duration (in minutes), after which the token expires. Default: 720 (12 hours)."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """Name that can be specified to help identify the token. This can be any UTF-8 encoded text. This field is exposed
    to all stage participants and should not be used for personally identifying, confidential, or sensitive
    information."""

    attributes: Optional[dict[str, str]] = UNSET
    """Application-provided attributes to encode into the token and attach to a stage. Map keys and values can contain
    UTF-8 encoded text. The maximum length of this field is 1 KB total. This field is exposed to all stage participants
    and should not be used for personally identifying, confidential, or sensitive information."""

    capabilities: Optional[list[str]] = UNSET
    """Set of capabilities that the user is allowed to perform in the stage. Default: PUBLISH, SUBSCRIBE."""


class CreateParticipantTokenRequestDict(TypedDict):
    stage_arn: str
    duration: NotRequired[int]
    user_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    capabilities: NotRequired[list[str]]
