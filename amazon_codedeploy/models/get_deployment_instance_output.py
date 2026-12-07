from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_summary import InstanceSummary, InstanceSummaryDict


class GetDeploymentInstanceOutput(SdkBaseModel):
    instance_summary: Optional[InstanceSummary] = Field(default=UNSET, alias="instanceSummary")


class GetDeploymentInstanceOutputDict(TypedDict):
    instance_summary: NotRequired[InstanceSummaryDict]
