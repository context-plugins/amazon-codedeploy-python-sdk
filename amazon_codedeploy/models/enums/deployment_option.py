from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentOption(str, Enum):
    """Indicates whether to route deployment traffic behind a load balancer."""

    WITH_TRAFFIC_CONTROL = "WITH_TRAFFIC_CONTROL"
    WITHOUT_TRAFFIC_CONTROL = "WITHOUT_TRAFFIC_CONTROL"

    __str__ = str.__str__


DeploymentOptionOrStr: TypeAlias = Annotated[DeploymentOption | str, open_enum_validator(DeploymentOption)]
