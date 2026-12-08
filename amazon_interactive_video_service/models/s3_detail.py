from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3Detail(SdkBaseModel):
    recording_prefix: str = Field(alias="recordingPrefix")
    """The S3 bucket prefix under which the recording is stored."""


class S3DetailDict(TypedDict):
    recording_prefix: str
