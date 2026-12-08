from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StreamKey(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Stream-key ARN."""

    value: Optional[str] = UNSET
    """Stream-key value."""

    channel_arn: Optional[str] = Field(default=UNSET, alias="channelArn")
    """Channel ARN for the stream."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of 1-50 maps, each of the form string:string (key:value). See Best practices
    and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that
    apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what
    is documented there."""


class StreamKeyDict(TypedDict):
    arn: NotRequired[str]
    value: NotRequired[str]
    channel_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
