from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

BatchStartViewerSessionRevocationErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ThrottlingException | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchStartViewerSessionRevocationError:
    def map(self, status_code: int, content: bytes) -> BatchStartViewerSessionRevocationErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case _:
                return RawError(status_code, content)


batch_start_viewer_session_revocation_error_mapper: Final[
    ErrorMapper[BatchStartViewerSessionRevocationErrorBody]
] = _BatchStartViewerSessionRevocationError()
