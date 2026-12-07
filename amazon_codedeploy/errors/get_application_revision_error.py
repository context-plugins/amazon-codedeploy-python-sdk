from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApplicationRevisionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApplicationRevisionError:
    def map(self, status_code: int, content: bytes) -> GetApplicationRevisionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_application_revision_error_mapper: Final[
    ErrorMapper[GetApplicationRevisionErrorBody]
] = _GetApplicationRevisionError()
