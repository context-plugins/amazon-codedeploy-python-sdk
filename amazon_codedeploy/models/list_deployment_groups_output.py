from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentGroupsOutput(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The application name."""

    deployment_groups: Optional[list[str]] = Field(default=UNSET, alias="deploymentGroups")
    """A list of deployment group names."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    deployment groups call to return the next set of deployment groups in the list."""


class ListDeploymentGroupsOutputDict(TypedDict):
    application_name: NotRequired[str]
    deployment_groups: NotRequired[list[str]]
    next_token: NotRequired[str]
