from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApplicationsOutput(SdkBaseModel):
    applications: Optional[list[str]] = UNSET
    """A list of application names."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    applications call to return the next set of applications in the list."""


class ListApplicationsOutputDict(TypedDict):
    applications: NotRequired[list[str]]
    next_token: NotRequired[str]
