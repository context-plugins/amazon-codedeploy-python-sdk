from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeploymentGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeploymentGroupError:
    def map(self, status_code: int, content: bytes) -> GetDeploymentGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_deployment_group_error_mapper: Final[ErrorMapper[GetDeploymentGroupErrorBody]] = _GetDeploymentGroupError()
