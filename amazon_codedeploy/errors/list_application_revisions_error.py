from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApplicationRevisionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApplicationRevisionsError:
    def map(self, status_code: int, content: bytes) -> ListApplicationRevisionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_application_revisions_error_mapper: Final[
    ErrorMapper[ListApplicationRevisionsErrorBody]
] = _ListApplicationRevisionsError()
