from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeploymentInstanceInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment."""

    instance_id: str = Field(alias="instanceId")
    """The unique ID of an instance in the deployment group."""


class GetDeploymentInstanceInputDict(TypedDict):
    deployment_id: str
    instance_id: str
