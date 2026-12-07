from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetDeploymentInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetDeploymentInstancesError:
    def map(self, status_code: int, content: bytes) -> BatchGetDeploymentInstancesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_deployment_instances_error_mapper: Final[
    ErrorMapper[BatchGetDeploymentInstancesErrorBody]
] = _BatchGetDeploymentInstancesError()
