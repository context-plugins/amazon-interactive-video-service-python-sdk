from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VideoAspectRatio(str, Enum):
    """Sets the non-featured participant display mode, to control the aspect ratio of video tiles. VIDEO is 16:9, SQUARE
    is 1:1, and PORTRAIT is 3:4. Default: VIDEO."""

    AUTO = "AUTO"
    VIDEO = "VIDEO"
    SQUARE = "SQUARE"
    PORTRAIT = "PORTRAIT"

    __str__ = str.__str__


VideoAspectRatioOrStr: TypeAlias = Annotated[VideoAspectRatio | str, open_enum_validator(VideoAspectRatio)]
