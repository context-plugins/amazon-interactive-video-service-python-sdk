from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.storage import StorageOrStr


class CompositionThumbnailConfiguration(SdkBaseModel):
    target_interval_seconds: Optional[int] = Field(default=UNSET, alias="targetIntervalSeconds")
    """The targeted thumbnail-generation interval in seconds. Default: 60."""

    storage: Optional[list[StorageOrStr]] = UNSET
    """Indicates the format in which thumbnails are recorded. SEQUENTIAL records all generated thumbnails in a serial
    manner, to the media/thumbnails/(width)x(height) directory, where (width) and (height) are the width and height of
    the thumbnail. LATEST saves the latest thumbnail in media/latest_thumbnail/(width)x(height)/thumb.jpg and overwrites
    it at the interval specified by targetIntervalSeconds. You can enable both SEQUENTIAL and LATEST. Default:
    SEQUENTIAL."""


class CompositionThumbnailConfigurationDict(TypedDict):
    target_interval_seconds: NotRequired[int]
    storage: NotRequired[list[StorageOrStr]]
