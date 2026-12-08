from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailoverSlateConfigurationSummary(SdkBaseModel):
    arn: str
    """Failover-slate-configuration ARN."""

    name: Optional[str] = UNSET
    """Failover-slate-configuration name."""

    activation_threshold_seconds: Optional[int] = Field(default=UNSET, alias="activationThresholdSeconds")
    """Number of seconds of ingest interruption before the failover slate activates. Default: 3."""

    min_slate_display_seconds: Optional[int] = Field(default=UNSET, alias="minSlateDisplaySeconds")
    """Minimum number of seconds that the failover slate displays after activation. Default: 3."""

    max_slate_display_seconds: Optional[int] = Field(default=UNSET, alias="maxSlateDisplaySeconds")
    """Maximum number of seconds that the failover slate displays. Default: 60."""

    state: str
    """Current state of the failover slate configuration."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of 1-50 maps, each of the form string:string (key:value). See Best practices
    and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that
    apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what
    is documented there."""


class FailoverSlateConfigurationSummaryDict(TypedDict):
    arn: str
    name: NotRequired[str]
    activation_threshold_seconds: NotRequired[int]
    min_slate_display_seconds: NotRequired[int]
    max_slate_display_seconds: NotRequired[int]
    state: str
    tags: NotRequired[dict[str, str]]
