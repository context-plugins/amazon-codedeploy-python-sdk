from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class BlueInstanceTerminationOption(SdkBaseModel):
    action: Optional[ActionOrStr] = UNSET
    """The action to take on instances in the original environment after a successful blue/green deployment. TERMINATE:
    Instances are terminated after a specified wait time. KEEP_ALIVE: Instances are left running after they are
    deregistered from the load balancer and removed from the deployment group."""

    termination_wait_time_in_minutes: Optional[int] = Field(default=UNSET, alias="terminationWaitTimeInMinutes")
    """For an Amazon EC2 deployment, the number of minutes to wait after a successful blue/green deployment before
    terminating instances from the original environment. For an Amazon ECS deployment, the number of minutes before
    deleting the original (blue) task set. During an Amazon ECS deployment, CodeDeploy shifts traffic from the original
    (blue) task set to a replacement (green) task set. The maximum setting is 2880 minutes (2 days)."""


class BlueInstanceTerminationOptionDict(TypedDict):
    action: NotRequired[ActionOrStr]
    termination_wait_time_in_minutes: NotRequired[int]
