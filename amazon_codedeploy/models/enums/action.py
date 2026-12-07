from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action to take on instances in the original environment after a successful blue/green deployment. TERMINATE:
    Instances are terminated after a specified wait time. KEEP_ALIVE: Instances are left running after they are
    deregistered from the load balancer and removed from the deployment group."""

    TERMINATE = "TERMINATE"
    KEEP_ALIVE = "KEEP_ALIVE"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
