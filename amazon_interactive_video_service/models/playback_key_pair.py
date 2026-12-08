from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlaybackKeyPair(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Key-pair ARN."""

    name: Optional[str] = UNSET
    """Playback-key-pair name. The value does not need to be unique."""

    fingerprint: Optional[str] = UNSET
    """Key-pair identifier."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of 1-50 maps, each of the form string:string (key:value). See Best practices
    and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that
    apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what
    is documented there."""


class PlaybackKeyPairDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    fingerprint: NotRequired[str]
    tags: NotRequired[dict[str, str]]
