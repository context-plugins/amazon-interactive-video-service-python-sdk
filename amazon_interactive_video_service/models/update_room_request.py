from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .message_review_handler import MessageReviewHandler, MessageReviewHandlerDict


class UpdateRoomRequest(SdkBaseModel):
    identifier: str
    """Identifier of the room to be updated. Currently this must be an ARN."""

    name: Optional[str] = UNSET
    """Room name. The value does not need to be unique."""

    maximum_message_rate_per_second: Optional[int] = Field(default=UNSET, alias="maximumMessageRatePerSecond")
    """Maximum number of messages per second that can be sent to the room (by all clients). Default: 10."""

    maximum_message_length: Optional[int] = Field(default=UNSET, alias="maximumMessageLength")
    """The maximum number of characters in a single message. Messages are expected to be UTF-8 encoded and this limit
    applies specifically to rune/code-point count, not number of bytes. Default: 500."""

    message_review_handler: Optional[MessageReviewHandler] = Field(default=UNSET, alias="messageReviewHandler")
    logging_configuration_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="loggingConfigurationIdentifiers"
    )
    """Array of logging-configuration identifiers attached to the room."""


class UpdateRoomRequestDict(TypedDict):
    identifier: str
    name: NotRequired[str]
    maximum_message_rate_per_second: NotRequired[int]
    maximum_message_length: NotRequired[int]
    message_review_handler: NotRequired[MessageReviewHandlerDict]
    logging_configuration_identifiers: NotRequired[list[str]]
