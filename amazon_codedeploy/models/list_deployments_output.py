from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentsOutput(SdkBaseModel):
    deployments: Optional[list[str]] = UNSET
    """A list of deployment IDs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    deployments call to return the next set of deployments in the list."""


class ListDeploymentsOutputDict(TypedDict):
    deployments: NotRequired[list[str]]
    next_token: NotRequired[str]
