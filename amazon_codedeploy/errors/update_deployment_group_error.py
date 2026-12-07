from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDeploymentGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDeploymentGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateDeploymentGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_deployment_group_error_mapper: Final[ErrorMapper[UpdateDeploymentGroupErrorBody]] = _UpdateDeploymentGroupError()
