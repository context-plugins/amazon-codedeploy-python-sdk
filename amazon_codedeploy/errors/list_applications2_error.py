from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplications2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplications2Error:
    def map(self, status_code: int, content: bytes) -> ListApplications2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_applications2_error_mapper: Final[ErrorMapper[ListApplications2ErrorBody]] = _ListApplications2Error()
