from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Rendition(str, Enum):
    SD = "SD"
    HD = "HD"
    FULL_HD = "FULL_HD"
    LOWEST_RESOLUTION = "LOWEST_RESOLUTION"

    __str__ = str.__str__


RenditionOrStr: TypeAlias = Annotated[Rendition | str, open_enum_validator(Rendition)]
