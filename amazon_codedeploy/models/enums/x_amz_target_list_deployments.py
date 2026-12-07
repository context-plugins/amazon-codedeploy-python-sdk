from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeployments(str, Enum):
    CODE_DEPLOY_20141006_LIST_DEPLOYMENTS = "CodeDeploy_20141006.ListDeployments"

    __str__ = str.__str__


XAmzTargetListDeploymentsOrStr: TypeAlias = Annotated[
    XAmzTargetListDeployments | str, open_enum_validator(XAmzTargetListDeployments)
]
