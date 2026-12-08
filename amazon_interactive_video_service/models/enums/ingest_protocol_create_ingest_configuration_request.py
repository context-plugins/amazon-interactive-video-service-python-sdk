from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IngestProtocolCreateIngestConfigurationRequest(str, Enum):
    """Type of ingest protocol that the user employs to broadcast. If this is set to RTMP, insecureIngest must be set to
    true."""

    RTMP = "RTMP"
    RTMPS = "RTMPS"

    __str__ = str.__str__


IngestProtocolCreateIngestConfigurationRequestOrStr: TypeAlias = Annotated[
    IngestProtocolCreateIngestConfigurationRequest | str,
    open_enum_validator(IngestProtocolCreateIngestConfigurationRequest),
]
