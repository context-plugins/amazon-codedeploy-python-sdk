from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentType(str, Enum):
    """Indicates whether to run an in-place deployment or a blue/green deployment."""

    IN_PLACE = "IN_PLACE"
    BLUE_GREEN = "BLUE_GREEN"

    __str__ = str.__str__


DeploymentTypeOrStr: TypeAlias = Annotated[DeploymentType | str, open_enum_validator(DeploymentType)]
