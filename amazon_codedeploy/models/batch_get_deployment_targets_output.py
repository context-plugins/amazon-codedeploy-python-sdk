from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_target import DeploymentTarget, DeploymentTargetDict


class BatchGetDeploymentTargetsOutput(SdkBaseModel):
    deployment_targets: Optional[list[DeploymentTarget]] = Field(default=UNSET, alias="deploymentTargets")
    """A list of target objects for a deployment. Each target object contains details about the target, such as its
    status and lifecycle events. The type of the target objects depends on the deployment' compute platform.
    EC2/On-premises: Each target object is an Amazon EC2 or on-premises instance. Lambda: The target object is a
    specific version of an Lambda function. Amazon ECS: The target object is an Amazon ECS service. CloudFormation: The
    target object is an CloudFormation blue/green deployment."""


class BatchGetDeploymentTargetsOutputDict(TypedDict):
    deployment_targets: NotRequired[list[DeploymentTargetDict]]
