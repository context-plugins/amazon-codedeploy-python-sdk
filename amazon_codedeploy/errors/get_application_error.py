from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApplicationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApplicationError:
    def map(self, status_code: int, content: bytes) -> GetApplicationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_application_error_mapper: Final[ErrorMapper[GetApplicationErrorBody]] = _GetApplicationError()
