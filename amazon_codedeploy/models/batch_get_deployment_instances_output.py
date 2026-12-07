from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_summary import InstanceSummary, InstanceSummaryDict


class BatchGetDeploymentInstancesOutput(SdkBaseModel):
    instances_summary: Optional[list[InstanceSummary]] = Field(default=UNSET, alias="instancesSummary")
    """Information about the instance."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Information about errors that might have occurred during the API call."""


class BatchGetDeploymentInstancesOutputDict(TypedDict):
    instances_summary: NotRequired[list[InstanceSummaryDict]]
    error_message: NotRequired[str]
