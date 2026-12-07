from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterOnPremisesInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterOnPremisesInstanceError:
    def map(self, status_code: int, content: bytes) -> DeregisterOnPremisesInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_on_premises_instance_error_mapper: Final[
    ErrorMapper[DeregisterOnPremisesInstanceErrorBody]
] = _DeregisterOnPremisesInstanceError()
