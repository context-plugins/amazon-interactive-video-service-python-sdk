from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.service_unavailable import ServiceUnavailable
from ..models.validation_exception import ValidationException

BatchGetStreamKeyErrorBody: TypeAlias = ValidationException | AccessDeniedException | ServiceUnavailable | RawError


@dataclass(frozen=True, slots=True)
class _BatchGetStreamKeyError:
    def map(self, status_code: int, content: bytes) -> BatchGetStreamKeyErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 503:
                return decode_json[ServiceUnavailable](content)
            case _:
                return RawError(status_code, content)


batch_get_stream_key_error_mapper: Final[ErrorMapper[BatchGetStreamKeyErrorBody]] = _BatchGetStreamKeyError()
