from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.validation_exception import ValidationException

ListPlaybackRestrictionPoliciesErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ConflictException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListPlaybackRestrictionPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListPlaybackRestrictionPoliciesErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[ConflictException](content)
            case _:
                return RawError(status_code, content)


list_playback_restriction_policies_error_mapper: Final[
    ErrorMapper[ListPlaybackRestrictionPoliciesErrorBody]
] = _ListPlaybackRestrictionPoliciesError()
