from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetDeploymentInstancesInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment."""

    instance_ids: list[str] = Field(alias="instanceIds")
    """The unique IDs of instances used in the deployment. The maximum number of instance IDs you can specify is 25."""


class BatchGetDeploymentInstancesInputDict(TypedDict):
    deployment_id: str
    instance_ids: list[str]
