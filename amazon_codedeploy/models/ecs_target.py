from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ecs_task_set import EcsTaskSet, EcsTaskSetDict
from .enums.status_ecs_target import StatusEcsTargetOrStr
from .lifecycle_event import LifecycleEvent, LifecycleEventDict


class EcsTarget(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a deployment."""

    target_id: Optional[str] = Field(default=UNSET, alias="targetId")
    """The unique ID of a deployment target that has a type of ecsTarget."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Name (ARN) of the target."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the target Amazon ECS application was updated by a deployment."""

    lifecycle_events: Optional[list[LifecycleEvent]] = Field(default=UNSET, alias="lifecycleEvents")
    """The lifecycle events of the deployment to this target Amazon ECS application."""

    status: Optional[StatusEcsTargetOrStr] = UNSET
    """The status an Amazon ECS deployment's target ECS application."""

    task_sets_info: Optional[list[EcsTaskSet]] = Field(default=UNSET, alias="taskSetsInfo")
    """The ECSTaskSet objects associated with the ECS target."""


class EcsTargetDict(TypedDict):
    deployment_id: NotRequired[str]
    target_id: NotRequired[str]
    target_arn: NotRequired[str]
    last_updated_at: NotRequired[RFC3339DateTime]
    lifecycle_events: NotRequired[list[LifecycleEventDict]]
    status: NotRequired[StatusEcsTargetOrStr]
    task_sets_info: NotRequired[list[EcsTaskSetDict]]
