from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deployment_wait_type import DeploymentWaitTypeOrStr


class ContinueDeploymentInput(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a blue/green deployment for which you want to start rerouting traffic to the replacement
    environment."""

    deployment_wait_type: Optional[DeploymentWaitTypeOrStr] = Field(default=UNSET, alias="deploymentWaitType")
    """The status of the deployment's waiting period. READY_WAIT indicates that the deployment is ready to start
    shifting traffic. TERMINATION_WAIT indicates that the traffic is shifted, but the original target is not
    terminated."""


class ContinueDeploymentInputDict(TypedDict):
    deployment_id: NotRequired[str]
    deployment_wait_type: NotRequired[DeploymentWaitTypeOrStr]
