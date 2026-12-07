from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_formation_target import CloudFormationTarget, CloudFormationTargetDict
from .ecs_target import EcsTarget, EcsTargetDict
from .enums.deployment_target_type import DeploymentTargetTypeOrStr
from .instance_target import InstanceTarget, InstanceTargetDict
from .lambda_target import LambdaTarget, LambdaTargetDict


class DeploymentTarget(SdkBaseModel):
    deployment_target_type: Optional[DeploymentTargetTypeOrStr] = Field(default=UNSET, alias="deploymentTargetType")
    """The deployment type that is specific to the deployment's compute platform or deployments initiated by a
    CloudFormation stack update."""

    instance_target: Optional[InstanceTarget] = Field(default=UNSET, alias="instanceTarget")
    lambda_target: Optional[LambdaTarget] = Field(default=UNSET, alias="lambdaTarget")
    ecs_target: Optional[EcsTarget] = Field(default=UNSET, alias="ecsTarget")
    cloud_formation_target: Optional[CloudFormationTarget] = Field(default=UNSET, alias="cloudFormationTarget")


class DeploymentTargetDict(TypedDict):
    deployment_target_type: NotRequired[DeploymentTargetTypeOrStr]
    instance_target: NotRequired[InstanceTargetDict]
    lambda_target: NotRequired[LambdaTargetDict]
    ecs_target: NotRequired[EcsTargetDict]
    cloud_formation_target: NotRequired[CloudFormationTargetDict]
