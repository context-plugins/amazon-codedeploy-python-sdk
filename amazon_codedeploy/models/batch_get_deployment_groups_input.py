from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetDeploymentGroupsInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the applicable user or Amazon Web Services account."""

    deployment_group_names: list[str] = Field(alias="deploymentGroupNames")
    """The names of the deployment groups."""


class BatchGetDeploymentGroupsInputDict(TypedDict):
    application_name: str
    deployment_group_names: list[str]
