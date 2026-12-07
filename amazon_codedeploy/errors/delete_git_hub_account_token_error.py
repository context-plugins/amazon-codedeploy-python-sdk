from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteGitHubAccountTokenErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteGitHubAccountTokenError:
    def map(self, status_code: int, content: bytes) -> DeleteGitHubAccountTokenErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_git_hub_account_token_error_mapper: Final[
    ErrorMapper[DeleteGitHubAccountTokenErrorBody]
] = _DeleteGitHubAccountTokenError()
