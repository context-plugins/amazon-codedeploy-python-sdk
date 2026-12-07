from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_target import DeploymentTarget, DeploymentTargetDict


class GetDeploymentTargetOutput(SdkBaseModel):
    deployment_target: Optional[DeploymentTarget] = Field(default=UNSET, alias="deploymentTarget")


class GetDeploymentTargetOutputDict(TypedDict):
    deployment_target: NotRequired[DeploymentTargetDict]
