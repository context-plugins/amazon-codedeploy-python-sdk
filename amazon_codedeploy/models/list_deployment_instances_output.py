from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentInstancesOutput(SdkBaseModel):
    instances_list: Optional[list[str]] = Field(default=UNSET, alias="instancesList")
    """A list of instance IDs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    deployment instances call to return the next set of deployment instances in the list."""


class ListDeploymentInstancesOutputDict(TypedDict):
    instances_list: NotRequired[list[str]]
    next_token: NotRequired[str]
