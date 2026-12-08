from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.validation_exception import ValidationException

ListPlaybackKeyPairsErrorBody: TypeAlias = ValidationException | AccessDeniedException | RawError


@dataclass(frozen=True, slots=True)
class _ListPlaybackKeyPairsError:
    def map(self, status_code: int, content: bytes) -> ListPlaybackKeyPairsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case _:
                return RawError(status_code, content)


list_playback_key_pairs_error_mapper: Final[ErrorMapper[ListPlaybackKeyPairsErrorBody]] = _ListPlaybackKeyPairsError()
