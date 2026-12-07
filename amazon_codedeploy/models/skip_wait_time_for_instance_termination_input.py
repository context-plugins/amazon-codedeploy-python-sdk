from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SkipWaitTimeForInstanceTerminationInput(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a blue/green deployment for which you want to skip the instance termination wait time."""


class SkipWaitTimeForInstanceTerminationInputDict(TypedDict):
    deployment_id: NotRequired[str]
