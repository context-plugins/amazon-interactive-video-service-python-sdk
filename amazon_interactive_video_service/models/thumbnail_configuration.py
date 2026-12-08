from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resolution import ResolutionOrStr


class ThumbnailConfiguration(SdkBaseModel):
    recording_mode: Optional[str] = Field(default=UNSET, alias="recordingMode")
    """Thumbnail recording mode. Default: INTERVAL."""

    target_interval_seconds: Optional[int] = Field(default=UNSET, alias="targetIntervalSeconds")
    """The targeted thumbnail-generation interval in seconds. This is configurable (and required) only if recordingMode
    is INTERVAL. Default: 60. Important: For the BASIC channel type, or the STANDARD channel type with multitrack input,
    setting a value for targetIntervalSeconds does not guarantee that thumbnails are generated at the specified
    interval. For thumbnails to be generated at the targetIntervalSeconds interval, the IDR/Keyframe value for the input
    video must be less than the targetIntervalSeconds value. See Amazon IVS Streaming Configuration for information on
    setting IDR/Keyframe to the re"""

    resolution: Optional[ResolutionOrStr] = UNSET
    """Indicates the desired resolution of recorded thumbnails. Thumbnails are recorded at the selected resolution if
    the corresponding rendition is available during the stream; otherwise, they are recorded at source resolution. For
    more information about resolution values and their corresponding height and width dimensions, see Auto-Record to
    Amazon S3. Default: Null (source resolution is returned)."""

    storage: Optional[list[str]] = UNSET
    """Indicates the format in which thumbnails are recorded. SEQUENTIAL records all generated thumbnails in a serial
    manner, to the media/thumbnails directory. LATEST saves the latest thumbnail in media/latest_thumbnail/thumb.jpg and
    overwrites it at the interval specified by targetIntervalSeconds. You can enable both SEQUENTIAL and LATEST.
    Default: SEQUENTIAL."""


class ThumbnailConfigurationDict(TypedDict):
    recording_mode: NotRequired[str]
    target_interval_seconds: NotRequired[int]
    resolution: NotRequired[ResolutionOrStr]
    storage: NotRequired[list[str]]
