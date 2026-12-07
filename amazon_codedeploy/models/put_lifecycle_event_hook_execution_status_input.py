from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_put_lifecycle_event_hook_execution_status_input import (
    StatusPutLifecycleEventHookExecutionStatusInputOrStr,
)


class PutLifecycleEventHookExecutionStatusInput(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a deployment. Pass this ID to a Lambda function that validates a deployment lifecycle event."""

    lifecycle_event_hook_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleEventHookExecutionId")
    """The execution ID of a deployment's lifecycle hook. A deployment lifecycle hook is specified in the hooks section
    of the AppSpec file."""

    status: Optional[StatusPutLifecycleEventHookExecutionStatusInputOrStr] = UNSET
    """The result of a Lambda function that validates a deployment lifecycle event. The values listed in Valid Values
    are valid for lifecycle statuses in general; however, only Succeeded and Failed can be passed successfully in your
    API call."""


class PutLifecycleEventHookExecutionStatusInputDict(TypedDict):
    deployment_id: NotRequired[str]
    lifecycle_event_hook_execution_id: NotRequired[str]
    status: NotRequired[StatusPutLifecycleEventHookExecutionStatusInputOrStr]
