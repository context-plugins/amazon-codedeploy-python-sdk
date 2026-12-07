from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterApplicationRevisionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterApplicationRevisionError:
    def map(self, status_code: int, content: bytes) -> RegisterApplicationRevisionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_application_revision_error_mapper: Final[
    ErrorMapper[RegisterApplicationRevisionErrorBody]
] = _RegisterApplicationRevisionError()
