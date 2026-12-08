from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VideoFillModePipConfiguration(str, Enum):
    """Defines how video content fits within the participant tile: FILL (stretched), COVER (cropped), or CONTAIN
    (letterboxed). Default: COVER."""

    FILL = "FILL"
    COVER = "COVER"
    CONTAIN = "CONTAIN"

    __str__ = str.__str__


VideoFillModePipConfigurationOrStr: TypeAlias = Annotated[
    VideoFillModePipConfiguration | str, open_enum_validator(VideoFillModePipConfiguration)
]
