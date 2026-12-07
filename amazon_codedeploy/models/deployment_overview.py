from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeploymentOverview(SdkBaseModel):
    pending: Optional[int] = Field(default=UNSET, alias="Pending")
    """The number of instances in the deployment in a pending state."""

    in_progress: Optional[int] = Field(default=UNSET, alias="InProgress")
    """The number of instances in which the deployment is in progress."""

    succeeded: Optional[int] = Field(default=UNSET, alias="Succeeded")
    """The number of instances in the deployment to which revisions have been successfully deployed."""

    failed: Optional[int] = Field(default=UNSET, alias="Failed")
    """The number of instances in the deployment in a failed state."""

    skipped: Optional[int] = Field(default=UNSET, alias="Skipped")
    """The number of instances in the deployment in a skipped state."""

    ready: Optional[int] = Field(default=UNSET, alias="Ready")
    """The number of instances in a replacement environment ready to receive traffic in a blue/green deployment."""


class DeploymentOverviewDict(TypedDict):
    pending: NotRequired[int]
    in_progress: NotRequired[int]
    succeeded: NotRequired[int]
    failed: NotRequired[int]
    skipped: NotRequired[int]
    ready: NotRequired[int]
