from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutLifecycleEventHookExecutionStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutLifecycleEventHookExecutionStatusError:
    def map(self, status_code: int, content: bytes) -> PutLifecycleEventHookExecutionStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_lifecycle_event_hook_execution_status_error_mapper: Final[
    ErrorMapper[PutLifecycleEventHookExecutionStatusErrorBody]
] = _PutLifecycleEventHookExecutionStatusError()
