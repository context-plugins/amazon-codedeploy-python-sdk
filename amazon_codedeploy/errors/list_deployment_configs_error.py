from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDeploymentConfigsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDeploymentConfigsError:
    def map(self, status_code: int, content: bytes) -> ListDeploymentConfigsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_deployment_configs_error_mapper: Final[ErrorMapper[ListDeploymentConfigsErrorBody]] = _ListDeploymentConfigsError()
