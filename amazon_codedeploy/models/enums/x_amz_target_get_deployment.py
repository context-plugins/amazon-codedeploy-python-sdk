from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeployment(str, Enum):
    CODE_DEPLOY_20141006_GET_DEPLOYMENT = "CodeDeploy_20141006.GetDeployment"

    __str__ = str.__str__


XAmzTargetGetDeploymentOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeployment | str, open_enum_validator(XAmzTargetGetDeployment)
]
