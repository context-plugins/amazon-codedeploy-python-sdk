from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetApplicationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetApplicationsError:
    def map(self, status_code: int, content: bytes) -> BatchGetApplicationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_applications_error_mapper: Final[ErrorMapper[BatchGetApplicationsErrorBody]] = _BatchGetApplicationsError()
