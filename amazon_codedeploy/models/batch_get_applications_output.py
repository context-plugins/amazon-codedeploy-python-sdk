from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_info import ApplicationInfo, ApplicationInfoDict


class BatchGetApplicationsOutput(SdkBaseModel):
    applications_info: Optional[list[ApplicationInfo]] = Field(default=UNSET, alias="applicationsInfo")
    """Information about the applications."""


class BatchGetApplicationsOutputDict(TypedDict):
    applications_info: NotRequired[list[ApplicationInfoDict]]
