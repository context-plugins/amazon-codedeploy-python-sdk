from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDeploymentConfig(str, Enum):
    CODE_DEPLOY_20141006_DELETE_DEPLOYMENT_CONFIG = "CodeDeploy_20141006.DeleteDeploymentConfig"

    __str__ = str.__str__


XAmzTargetDeleteDeploymentConfigOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDeploymentConfig | str, open_enum_validator(XAmzTargetDeleteDeploymentConfig)
]
