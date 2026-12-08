from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.channel_not_broadcasting import ChannelNotBroadcasting
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

PutMetadataErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ChannelNotBroadcasting | ThrottlingException | RawError
)


@dataclass(frozen=True, slots=True)
class _PutMetadataError:
    def map(self, status_code: int, content: bytes) -> PutMetadataErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[ChannelNotBroadcasting](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case _:
                return RawError(status_code, content)


put_metadata_error_mapper: Final[ErrorMapper[PutMetadataErrorBody]] = _PutMetadataError()
