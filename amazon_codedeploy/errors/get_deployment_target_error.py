from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeploymentTargetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeploymentTargetError:
    def map(self, status_code: int, content: bytes) -> GetDeploymentTargetErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_deployment_target_error_mapper: Final[ErrorMapper[GetDeploymentTargetErrorBody]] = _GetDeploymentTargetError()
