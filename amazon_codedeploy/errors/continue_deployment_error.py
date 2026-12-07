from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContinueDeploymentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContinueDeploymentError:
    def map(self, status_code: int, content: bytes) -> ContinueDeploymentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


continue_deployment_error_mapper: Final[ErrorMapper[ContinueDeploymentErrorBody]] = _ContinueDeploymentError()
