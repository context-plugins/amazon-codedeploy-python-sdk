from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_info import DeploymentInfo, DeploymentInfoDict


class BatchGetDeploymentsOutput(SdkBaseModel):
    deployments_info: Optional[list[DeploymentInfo]] = Field(default=UNSET, alias="deploymentsInfo")
    """Information about the deployments."""


class BatchGetDeploymentsOutputDict(TypedDict):
    deployments_info: NotRequired[list[DeploymentInfoDict]]
