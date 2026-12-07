from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutLifecycleEventHookExecutionStatusOutput(SdkBaseModel):
    lifecycle_event_hook_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleEventHookExecutionId")
    """The execution ID of the lifecycle event hook. A hook is specified in the hooks section of the deployment's
    AppSpec file."""


class PutLifecycleEventHookExecutionStatusOutputDict(TypedDict):
    lifecycle_event_hook_execution_id: NotRequired[str]
