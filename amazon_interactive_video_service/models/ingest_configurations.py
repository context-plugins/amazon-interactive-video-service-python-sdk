from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .audio_configuration import AudioConfiguration, AudioConfigurationDict
from .video_configuration import VideoConfiguration, VideoConfigurationDict


class IngestConfigurations(SdkBaseModel):
    video_configurations: list[VideoConfiguration] = Field(alias="videoConfigurations")
    """Encoder settings for video"""

    audio_configurations: list[AudioConfiguration] = Field(alias="audioConfigurations")
    """Encoder settings for audio."""


class IngestConfigurationsDict(TypedDict):
    video_configurations: list[VideoConfigurationDict]
    audio_configurations: list[AudioConfigurationDict]
