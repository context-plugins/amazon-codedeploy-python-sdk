from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeploymentTargetInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment."""

    target_id: str = Field(alias="targetId")
    """The unique ID of a deployment target."""


class GetDeploymentTargetInputDict(TypedDict):
    deployment_id: str
    target_id: str
