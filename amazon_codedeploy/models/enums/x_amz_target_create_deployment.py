from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDeployment(str, Enum):
    CODE_DEPLOY_20141006_CREATE_DEPLOYMENT = "CodeDeploy_20141006.CreateDeployment"

    __str__ = str.__str__


XAmzTargetCreateDeploymentOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDeployment | str, open_enum_validator(XAmzTargetCreateDeployment)
]
