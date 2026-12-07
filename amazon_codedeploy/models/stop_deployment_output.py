from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_stop_deployment_output import StatusStopDeploymentOutputOrStr


class StopDeploymentOutput(SdkBaseModel):
    status: Optional[StatusStopDeploymentOutputOrStr] = UNSET
    """The status of the stop deployment operation: Pending: The stop operation is pending. Succeeded: The stop
    operation was successful."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """An accompanying status message."""


class StopDeploymentOutputDict(TypedDict):
    status: NotRequired[StatusStopDeploymentOutputOrStr]
    status_message: NotRequired[str]
