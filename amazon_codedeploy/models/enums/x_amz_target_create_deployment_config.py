from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDeploymentConfig(str, Enum):
    CODE_DEPLOY_20141006_CREATE_DEPLOYMENT_CONFIG = "CodeDeploy_20141006.CreateDeploymentConfig"

    __str__ = str.__str__


XAmzTargetCreateDeploymentConfigOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDeploymentConfig | str, open_enum_validator(XAmzTargetCreateDeploymentConfig)
]
