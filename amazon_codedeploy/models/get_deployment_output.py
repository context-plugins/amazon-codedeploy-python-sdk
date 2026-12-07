from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_info import DeploymentInfo, DeploymentInfoDict


class GetDeploymentOutput(SdkBaseModel):
    deployment_info: Optional[DeploymentInfo] = Field(default=UNSET, alias="deploymentInfo")


class GetDeploymentOutputDict(TypedDict):
    deployment_info: NotRequired[DeploymentInfoDict]
