from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordingMode(str, Enum):
    """Thumbnail recording mode. Default: DISABLED."""

    INTERVAL = "INTERVAL"
    DISABLED = "DISABLED"

    __str__ = str.__str__


RecordingModeOrStr: TypeAlias = Annotated[RecordingMode | str, open_enum_validator(RecordingMode)]
