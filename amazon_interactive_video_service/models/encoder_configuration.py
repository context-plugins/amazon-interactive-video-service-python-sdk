from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .video import Video, VideoDict


class EncoderConfiguration(SdkBaseModel):
    arn: str
    """ARN of the EncoderConfiguration resource."""

    name: Optional[str] = UNSET
    """Optional name to identify the resource."""

    video: Optional[Video] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class EncoderConfigurationDict(TypedDict):
    arn: str
    name: NotRequired[str]
    video: NotRequired[VideoDict]
    tags: NotRequired[dict[str, str]]
