from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_cloud_formation_target import StatusCloudFormationTargetOrStr
from .lifecycle_event import LifecycleEvent, LifecycleEventDict


class CloudFormationTarget(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of an CloudFormation blue/green deployment."""

    target_id: Optional[str] = Field(default=UNSET, alias="targetId")
    """The unique ID of a deployment target that has a type of CloudFormationTarget."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the target application was updated by an CloudFormation blue/green deployment."""

    lifecycle_events: Optional[list[LifecycleEvent]] = Field(default=UNSET, alias="lifecycleEvents")
    """The lifecycle events of the CloudFormation blue/green deployment to this target application."""

    status: Optional[StatusCloudFormationTargetOrStr] = UNSET
    """The status of an CloudFormation blue/green deployment's target application."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type for the CloudFormation blue/green deployment."""

    target_version_weight: Optional[float] = Field(default=UNSET, alias="targetVersionWeight")
    """The percentage of production traffic that the target version of an CloudFormation blue/green deployment
    receives."""


class CloudFormationTargetDict(TypedDict):
    deployment_id: NotRequired[str]
    target_id: NotRequired[str]
    last_updated_at: NotRequired[RFC3339DateTime]
    lifecycle_events: NotRequired[list[LifecycleEventDict]]
    status: NotRequired[StatusCloudFormationTargetOrStr]
    resource_type: NotRequired[str]
    target_version_weight: NotRequired[float]
