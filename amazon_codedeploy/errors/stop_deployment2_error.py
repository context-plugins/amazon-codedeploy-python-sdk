from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopDeployment2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopDeployment2Error:
    def map(self, status_code: int, content: bytes) -> StopDeployment2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_deployment2_error_mapper: Final[ErrorMapper[StopDeployment2ErrorBody]] = _StopDeployment2Error()
