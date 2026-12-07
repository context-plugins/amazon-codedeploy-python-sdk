from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetApplications2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetApplications2Error:
    def map(self, status_code: int, content: bytes) -> BatchGetApplications2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_applications2_error_mapper: Final[ErrorMapper[BatchGetApplications2ErrorBody]] = _BatchGetApplications2Error()
