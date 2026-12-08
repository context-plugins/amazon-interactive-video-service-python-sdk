from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.channel_not_broadcasting import ChannelNotBroadcasting
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

InsertAdBreakErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | ChannelNotBroadcasting
    | ConflictException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _InsertAdBreakError:
    def map(self, status_code: int, content: bytes) -> InsertAdBreakErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ChannelNotBroadcasting](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


insert_ad_break_error_mapper: Final[ErrorMapper[InsertAdBreakErrorBody]] = _InsertAdBreakError()
