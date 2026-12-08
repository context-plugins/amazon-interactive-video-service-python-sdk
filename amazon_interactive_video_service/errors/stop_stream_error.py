from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.channel_not_broadcasting import ChannelNotBroadcasting
from ..models.stream_unavailable import StreamUnavailable
from ..models.validation_exception import ValidationException

StopStreamErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ChannelNotBroadcasting | StreamUnavailable | RawError
)


@dataclass(frozen=True, slots=True)
class _StopStreamError:
    def map(self, status_code: int, content: bytes) -> StopStreamErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ChannelNotBroadcasting](content)
            case 503:
                return decode_json[StreamUnavailable](content)
            case _:
                return RawError(status_code, content)


stop_stream_error_mapper: Final[ErrorMapper[StopStreamErrorBody]] = _StopStreamError()
