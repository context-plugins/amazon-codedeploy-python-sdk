from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListOnPremisesInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListOnPremisesInstancesError:
    def map(self, status_code: int, content: bytes) -> ListOnPremisesInstancesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_on_premises_instances_error_mapper: Final[
    ErrorMapper[ListOnPremisesInstancesErrorBody]
] = _ListOnPremisesInstancesError()
