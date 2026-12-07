from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDeploymentGroupInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account."""

    deployment_group_name: str = Field(alias="deploymentGroupName")
    """The name of a deployment group for the specified application."""


class DeleteDeploymentGroupInputDict(TypedDict):
    application_name: str
    deployment_group_name: str
