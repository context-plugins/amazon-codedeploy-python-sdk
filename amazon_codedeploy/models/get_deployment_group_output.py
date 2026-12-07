from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_group_info import DeploymentGroupInfo, DeploymentGroupInfoDict


class GetDeploymentGroupOutput(SdkBaseModel):
    deployment_group_info: Optional[DeploymentGroupInfo] = Field(default=UNSET, alias="deploymentGroupInfo")


class GetDeploymentGroupOutputDict(TypedDict):
    deployment_group_info: NotRequired[DeploymentGroupInfoDict]
