from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeploymentConfig(str, Enum):
    CODE_DEPLOY_20141006_GET_DEPLOYMENT_CONFIG = "CodeDeploy_20141006.GetDeploymentConfig"

    __str__ = str.__str__


XAmzTargetGetDeploymentConfigOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeploymentConfig | str, open_enum_validator(XAmzTargetGetDeploymentConfig)
]
