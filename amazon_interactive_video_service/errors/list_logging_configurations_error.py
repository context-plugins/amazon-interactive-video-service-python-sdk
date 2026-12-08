from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.ivschat_access_denied_exception import IvschatAccessDeniedException
from ..models.ivschat_validation_exception import IvschatValidationException

ListLoggingConfigurationsErrorBody: TypeAlias = IvschatValidationException | IvschatAccessDeniedException | RawError


@dataclass(frozen=True, slots=True)
class _ListLoggingConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListLoggingConfigurationsErrorBody:
        match status_code:
            case 400:
                return decode_json[IvschatValidationException](content)
            case 403:
                return decode_json[IvschatAccessDeniedException](content)
            case _:
                return RawError(status_code, content)


list_logging_configurations_error_mapper: Final[
    ErrorMapper[ListLoggingConfigurationsErrorBody]
] = _ListLoggingConfigurationsError()
