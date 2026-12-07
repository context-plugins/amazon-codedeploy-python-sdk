from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeploymentConfigInput(SdkBaseModel):
    deployment_config_name: str = Field(alias="deploymentConfigName")
    """The name of a deployment configuration associated with the user or Amazon Web Services account."""


class GetDeploymentConfigInputDict(TypedDict):
    deployment_config_name: str
