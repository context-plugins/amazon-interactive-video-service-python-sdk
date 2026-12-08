from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PostRollConfiguration(SdkBaseModel):
    duration_seconds: int = Field(alias="durationSeconds")
    """Duration of the post-roll ad break, in seconds."""

    enabled: bool
    """Whether the post-roll ad configuration is enabled."""


class PostRollConfigurationDict(TypedDict):
    duration_seconds: int
    enabled: bool
