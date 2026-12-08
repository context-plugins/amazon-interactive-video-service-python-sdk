from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PipPosition(str, Enum):
    """Determines the corner position of the PiP window. Default: BOTTOM_RIGHT."""

    TOP_LEFT = "TOP_LEFT"
    TOP_RIGHT = "TOP_RIGHT"
    BOTTOM_LEFT = "BOTTOM_LEFT"
    BOTTOM_RIGHT = "BOTTOM_RIGHT"

    __str__ = str.__str__


PipPositionOrStr: TypeAlias = Annotated[PipPosition | str, open_enum_validator(PipPosition)]
