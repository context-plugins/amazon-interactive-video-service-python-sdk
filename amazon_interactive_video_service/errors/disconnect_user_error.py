from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.ivschat_access_denied_exception import IvschatAccessDeniedException
from ..models.ivschat_resource_not_found_exception import IvschatResourceNotFoundException
from ..models.ivschat_throttling_exception import IvschatThrottlingException
from ..models.ivschat_validation_exception import IvschatValidationException

DisconnectUserErrorBody: TypeAlias = (
    IvschatValidationException
    | IvschatAccessDeniedException
    | IvschatResourceNotFoundException
    | IvschatThrottlingException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DisconnectUserError:
    def map(self, status_code: int, content: bytes) -> DisconnectUserErrorBody:
        match status_code:
            case 400:
                return decode_json[IvschatValidationException](content)
            case 403:
                return decode_json[IvschatAccessDeniedException](content)
            case 404:
                return decode_json[IvschatResourceNotFoundException](content)
            case 429:
                return decode_json[IvschatThrottlingException](content)
            case _:
                return RawError(status_code, content)


disconnect_user_error_mapper: Final[ErrorMapper[DisconnectUserErrorBody]] = _DisconnectUserError()
