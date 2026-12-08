from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AudioConfiguration(SdkBaseModel):
    codec: Optional[str] = UNSET
    """Codec used for the audio encoding."""

    target_bitrate: Optional[int] = Field(default=UNSET, alias="targetBitrate")
    """The expected ingest bitrate (bits per second). This is configured in the encoder."""

    sample_rate: Optional[int] = Field(default=UNSET, alias="sampleRate")
    """Number of audio samples recorded per second."""

    channels: Optional[int] = UNSET
    """Number of audio channels."""

    track: Optional[str] = UNSET
    """Name of the audio track (if the stream has an audio track). If multitrack is not enabled, this is Track0 (the
    sole track)."""


class AudioConfigurationDict(TypedDict):
    codec: NotRequired[str]
    target_bitrate: NotRequired[int]
    sample_rate: NotRequired[int]
    channels: NotRequired[int]
    track: NotRequired[str]
