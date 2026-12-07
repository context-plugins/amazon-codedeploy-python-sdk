from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDeploymentGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDeploymentGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteDeploymentGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_deployment_group_error_mapper: Final[ErrorMapper[DeleteDeploymentGroupErrorBody]] = _DeleteDeploymentGroupError()
