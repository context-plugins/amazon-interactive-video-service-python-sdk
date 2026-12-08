from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateStreamKeyRequest(SdkBaseModel):
    channel_arn: str = Field(alias="channelArn")
    """ARN of the channel for which to create the stream key."""

    tags: Optional[dict[str, str]] = UNSET
    """Array of 1-50 maps, each of the form string:string (key:value). See Best practices and strategies in Tagging
    Amazon Web Services Resources and Tag Editor for details, including restrictions that apply to tags and "Tag naming
    limits and requirements"; Amazon IVS has no service-specific constraints beyond what is documented there."""


class CreateStreamKeyRequestDict(TypedDict):
    channel_arn: str
    tags: NotRequired[dict[str, str]]
