from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFailoverSlateConfigurationRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Failover-slate-configuration name. The value does not need to be unique."""

    activation_threshold_seconds: Optional[int] = Field(default=UNSET, alias="activationThresholdSeconds")
    """Number of seconds of ingest interruption before the failover slate activates. Default: 3."""

    min_slate_display_seconds: Optional[int] = Field(default=UNSET, alias="minSlateDisplaySeconds")
    """Minimum number of seconds that the failover slate displays after activation. Default: 3."""

    max_slate_display_seconds: Optional[int] = Field(default=UNSET, alias="maxSlateDisplaySeconds")
    """Maximum number of seconds that the failover slate displays. Default: 60."""

    tags: Optional[dict[str, str]] = UNSET
    """Array of 1-50 maps, each of the form string:string (key:value). See Best practices and strategies in Tagging
    Amazon Web Services Resources and Tag Editor for details, including restrictions that apply to tags and "Tag naming
    limits and requirements"; Amazon IVS has no service-specific constraints beyond what is documented there."""


class CreateFailoverSlateConfigurationRequestDict(TypedDict):
    name: NotRequired[str]
    activation_threshold_seconds: NotRequired[int]
    min_slate_display_seconds: NotRequired[int]
    max_slate_display_seconds: NotRequired[int]
    tags: NotRequired[dict[str, str]]
