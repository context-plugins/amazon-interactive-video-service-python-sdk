from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.channel_not_broadcasting import ChannelNotBroadcasting
from ..models.validation_exception import ValidationException

GetStreamErrorBody: TypeAlias = ValidationException | AccessDeniedException | ChannelNotBroadcasting | RawError


@dataclass(frozen=True, slots=True)
class _GetStreamError:
    def map(self, status_code: int, content: bytes) -> GetStreamErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ChannelNotBroadcasting](content)
            case _:
                return RawError(status_code, content)


get_stream_error_mapper: Final[ErrorMapper[GetStreamErrorBody]] = _GetStreamError()
