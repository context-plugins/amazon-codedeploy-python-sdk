from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GitHubLocation(SdkBaseModel):
    repository: Optional[str] = UNSET
    """The GitHub account and repository pair that stores a reference to the commit that represents the bundled
    artifacts for the application revision. Specified as account/repository."""

    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The SHA1 commit ID of the GitHub commit that represents the bundled artifacts for the application revision."""


class GitHubLocationDict(TypedDict):
    repository: NotRequired[str]
    commit_id: NotRequired[str]
