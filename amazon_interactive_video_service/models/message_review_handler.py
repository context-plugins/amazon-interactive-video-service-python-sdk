from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MessageReviewHandler(SdkBaseModel):
    uri: Optional[str] = UNSET
    """Identifier of the message review handler. Currently this must be an ARN of a lambda function."""

    fallback_result: Optional[str] = Field(default=UNSET, alias="fallbackResult")
    """Specifies the fallback behavior (whether the message is allowed or denied) if the handler does not return a valid
    response, encounters an error, or times out. (For the timeout period, see Service Quotas.) If allowed, the message
    is delivered with returned content to all users connected to the room. If denied, the message is not delivered to
    any user. Default: ALLOW."""


class MessageReviewHandlerDict(TypedDict):
    uri: NotRequired[str]
    fallback_result: NotRequired[str]
