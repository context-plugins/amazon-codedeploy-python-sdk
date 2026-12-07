from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_on_timeout import ActionOnTimeoutOrStr


class DeploymentReadyOption(SdkBaseModel):
    action_on_timeout: Optional[ActionOnTimeoutOrStr] = Field(default=UNSET, alias="actionOnTimeout")
    """Information about when to reroute traffic from an original environment to a replacement environment in a
    blue/green deployment. CONTINUE_DEPLOYMENT: Register new instances with the load balancer immediately after the new
    application revision is installed on the instances in the replacement environment. STOP_DEPLOYMENT: Do not register
    new instances with a load balancer unless traffic rerouting is started using ContinueDeployment. If traffic
    rerouting is not started before the end of the specified wait period, the deployment status is changed to
    Stopped."""

    wait_time_in_minutes: Optional[int] = Field(default=UNSET, alias="waitTimeInMinutes")
    """The number of minutes to wait before the status of a blue/green deployment is changed to Stopped if rerouting is
    not started manually. Applies only to the STOP_DEPLOYMENT option for actionOnTimeout."""


class DeploymentReadyOptionDict(TypedDict):
    action_on_timeout: NotRequired[ActionOnTimeoutOrStr]
    wait_time_in_minutes: NotRequired[int]
