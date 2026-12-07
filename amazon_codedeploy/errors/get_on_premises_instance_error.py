from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOnPremisesInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOnPremisesInstanceError:
    def map(self, status_code: int, content: bytes) -> GetOnPremisesInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_on_premises_instance_error_mapper: Final[
    ErrorMapper[GetOnPremisesInstanceErrorBody]
] = _GetOnPremisesInstanceError()
