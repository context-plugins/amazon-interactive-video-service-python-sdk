from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VideoFillMode(str, Enum):
    """Defines how video content fits within the participant tile: FILL (stretched), COVER (cropped), or CONTAIN
    (letterboxed). When not set, videoFillMode defaults to COVER fill mode for participants in the grid and to CONTAIN
    fill mode for featured participants."""

    FILL = "FILL"
    COVER = "COVER"
    CONTAIN = "CONTAIN"

    __str__ = str.__str__


VideoFillModeOrStr: TypeAlias = Annotated[VideoFillMode | str, open_enum_validator(VideoFillMode)]
