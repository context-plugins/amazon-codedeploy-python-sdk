from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDeployment2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDeployment2Error:
    def map(self, status_code: int, content: bytes) -> CreateDeployment2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_deployment2_error_mapper: Final[ErrorMapper[CreateDeployment2ErrorBody]] = _CreateDeployment2Error()
