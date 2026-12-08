from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRoomsRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Filters the list to match the specified room name."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first room to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of rooms to return. Default: 50."""

    message_review_handler_uri: Optional[str] = Field(default=UNSET, alias="messageReviewHandlerUri")
    """Filters the list to match the specified message review handler URI."""

    logging_configuration_identifier: Optional[str] = Field(default=UNSET, alias="loggingConfigurationIdentifier")
    """Logging-configuration identifier."""


class ListRoomsRequestDict(TypedDict):
    name: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    message_review_handler_uri: NotRequired[str]
    logging_configuration_identifier: NotRequired[str]
