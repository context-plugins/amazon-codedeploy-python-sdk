from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDeploymentConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDeploymentConfigError:
    def map(self, status_code: int, content: bytes) -> CreateDeploymentConfigErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_deployment_config_error_mapper: Final[
    ErrorMapper[CreateDeploymentConfigErrorBody]
] = _CreateDeploymentConfigError()
