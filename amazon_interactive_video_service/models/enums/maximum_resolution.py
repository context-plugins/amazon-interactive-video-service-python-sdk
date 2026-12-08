from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaximumResolution(str, Enum):
    """Maximum resolution for multitrack input. Required if enabled is true."""

    SD = "SD"
    HD = "HD"
    FULL_HD = "FULL_HD"

    __str__ = str.__str__


MaximumResolutionOrStr: TypeAlias = Annotated[MaximumResolution | str, open_enum_validator(MaximumResolution)]
