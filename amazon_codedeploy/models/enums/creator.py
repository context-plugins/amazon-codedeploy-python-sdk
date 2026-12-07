from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Creator(str, Enum):
    """The means by which the deployment was created: user: A user created the deployment. autoscaling: Amazon EC2 Auto
    Scaling created the deployment. codeDeployRollback: A rollback process created the deployment. CodeDeployAutoUpdate:
    An auto-update process created the deployment when it detected outdated Amazon EC2 instances."""

    USER = "user"
    AUTOSCALING = "autoscaling"
    CODE_DEPLOY_ROLLBACK = "codeDeployRollback"
    CODE_DEPLOY = "CodeDeploy"
    CODE_DEPLOY_AUTO_UPDATE = "CodeDeployAutoUpdate"
    CLOUD_FORMATION = "CloudFormation"
    CLOUD_FORMATION_ROLLBACK = "CloudFormationRollback"
    AUTOSCALING_TERMINATION = "autoscalingTermination"

    __str__ = str.__str__


CreatorOrStr: TypeAlias = Annotated[Creator | str, open_enum_validator(Creator)]
