from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Protocol(str, Enum):
    """Type of ingest protocol that the participant employs for broadcasting."""

    UNKNOWN = "UNKNOWN"
    WHIP = "WHIP"
    RTMP = "RTMP"
    RTMPS = "RTMPS"

    __str__ = str.__str__


ProtocolOrStr: TypeAlias = Annotated[Protocol | str, open_enum_validator(Protocol)]
