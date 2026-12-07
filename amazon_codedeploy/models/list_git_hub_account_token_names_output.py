from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListGitHubAccountTokenNamesOutput(SdkBaseModel):
    token_name_list: Optional[list[str]] = Field(default=UNSET, alias="tokenNameList")
    """A list of names of connections to GitHub accounts."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent
    ListGitHubAccountTokenNames call to return the next set of names in the list."""


class ListGitHubAccountTokenNamesOutputDict(TypedDict):
    token_name_list: NotRequired[list[str]]
    next_token: NotRequired[str]
