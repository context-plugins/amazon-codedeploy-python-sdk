from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeploymentConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeploymentConfigError:
    def map(self, status_code: int, content: bytes) -> GetDeploymentConfigErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_deployment_config_error_mapper: Final[ErrorMapper[GetDeploymentConfigErrorBody]] = _GetDeploymentConfigError()
