from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.ivschat_access_denied_exception import IvschatAccessDeniedException
from ..models.ivschat_conflict_exception import IvschatConflictException
from ..models.ivschat_resource_not_found_exception import IvschatResourceNotFoundException
from ..models.ivschat_service_quota_exceeded_exception import IvschatServiceQuotaExceededException
from ..models.ivschat_validation_exception import IvschatValidationException

CreateLoggingConfigurationErrorBody: TypeAlias = (
    IvschatValidationException
    | IvschatServiceQuotaExceededException
    | IvschatAccessDeniedException
    | IvschatResourceNotFoundException
    | IvschatConflictException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateLoggingConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateLoggingConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[IvschatValidationException](content)
            case 402:
                return decode_json[IvschatServiceQuotaExceededException](content)
            case 403:
                return decode_json[IvschatAccessDeniedException](content)
            case 404:
                return decode_json[IvschatResourceNotFoundException](content)
            case 409:
                return decode_json[IvschatConflictException](content)
            case _:
                return RawError(status_code, content)


create_logging_configuration_error_mapper: Final[
    ErrorMapper[CreateLoggingConfigurationErrorBody]
] = _CreateLoggingConfigurationError()
