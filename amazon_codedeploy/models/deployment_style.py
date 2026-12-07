from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deployment_option import DeploymentOptionOrStr
from .enums.deployment_type import DeploymentTypeOrStr


class DeploymentStyle(SdkBaseModel):
    deployment_type: Optional[DeploymentTypeOrStr] = Field(default=UNSET, alias="deploymentType")
    """Indicates whether to run an in-place deployment or a blue/green deployment."""

    deployment_option: Optional[DeploymentOptionOrStr] = Field(default=UNSET, alias="deploymentOption")
    """Indicates whether to route deployment traffic behind a load balancer."""


class DeploymentStyleDict(TypedDict):
    deployment_type: NotRequired[DeploymentTypeOrStr]
    deployment_option: NotRequired[DeploymentOptionOrStr]
