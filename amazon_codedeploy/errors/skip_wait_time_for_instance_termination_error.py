from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SkipWaitTimeForInstanceTerminationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SkipWaitTimeForInstanceTerminationError:
    def map(self, status_code: int, content: bytes) -> SkipWaitTimeForInstanceTerminationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


skip_wait_time_for_instance_termination_error_mapper: Final[
    ErrorMapper[SkipWaitTimeForInstanceTerminationErrorBody]
] = _SkipWaitTimeForInstanceTerminationError()
