from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentTargetsOutput(SdkBaseModel):
    target_ids: Optional[list[str]] = Field(default=UNSET, alias="targetIds")
    """The unique IDs of deployment targets."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, a token identifier is also returned. It can be used in a subsequent
    ListDeploymentTargets call to return the next set of deployment targets in the list."""


class ListDeploymentTargetsOutputDict(TypedDict):
    target_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
