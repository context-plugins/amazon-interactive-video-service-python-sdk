from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """If the event is an error event, the error code is provided to give insight into the specific error that occurred.
    If the event is not an error event, this field is null. B_FRAME_PRESENT — The participant's stream includes
    B-frames. For details, see IVS RTMP Publishing. BITRATE_EXCEEDED — The participant exceeded the maximum supported
    bitrate. For details, see Service Quotas. INSUFFICIENT_CAPABILITIES — The participant tried to take an action that
    the participant’s token is not allowed to do. For details on participant capabilities, see the capabilities field in
    CreateParticipantToken. INTERNAL"""

    INSUFFICIENT_CAPABILITIES = "INSUFFICIENT_CAPABILITIES"
    QUOTA_EXCEEDED = "QUOTA_EXCEEDED"
    PUBLISHER_NOT_FOUND = "PUBLISHER_NOT_FOUND"
    BITRATE_EXCEEDED = "BITRATE_EXCEEDED"
    RESOLUTION_EXCEEDED = "RESOLUTION_EXCEEDED"
    STREAM_DURATION_EXCEEDED = "STREAM_DURATION_EXCEEDED"
    INVALID_AUDIO_CODEC = "INVALID_AUDIO_CODEC"
    INVALID_VIDEO_CODEC = "INVALID_VIDEO_CODEC"
    INVALID_PROTOCOL = "INVALID_PROTOCOL"
    INVALID_STREAM_KEY = "INVALID_STREAM_KEY"
    REUSE_OF_STREAM_KEY = "REUSE_OF_STREAM_KEY"
    B_FRAME_PRESENT = "B_FRAME_PRESENT"
    INVALID_INPUT = "INVALID_INPUT"
    INTERNAL_SERVER_EXCEPTION = "INTERNAL_SERVER_EXCEPTION"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
