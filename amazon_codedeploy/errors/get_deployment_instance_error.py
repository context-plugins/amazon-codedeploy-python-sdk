from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeploymentInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeploymentInstanceError:
    def map(self, status_code: int, content: bytes) -> GetDeploymentInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_deployment_instance_error_mapper: Final[ErrorMapper[GetDeploymentInstanceErrorBody]] = _GetDeploymentInstanceError()
