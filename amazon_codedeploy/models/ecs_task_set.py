from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.task_set_label import TaskSetLabelOrStr
from .target_group_info import TargetGroupInfo, TargetGroupInfoDict


class EcsTaskSet(SdkBaseModel):
    identifer: Optional[str] = UNSET
    """A unique ID of an ECSTaskSet."""

    desired_count: Optional[int] = Field(default=UNSET, alias="desiredCount")
    """The number of tasks in a task set. During a deployment that uses the Amazon ECS compute type, CodeDeploy
    instructs Amazon ECS to create a new task set and uses this value to determine how many tasks to create. After the
    updated task set is created, CodeDeploy shifts traffic to the new task set."""

    pending_count: Optional[int] = Field(default=UNSET, alias="pendingCount")
    """The number of tasks in the task set that are in the PENDING status during an Amazon ECS deployment. A task in the
    PENDING state is preparing to enter the RUNNING state. A task set enters the PENDING status when it launches for the
    first time, or when it is restarted after being in the STOPPED state."""

    running_count: Optional[int] = Field(default=UNSET, alias="runningCount")
    """The number of tasks in the task set that are in the RUNNING status during an Amazon ECS deployment. A task in the
    RUNNING state is running and ready for use."""

    status: Optional[str] = UNSET
    """The status of the task set. There are three valid task set statuses: PRIMARY: Indicates the task set is serving
    production traffic. ACTIVE: Indicates the task set is not serving production traffic. DRAINING: Indicates the tasks
    in the task set are being stopped and their corresponding targets are being deregistered from their target group."""

    traffic_weight: Optional[float] = Field(default=UNSET, alias="trafficWeight")
    """The percentage of traffic served by this task set."""

    target_group: Optional[TargetGroupInfo] = Field(default=UNSET, alias="targetGroup")
    task_set_label: Optional[TaskSetLabelOrStr] = Field(default=UNSET, alias="taskSetLabel")
    """A label that identifies whether the ECS task set is an original target (BLUE) or a replacement target (GREEN)."""


class EcsTaskSetDict(TypedDict):
    identifer: NotRequired[str]
    desired_count: NotRequired[int]
    pending_count: NotRequired[int]
    running_count: NotRequired[int]
    status: NotRequired[str]
    traffic_weight: NotRequired[float]
    target_group: NotRequired[TargetGroupInfoDict]
    task_set_label: NotRequired[TaskSetLabelOrStr]
