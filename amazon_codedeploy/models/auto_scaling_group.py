from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoScalingGroup(SdkBaseModel):
    name: Optional[str] = UNSET
    """The Auto Scaling group name."""

    hook: Optional[str] = UNSET
    """The name of the launch hook that CodeDeploy installed into the Auto Scaling group. For more information about the
    launch hook, see How Amazon EC2 Auto Scaling works with CodeDeploy in the CodeDeploy User Guide."""

    termination_hook: Optional[str] = Field(default=UNSET, alias="terminationHook")
    """The name of the termination hook that CodeDeploy installed into the Auto Scaling group. For more information
    about the termination hook, see Enabling termination deployments during Auto Scaling scale-in events in the
    CodeDeploy User Guide."""


class AutoScalingGroupDict(TypedDict):
    name: NotRequired[str]
    hook: NotRequired[str]
    termination_hook: NotRequired[str]
