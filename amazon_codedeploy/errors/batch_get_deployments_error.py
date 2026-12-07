from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetDeploymentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetDeploymentsError:
    def map(self, status_code: int, content: bytes) -> BatchGetDeploymentsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_deployments_error_mapper: Final[ErrorMapper[BatchGetDeploymentsErrorBody]] = _BatchGetDeploymentsError()
