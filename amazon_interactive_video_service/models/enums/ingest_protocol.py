from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IngestProtocol(str, Enum):
    """Type of ingest protocol that the user employs for broadcasting."""

    RTMP = "RTMP"
    RTMPS = "RTMPS"

    __str__ = str.__str__


IngestProtocolOrStr: TypeAlias = Annotated[IngestProtocol | str, open_enum_validator(IngestProtocol)]
