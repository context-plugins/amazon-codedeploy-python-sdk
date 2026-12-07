from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopDeploymentInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment."""

    auto_rollback_enabled: Optional[bool] = Field(default=UNSET, alias="autoRollbackEnabled")
    """Indicates, when a deployment is stopped, whether instances that have been updated should be rolled back to the
    previous version of the application revision."""


class StopDeploymentInputDict(TypedDict):
    deployment_id: str
    auto_rollback_enabled: NotRequired[bool]
