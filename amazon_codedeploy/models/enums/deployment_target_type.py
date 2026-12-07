from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentTargetType(str, Enum):
    """The deployment type that is specific to the deployment's compute platform or deployments initiated by a
    CloudFormation stack update."""

    INSTANCE_TARGET = "InstanceTarget"
    LAMBDA_TARGET = "LambdaTarget"
    ECS_TARGET = "ECSTarget"
    CLOUD_FORMATION_TARGET = "CloudFormationTarget"

    __str__ = str.__str__


DeploymentTargetTypeOrStr: TypeAlias = Annotated[DeploymentTargetType | str, open_enum_validator(DeploymentTargetType)]
