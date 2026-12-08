from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Policy(str, Enum):
    """Indicates whether multitrack input is allowed or required. Required if enabled is true."""

    ALLOW = "ALLOW"
    REQUIRE = "REQUIRE"

    __str__ = str.__str__


PolicyOrStr: TypeAlias = Annotated[Policy | str, open_enum_validator(Policy)]
