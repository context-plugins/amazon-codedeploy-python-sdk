from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDeploymentTargetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDeploymentTargetsError:
    def map(self, status_code: int, content: bytes) -> ListDeploymentTargetsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_deployment_targets_error_mapper: Final[ErrorMapper[ListDeploymentTargetsErrorBody]] = _ListDeploymentTargetsError()
