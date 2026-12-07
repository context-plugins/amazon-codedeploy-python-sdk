from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateApplication2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateApplication2Error:
    def map(self, status_code: int, content: bytes) -> UpdateApplication2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_application2_error_mapper: Final[ErrorMapper[UpdateApplication2ErrorBody]] = _UpdateApplication2Error()
