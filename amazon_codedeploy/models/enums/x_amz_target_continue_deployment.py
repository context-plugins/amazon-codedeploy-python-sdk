from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetContinueDeployment(str, Enum):
    CODE_DEPLOY_20141006_CONTINUE_DEPLOYMENT = "CodeDeploy_20141006.ContinueDeployment"

    __str__ = str.__str__


XAmzTargetContinueDeploymentOrStr: TypeAlias = Annotated[
    XAmzTargetContinueDeployment | str, open_enum_validator(XAmzTargetContinueDeployment)
]
