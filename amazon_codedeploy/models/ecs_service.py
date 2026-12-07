from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcsService(SdkBaseModel):
    service_name: Optional[str] = Field(default=UNSET, alias="serviceName")
    """The name of the target Amazon ECS service."""

    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    """The name of the cluster that the Amazon ECS service is associated with."""


class EcsServiceDict(TypedDict):
    service_name: NotRequired[str]
    cluster_name: NotRequired[str]
