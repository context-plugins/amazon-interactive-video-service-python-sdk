from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.validation_exception import ValidationException

CreateIngestConfigurationErrorBody: TypeAlias = (
    ValidationException | ServiceQuotaExceededException | AccessDeniedException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateIngestConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateIngestConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case _:
                return RawError(status_code, content)


create_ingest_configuration_error_mapper: Final[
    ErrorMapper[CreateIngestConfigurationErrorBody]
] = _CreateIngestConfigurationError()
