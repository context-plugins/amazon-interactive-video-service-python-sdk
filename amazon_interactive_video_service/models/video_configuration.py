from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VideoConfiguration(SdkBaseModel):
    avc_profile: Optional[str] = Field(default=UNSET, alias="avcProfile")
    """(Deprecated) Indicates to the decoder the requirements for decoding the stream. For definitions of the valid
    values, see the H.264 specification. This is populated only when VideoConfiguration is part of the deprecated
    IngestConfiguration; otherwise, this is an empty string."""

    avc_level: Optional[str] = Field(default=UNSET, alias="avcLevel")
    """(Deprecated) Indicates the degree of required decoder performance for a profile. Normally this is set
    automatically by the encoder. For details, see the H.264 specification. This is populated only when
    VideoConfiguration is part of the deprecated IngestConfiguration; otherwise, this is an empty string."""

    codec: Optional[str] = UNSET
    """Codec used for the video encoding."""

    encoder: Optional[str] = UNSET
    """Software or hardware used to encode the video."""

    target_bitrate: Optional[int] = Field(default=UNSET, alias="targetBitrate")
    """The expected ingest bitrate (bits per second). This is configured in the encoder."""

    target_framerate: Optional[int] = Field(default=UNSET, alias="targetFramerate")
    """The expected ingest framerate. This is configured in the encoder."""

    video_height: Optional[int] = Field(default=UNSET, alias="videoHeight")
    """Video-resolution height in pixels."""

    video_width: Optional[int] = Field(default=UNSET, alias="videoWidth")
    """Video-resolution width in pixels."""

    level: Optional[str] = UNSET
    """Indicates the degree of required decoder performance for a profile. Normally this is set automatically by the
    encoder. When an AVC codec is used, this field has the same value as avcLevel."""

    track: Optional[str] = UNSET
    """Name of the video track. If multitrack is not enabled, this is Track0 (the sole track)."""

    profile: Optional[str] = UNSET
    """Indicates to the decoder the requirements for decoding the stream. When an AVC codec is used, this field has the
    same value as avcProfile."""


class VideoConfigurationDict(TypedDict):
    avc_profile: NotRequired[str]
    avc_level: NotRequired[str]
    codec: NotRequired[str]
    encoder: NotRequired[str]
    target_bitrate: NotRequired[int]
    target_framerate: NotRequired[int]
    video_height: NotRequired[int]
    video_width: NotRequired[int]
    level: NotRequired[str]
    track: NotRequired[str]
    profile: NotRequired[str]
