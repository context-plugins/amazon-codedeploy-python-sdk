from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeploymentConfigs(str, Enum):
    CODE_DEPLOY_20141006_LIST_DEPLOYMENT_CONFIGS = "CodeDeploy_20141006.ListDeploymentConfigs"

    __str__ = str.__str__


XAmzTargetListDeploymentConfigsOrStr: TypeAlias = Annotated[
    XAmzTargetListDeploymentConfigs | str, open_enum_validator(XAmzTargetListDeploymentConfigs)
]
