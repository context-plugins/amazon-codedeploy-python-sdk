from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RollbackInfo(SdkBaseModel):
    rollback_deployment_id: Optional[str] = Field(default=UNSET, alias="rollbackDeploymentId")
    """The ID of the deployment rollback."""

    rollback_triggering_deployment_id: Optional[str] = Field(default=UNSET, alias="rollbackTriggeringDeploymentId")
    """The deployment ID of the deployment that was underway and triggered a rollback deployment because it failed or
    was stopped."""

    rollback_message: Optional[str] = Field(default=UNSET, alias="rollbackMessage")
    """Information that describes the status of a deployment rollback (for example, whether the deployment can't be
    rolled back, is in progress, failed, or succeeded)."""


class RollbackInfoDict(TypedDict):
    rollback_deployment_id: NotRequired[str]
    rollback_triggering_deployment_id: NotRequired[str]
    rollback_message: NotRequired[str]
