from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveTagsFromOnPremisesInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveTagsFromOnPremisesInstancesError:
    def map(self, status_code: int, content: bytes) -> RemoveTagsFromOnPremisesInstancesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_tags_from_on_premises_instances_error_mapper: Final[
    ErrorMapper[RemoveTagsFromOnPremisesInstancesErrorBody]
] = _RemoveTagsFromOnPremisesInstancesError()
