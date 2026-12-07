from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterOnPremisesInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterOnPremisesInstanceError:
    def map(self, status_code: int, content: bytes) -> RegisterOnPremisesInstanceErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_on_premises_instance_error_mapper: Final[
    ErrorMapper[RegisterOnPremisesInstanceErrorBody]
] = _RegisterOnPremisesInstanceError()
