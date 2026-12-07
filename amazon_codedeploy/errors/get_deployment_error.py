from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeploymentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeploymentError:
    def map(self, status_code: int, content: bytes) -> GetDeploymentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_deployment_error_mapper: Final[ErrorMapper[GetDeploymentErrorBody]] = _GetDeploymentError()
