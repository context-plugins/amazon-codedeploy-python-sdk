from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddTagsToOnPremisesInstancesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddTagsToOnPremisesInstancesError:
    def map(self, status_code: int, content: bytes) -> AddTagsToOnPremisesInstancesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_tags_to_on_premises_instances_error_mapper: Final[
    ErrorMapper[AddTagsToOnPremisesInstancesErrorBody]
] = _AddTagsToOnPremisesInstancesError()
