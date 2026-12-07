from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_type import InstanceTypeOrStr
from .enums.status_instance_summary import StatusInstanceSummaryOrStr
from .lifecycle_event import LifecycleEvent, LifecycleEventDict


class InstanceSummary(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a deployment."""

    instance_id: Optional[str] = Field(default=UNSET, alias="instanceId")
    """The instance ID."""

    status: Optional[StatusInstanceSummaryOrStr] = UNSET
    """The deployment status for this instance: Pending: The deployment is pending for this instance. In Progress: The
    deployment is in progress for this instance. Succeeded: The deployment has succeeded for this instance. Failed: The
    deployment has failed for this instance. Skipped: The deployment has been skipped for this instance. Unknown: The
    deployment status is unknown for this instance."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """A timestamp that indicates when the instance information was last updated."""

    lifecycle_events: Optional[list[LifecycleEvent]] = Field(default=UNSET, alias="lifecycleEvents")
    """A list of lifecycle events for this instance."""

    instance_type: Optional[InstanceTypeOrStr] = Field(default=UNSET, alias="instanceType")
    """Information about which environment an instance belongs to in a blue/green deployment. BLUE: The instance is part
    of the original environment. GREEN: The instance is part of the replacement environment."""


class InstanceSummaryDict(TypedDict):
    deployment_id: NotRequired[str]
    instance_id: NotRequired[str]
    status: NotRequired[StatusInstanceSummaryOrStr]
    last_updated_at: NotRequired[RFC3339DateTime]
    lifecycle_events: NotRequired[list[LifecycleEventDict]]
    instance_type: NotRequired[InstanceTypeOrStr]
