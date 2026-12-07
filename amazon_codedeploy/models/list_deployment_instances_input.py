from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_status_filter import InstanceStatusFilterOrStr
from .enums.instance_type_filter import InstanceTypeFilterOrStr


class ListDeploymentInstancesInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier returned from the previous list deployment instances call. It can be used to return the next set of
    deployment instances in the list."""

    instance_status_filter: Optional[list[InstanceStatusFilterOrStr]] = Field(
        default=UNSET, alias="instanceStatusFilter"
    )
    """A subset of instances to list by status: Pending: Include those instances with pending deployments. InProgress:
    Include those instances where deployments are still in progress. Succeeded: Include those instances with successful
    deployments. Failed: Include those instances with failed deployments. Skipped: Include those instances with skipped
    deployments. Unknown: Include those instances with deployments in an unknown state."""

    instance_type_filter: Optional[list[InstanceTypeFilterOrStr]] = Field(default=UNSET, alias="instanceTypeFilter")
    """The set of instances in a blue/green deployment, either those in the original environment ("BLUE") or those in
    the replacement environment ("GREEN"), for which you want to view instance information."""


class ListDeploymentInstancesInputDict(TypedDict):
    deployment_id: str
    next_token: NotRequired[str]
    instance_status_filter: NotRequired[list[InstanceStatusFilterOrStr]]
    instance_type_filter: NotRequired[list[InstanceTypeFilterOrStr]]
