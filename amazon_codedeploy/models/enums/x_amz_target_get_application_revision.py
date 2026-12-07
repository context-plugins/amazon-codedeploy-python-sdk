from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApplicationRevision(str, Enum):
    CODE_DEPLOY_20141006_GET_APPLICATION_REVISION = "CodeDeploy_20141006.GetApplicationRevision"

    __str__ = str.__str__


XAmzTargetGetApplicationRevisionOrStr: TypeAlias = Annotated[
    XAmzTargetGetApplicationRevision | str, open_enum_validator(XAmzTargetGetApplicationRevision)
]
