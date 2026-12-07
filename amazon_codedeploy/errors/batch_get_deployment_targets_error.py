from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetDeploymentTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetDeploymentTargetsError:
    def map(self, status_code: int, content: bytes) -> BatchGetDeploymentTargetsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_deployment_targets_error_mapper: Final[
    ErrorMapper[BatchGetDeploymentTargetsErrorBody]
] = _BatchGetDeploymentTargetsError()
