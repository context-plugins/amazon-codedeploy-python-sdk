from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_config_info import DeploymentConfigInfo, DeploymentConfigInfoDict


class GetDeploymentConfigOutput(SdkBaseModel):
    deployment_config_info: Optional[DeploymentConfigInfo] = Field(default=UNSET, alias="deploymentConfigInfo")


class GetDeploymentConfigOutputDict(TypedDict):
    deployment_config_info: NotRequired[DeploymentConfigInfoDict]
