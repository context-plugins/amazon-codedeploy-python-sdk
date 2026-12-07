from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteApplication2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteApplication2Error:
    def map(self, status_code: int, content: bytes) -> DeleteApplication2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_application2_error_mapper: Final[ErrorMapper[DeleteApplication2ErrorBody]] = _DeleteApplication2Error()
