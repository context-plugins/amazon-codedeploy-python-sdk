from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSkipWaitTimeForInstanceTermination(str, Enum):
    CODE_DEPLOY_20141006_SKIP_WAIT_TIME_FOR_INSTANCE_TERMINATION = "CodeDeploy_20141006.SkipWaitTimeForInstanceTermination"

    __str__ = str.__str__


XAmzTargetSkipWaitTimeForInstanceTerminationOrStr: TypeAlias = Annotated[
    XAmzTargetSkipWaitTimeForInstanceTermination | str,
    open_enum_validator(XAmzTargetSkipWaitTimeForInstanceTermination),
]
