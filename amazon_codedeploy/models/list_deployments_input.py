from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.include_only_status import IncludeOnlyStatusOrStr
from .time_range import TimeRange, TimeRangeDict


class ListDeploymentsInput(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account. If applicationName
    is specified, then deploymentGroupName must be specified. If it is not specified, then deploymentGroupName must not
    be specified."""

    deployment_group_name: Optional[str] = Field(default=UNSET, alias="deploymentGroupName")
    """The name of a deployment group for the specified application. If deploymentGroupName is specified, then
    applicationName must be specified. If it is not specified, then applicationName must not be specified."""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """The unique ID of an external resource for returning deployments linked to the external resource."""

    include_only_statuses: Optional[list[IncludeOnlyStatusOrStr]] = Field(default=UNSET, alias="includeOnlyStatuses")
    """A subset of deployments to list by status: Created: Include created deployments in the resulting list. Queued:
    Include queued deployments in the resulting list. In Progress: Include in-progress deployments in the resulting
    list. Succeeded: Include successful deployments in the resulting list. Failed: Include failed deployments in the
    resulting list. Stopped: Include stopped deployments in the resulting list."""

    create_time_range: Optional[TimeRange] = Field(default=UNSET, alias="createTimeRange")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier returned from the previous list deployments call. It can be used to return the next set of
    deployments in the list."""


class ListDeploymentsInputDict(TypedDict):
    application_name: NotRequired[str]
    deployment_group_name: NotRequired[str]
    external_id: NotRequired[str]
    include_only_statuses: NotRequired[list[IncludeOnlyStatusOrStr]]
    create_time_range: NotRequired[TimeRangeDict]
    next_token: NotRequired[str]
