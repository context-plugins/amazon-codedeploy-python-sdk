from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeploymentInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment associated with the user or Amazon Web Services account."""


class GetDeploymentInputDict(TypedDict):
    deployment_id: str
