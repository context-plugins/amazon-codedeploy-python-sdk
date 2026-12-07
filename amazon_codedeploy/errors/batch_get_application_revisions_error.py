from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetApplicationRevisionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetApplicationRevisionsError:
    def map(self, status_code: int, content: bytes) -> BatchGetApplicationRevisionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_application_revisions_error_mapper: Final[
    ErrorMapper[BatchGetApplicationRevisionsErrorBody]
] = _BatchGetApplicationRevisionsError()
