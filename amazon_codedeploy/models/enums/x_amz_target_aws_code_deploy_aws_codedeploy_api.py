from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCodeDeployAwsCodedeployApi(str, Enum):
    CODE_DEPLOY_20141006_ADD_TAGS_TO_ON_PREMISES_INSTANCES = "CodeDeploy_20141006.AddTagsToOnPremisesInstances"

    __str__ = str.__str__


XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCodeDeployAwsCodedeployApi | str, open_enum_validator(XAmzTargetAwsCodeDeployAwsCodedeployApi)
]
