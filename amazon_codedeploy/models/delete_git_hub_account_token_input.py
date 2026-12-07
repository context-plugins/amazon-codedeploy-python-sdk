from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteGitHubAccountTokenInput(SdkBaseModel):
    token_name: Optional[str] = Field(default=UNSET, alias="tokenName")
    """The name of the GitHub account connection to delete."""


class DeleteGitHubAccountTokenInputDict(TypedDict):
    token_name: NotRequired[str]
