from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class LastDeploymentInfo(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a deployment."""

    status: Optional[StatusOrStr] = UNSET
    """The status of the most recent deployment."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """A timestamp that indicates when the most recent deployment to the deployment group was complete."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    """A timestamp that indicates when the most recent deployment to the deployment group started."""


class LastDeploymentInfoDict(TypedDict):
    deployment_id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    end_time: NotRequired[RFC3339DateTime]
    create_time: NotRequired[RFC3339DateTime]
