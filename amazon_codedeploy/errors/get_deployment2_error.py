from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeployment2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeployment2Error:
    def map(self, status_code: int, content: bytes) -> GetDeployment2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_deployment2_error_mapper: Final[ErrorMapper[GetDeployment2ErrorBody]] = _GetDeployment2Error()
