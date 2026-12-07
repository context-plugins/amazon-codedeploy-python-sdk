from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteGitHubAccountTokenOutput(SdkBaseModel):
    token_name: Optional[str] = Field(default=UNSET, alias="tokenName")
    """The name of the GitHub account connection that was deleted."""


class DeleteGitHubAccountTokenOutputDict(TypedDict):
    token_name: NotRequired[str]
