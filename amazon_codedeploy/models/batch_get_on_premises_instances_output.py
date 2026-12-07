from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_info import InstanceInfo, InstanceInfoDict


class BatchGetOnPremisesInstancesOutput(SdkBaseModel):
    instance_infos: Optional[list[InstanceInfo]] = Field(default=UNSET, alias="instanceInfos")
    """Information about the on-premises instances."""


class BatchGetOnPremisesInstancesOutputDict(TypedDict):
    instance_infos: NotRequired[list[InstanceInfoDict]]
