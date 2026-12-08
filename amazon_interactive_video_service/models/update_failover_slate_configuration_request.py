from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateFailoverSlateConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the failover slate configuration to be updated."""

    name: Optional[str] = UNSET
    """Failover-slate-configuration name. The value does not need to be unique."""

    activation_threshold_seconds: Optional[int] = Field(default=UNSET, alias="activationThresholdSeconds")
    """Number of seconds of ingest interruption before the failover slate activates. Default: 3."""

    min_slate_display_seconds: Optional[int] = Field(default=UNSET, alias="minSlateDisplaySeconds")
    """Minimum number of seconds that the failover slate displays after activation. Default: 3."""

    max_slate_display_seconds: Optional[int] = Field(default=UNSET, alias="maxSlateDisplaySeconds")
    """Maximum number of seconds that the failover slate displays. Default: 60."""


class UpdateFailoverSlateConfigurationRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    activation_threshold_seconds: NotRequired[int]
    min_slate_display_seconds: NotRequired[int]
    max_slate_display_seconds: NotRequired[int]
