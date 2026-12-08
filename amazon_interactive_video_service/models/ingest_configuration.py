from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_configuration import AudioConfiguration, AudioConfigurationDict
from .video_configuration import VideoConfiguration, VideoConfigurationDict


class IngestConfiguration(SdkBaseModel):
    video: Optional[VideoConfiguration] = UNSET
    audio: Optional[AudioConfiguration] = UNSET


class IngestConfigurationDict(TypedDict):
    video: NotRequired[VideoConfigurationDict]
    audio: NotRequired[AudioConfigurationDict]
