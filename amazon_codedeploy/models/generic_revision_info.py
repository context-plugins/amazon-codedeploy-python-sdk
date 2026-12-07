from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GenericRevisionInfo(SdkBaseModel):
    description: Optional[str] = UNSET
    """A comment about the revision."""

    deployment_groups: Optional[list[str]] = Field(default=UNSET, alias="deploymentGroups")
    """The deployment groups for which this is the current target revision."""

    first_used_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstUsedTime")
    """When the revision was first used by CodeDeploy."""

    last_used_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUsedTime")
    """When the revision was last used by CodeDeploy."""

    register_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registerTime")
    """When the revision was registered with CodeDeploy."""


class GenericRevisionInfoDict(TypedDict):
    description: NotRequired[str]
    deployment_groups: NotRequired[list[str]]
    first_used_time: NotRequired[RFC3339DateTime]
    last_used_time: NotRequired[RFC3339DateTime]
    register_time: NotRequired[RFC3339DateTime]
