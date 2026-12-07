from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_scaling_group_processes_to_suspend import AutoScalingGroupProcessesToSuspendOrStr


class Ec2DeploymentOptions(SdkBaseModel):
    auto_scaling_group_processes_to_suspend: Optional[list[AutoScalingGroupProcessesToSuspendOrStr]] = Field(
        default=UNSET, alias="autoScalingGroupProcessesToSuspend"
    )
    """The Amazon EC2 Auto Scaling processes to suspend during the deployment. CodeDeploy suspends these processes
    before it deploys to instances in an Auto Scaling group, and resumes them when the deployment succeeds, fails, or is
    stopped. Valid values are Terminate, AZRebalance, InstanceRefresh, and ScheduledActions. This parameter applies only
    to in-place deployments on the EC2/On-premises compute platform. If the list is empty, or if the deployment does not
    target instances in an Auto Scaling group, no processes are suspended. The service role for the deployment group
    must have permission to call"""


class Ec2DeploymentOptionsDict(TypedDict):
    auto_scaling_group_processes_to_suspend: NotRequired[list[AutoScalingGroupProcessesToSuspendOrStr]]
