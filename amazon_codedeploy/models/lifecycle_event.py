from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .diagnostics import Diagnostics, DiagnosticsDict
from .enums.status_lifecycle_event import StatusLifecycleEventOrStr


class LifecycleEvent(SdkBaseModel):
    lifecycle_event_name: Optional[str] = Field(default=UNSET, alias="lifecycleEventName")
    """The deployment lifecycle event name, such as ApplicationStop, BeforeInstall, AfterInstall, ApplicationStart, or
    ValidateService."""

    diagnostics: Optional[Diagnostics] = UNSET
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """A timestamp that indicates when the deployment lifecycle event started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """A timestamp that indicates when the deployment lifecycle event ended."""

    status: Optional[StatusLifecycleEventOrStr] = UNSET
    """The deployment lifecycle event status: Pending: The deployment lifecycle event is pending. InProgress: The
    deployment lifecycle event is in progress. Succeeded: The deployment lifecycle event ran successfully. Failed: The
    deployment lifecycle event has failed. Skipped: The deployment lifecycle event has been skipped. Unknown: The
    deployment lifecycle event is unknown."""


class LifecycleEventDict(TypedDict):
    lifecycle_event_name: NotRequired[str]
    diagnostics: NotRequired[DiagnosticsDict]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusLifecycleEventOrStr]
