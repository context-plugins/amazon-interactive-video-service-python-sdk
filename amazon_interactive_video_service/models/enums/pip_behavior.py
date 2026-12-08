from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PipBehavior(str, Enum):
    """Defines PiP behavior when all participants have left: STATIC (maintains original position/size) or DYNAMIC
    (expands to full composition). Default: STATIC."""

    STATIC = "STATIC"
    DYNAMIC = "DYNAMIC"

    __str__ = str.__str__


PipBehaviorOrStr: TypeAlias = Annotated[PipBehavior | str, open_enum_validator(PipBehavior)]
