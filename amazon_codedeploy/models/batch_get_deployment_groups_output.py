from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_group_info import DeploymentGroupInfo, DeploymentGroupInfoDict


class BatchGetDeploymentGroupsOutput(SdkBaseModel):
    deployment_groups_info: Optional[list[DeploymentGroupInfo]] = Field(default=UNSET, alias="deploymentGroupsInfo")
    """Information about the deployment groups."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Information about errors that might have occurred during the API call."""


class BatchGetDeploymentGroupsOutputDict(TypedDict):
    deployment_groups_info: NotRequired[list[DeploymentGroupInfoDict]]
    error_message: NotRequired[str]
