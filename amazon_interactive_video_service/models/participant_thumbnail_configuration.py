from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recording_mode import RecordingModeOrStr
from .enums.storage import StorageOrStr


class ParticipantThumbnailConfiguration(SdkBaseModel):
    target_interval_seconds: Optional[int] = Field(default=UNSET, alias="targetIntervalSeconds")
    """The targeted thumbnail-generation interval in seconds. This is configurable only if recordingMode is INTERVAL.
    Default: 60."""

    storage: Optional[list[StorageOrStr]] = UNSET
    """Indicates the format in which thumbnails are recorded. SEQUENTIAL records all generated thumbnails in a serial
    manner, to the media/thumbnails/high directory. LATEST saves the latest thumbnail in
    media/latest_thumbnail/high/thumb.jpg and overwrites it at the interval specified by targetIntervalSeconds. You can
    enable both SEQUENTIAL and LATEST. Default: SEQUENTIAL."""

    recording_mode: Optional[RecordingModeOrStr] = Field(default=UNSET, alias="recordingMode")
    """Thumbnail recording mode. Default: DISABLED."""


class ParticipantThumbnailConfigurationDict(TypedDict):
    target_interval_seconds: NotRequired[int]
    storage: NotRequired[list[StorageOrStr]]
    recording_mode: NotRequired[RecordingModeOrStr]
