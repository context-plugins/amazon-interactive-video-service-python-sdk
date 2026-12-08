from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.maximum_resolution import MaximumResolutionOrStr
from .enums.policy import PolicyOrStr


class MultitrackInputConfiguration(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Indicates whether multitrack input is enabled. Can be set to true only if channel type is STANDARD. Setting
    enabled to true with any other channel type will cause an exception. If true, then policy, maximumResolution, and
    containerFormat are required, and containerFormat must be set to FRAGMENTED_MP4. Default: false."""

    policy: Optional[PolicyOrStr] = UNSET
    """Indicates whether multitrack input is allowed or required. Required if enabled is true."""

    maximum_resolution: Optional[MaximumResolutionOrStr] = Field(default=UNSET, alias="maximumResolution")
    """Maximum resolution for multitrack input. Required if enabled is true."""


class MultitrackInputConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    policy: NotRequired[PolicyOrStr]
    maximum_resolution: NotRequired[MaximumResolutionOrStr]
