from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutLifecycleEventHookExecutionStatus(str, Enum):
    CODE_DEPLOY_20141006_PUT_LIFECYCLE_EVENT_HOOK_EXECUTION_STATUS = "CodeDeploy_20141006.PutLifecycleEventHookExecutionStatus"

    __str__ = str.__str__


XAmzTargetPutLifecycleEventHookExecutionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetPutLifecycleEventHookExecutionStatus | str,
    open_enum_validator(XAmzTargetPutLifecycleEventHookExecutionStatus),
]
