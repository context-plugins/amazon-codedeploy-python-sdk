from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApplication2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApplication2Error:
    def map(self, status_code: int, content: bytes) -> GetApplication2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_application2_error_mapper: Final[ErrorMapper[GetApplication2ErrorBody]] = _GetApplication2Error()
