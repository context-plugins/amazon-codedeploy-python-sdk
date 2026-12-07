from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDeploymentGroupOutput(SdkBaseModel):
    deployment_group_id: Optional[str] = Field(default=UNSET, alias="deploymentGroupId")
    """A unique deployment group ID."""


class CreateDeploymentGroupOutputDict(TypedDict):
    deployment_group_id: NotRequired[str]
