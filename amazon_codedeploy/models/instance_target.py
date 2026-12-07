from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_label import InstanceLabelOrStr
from .enums.status_instance_target import StatusInstanceTargetOrStr
from .lifecycle_event import LifecycleEvent, LifecycleEventDict


class InstanceTarget(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a deployment."""

    target_id: Optional[str] = Field(default=UNSET, alias="targetId")
    """The unique ID of a deployment target that has a type of instanceTarget."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Name (ARN) of the target."""

    status: Optional[StatusInstanceTargetOrStr] = UNSET
    """The status an EC2/On-premises deployment's target instance."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the target instance was updated by a deployment."""

    lifecycle_events: Optional[list[LifecycleEvent]] = Field(default=UNSET, alias="lifecycleEvents")
    """The lifecycle events of the deployment to this target instance."""

    instance_label: Optional[InstanceLabelOrStr] = Field(default=UNSET, alias="instanceLabel")
    """A label that identifies whether the instance is an original target (BLUE) or a replacement target (GREEN)."""


class InstanceTargetDict(TypedDict):
    deployment_id: NotRequired[str]
    target_id: NotRequired[str]
    target_arn: NotRequired[str]
    status: NotRequired[StatusInstanceTargetOrStr]
    last_updated_at: NotRequired[RFC3339DateTime]
    lifecycle_events: NotRequired[list[LifecycleEventDict]]
    instance_label: NotRequired[InstanceLabelOrStr]
