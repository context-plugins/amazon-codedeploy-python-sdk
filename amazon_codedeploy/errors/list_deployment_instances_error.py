from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDeploymentInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDeploymentInstancesError:
    def map(self, status_code: int, content: bytes) -> ListDeploymentInstancesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_deployment_instances_error_mapper: Final[
    ErrorMapper[ListDeploymentInstancesErrorBody]
] = _ListDeploymentInstancesError()
