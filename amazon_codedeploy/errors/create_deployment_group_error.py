from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDeploymentGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDeploymentGroupError:
    def map(self, status_code: int, content: bytes) -> CreateDeploymentGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_deployment_group_error_mapper: Final[ErrorMapper[CreateDeploymentGroupErrorBody]] = _CreateDeploymentGroupError()
