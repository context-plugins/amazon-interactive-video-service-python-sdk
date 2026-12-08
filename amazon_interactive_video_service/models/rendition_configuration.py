from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rendition import RenditionOrStr


class RenditionConfiguration(SdkBaseModel):
    rendition_selection: Optional[str] = Field(default=UNSET, alias="renditionSelection")
    """Indicates which set of renditions are recorded for a stream. For BASIC channels, the CUSTOM value has no effect.
    If CUSTOM is specified, a set of renditions must be specified in the renditions field. Default: ALL."""

    renditions: Optional[list[RenditionOrStr]] = UNSET
    """Indicates which renditions are recorded for a stream, if renditionSelection is CUSTOM; otherwise, this field is
    irrelevant. The selected renditions are recorded if they are available during the stream. If a selected rendition is
    unavailable, the best available rendition is recorded. For details on the resolution dimensions of each rendition,
    see Auto-Record to Amazon S3."""


class RenditionConfigurationDict(TypedDict):
    rendition_selection: NotRequired[str]
    renditions: NotRequired[list[RenditionOrStr]]
