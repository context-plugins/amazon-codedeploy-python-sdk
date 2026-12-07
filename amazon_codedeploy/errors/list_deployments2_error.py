from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDeployments2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDeployments2Error:
    def map(self, status_code: int, content: bytes) -> ListDeployments2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_deployments2_error_mapper: Final[ErrorMapper[ListDeployments2ErrorBody]] = _ListDeployments2Error()
