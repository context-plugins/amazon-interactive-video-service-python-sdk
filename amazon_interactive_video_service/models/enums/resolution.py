from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Resolution(str, Enum):
    """Indicates the desired resolution of recorded thumbnails. Thumbnails are recorded at the selected resolution if
    the corresponding rendition is available during the stream; otherwise, they are recorded at source resolution. For
    more information about resolution values and their corresponding height and width dimensions, see Auto-Record to
    Amazon S3. Default: Null (source resolution is returned)."""

    SD = "SD"
    HD = "HD"
    FULL_HD = "FULL_HD"
    LOWEST_RESOLUTION = "LOWEST_RESOLUTION"

    __str__ = str.__str__


ResolutionOrStr: TypeAlias = Annotated[Resolution | str, open_enum_validator(Resolution)]
