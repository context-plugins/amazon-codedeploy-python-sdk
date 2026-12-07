from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterApplicationRevision(str, Enum):
    CODE_DEPLOY_20141006_REGISTER_APPLICATION_REVISION = "CodeDeploy_20141006.RegisterApplicationRevision"

    __str__ = str.__str__


XAmzTargetRegisterApplicationRevisionOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterApplicationRevision | str, open_enum_validator(XAmzTargetRegisterApplicationRevision)
]
