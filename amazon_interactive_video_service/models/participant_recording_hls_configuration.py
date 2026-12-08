from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParticipantRecordingHlsConfiguration(SdkBaseModel):
    target_segment_duration_seconds: Optional[int] = Field(default=UNSET, alias="targetSegmentDurationSeconds")
    """Defines the target duration for recorded segments generated when recording a stage participant. Segments may have
    durations longer than the specified value when needed to ensure each segment begins with a keyframe. Default: 6."""


class ParticipantRecordingHlsConfigurationDict(TypedDict):
    target_segment_duration_seconds: NotRequired[int]
