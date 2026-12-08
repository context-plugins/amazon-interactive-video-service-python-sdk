from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PublicKeySummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Public key ARN."""

    name: Optional[str] = UNSET
    """Public key name."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class PublicKeySummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
