from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompositionRecordingHlsConfiguration(SdkBaseModel):
    target_segment_duration_seconds: Optional[int] = Field(default=UNSET, alias="targetSegmentDurationSeconds")
    """Defines the target duration for recorded segments generated when using composite recording. Default: 2."""


class CompositionRecordingHlsConfigurationDict(TypedDict):
    target_segment_duration_seconds: NotRequired[int]
