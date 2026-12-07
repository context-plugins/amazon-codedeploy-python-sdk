from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDeploymentConfigOutput(SdkBaseModel):
    deployment_config_id: Optional[str] = Field(default=UNSET, alias="deploymentConfigId")
    """A unique deployment configuration ID."""


class CreateDeploymentConfigOutputDict(TypedDict):
    deployment_config_id: NotRequired[str]
