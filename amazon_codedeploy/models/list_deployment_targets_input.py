from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentTargetsInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token identifier returned from the previous ListDeploymentTargets call. It can be used to return the next set
    of deployment targets in the list."""

    target_filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="targetFilters")
    """A key used to filter the returned targets. The two valid values are: TargetStatus - A TargetStatus filter string
    can be Failed, InProgress, Pending, Ready, Skipped, Succeeded, or Unknown. ServerInstanceLabel - A
    ServerInstanceLabel filter string can be Blue or Green."""


class ListDeploymentTargetsInputDict(TypedDict):
    deployment_id: str
    next_token: NotRequired[str]
    target_filters: NotRequired[dict[str, Any]]
