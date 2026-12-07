from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_info import InstanceInfo, InstanceInfoDict


class GetOnPremisesInstanceOutput(SdkBaseModel):
    instance_info: Optional[InstanceInfo] = Field(default=UNSET, alias="instanceInfo")


class GetOnPremisesInstanceOutputDict(TypedDict):
    instance_info: NotRequired[InstanceInfoDict]
