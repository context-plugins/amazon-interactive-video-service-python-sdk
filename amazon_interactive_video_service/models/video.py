from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Video(SdkBaseModel):
    width: Optional[int] = UNSET
    """Video-resolution width. This must be an even number. Note that the maximum value is determined by width times
    height, such that the maximum total pixels is 2073600 (1920x1080 or 1080x1920). Default: 1280."""

    height: Optional[int] = UNSET
    """Video-resolution height. This must be an even number. Note that the maximum value is determined by width times
    height, such that the maximum total pixels is 2073600 (1920x1080 or 1080x1920). Default: 720."""

    framerate: Optional[float] = UNSET
    """Video frame rate, in fps. Default: 30."""

    bitrate: Optional[int] = UNSET
    """Bitrate for generated output, in bps. Default: 2500000."""


class VideoDict(TypedDict):
    width: NotRequired[int]
    height: NotRequired[int]
    framerate: NotRequired[float]
    bitrate: NotRequired[int]
