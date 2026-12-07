from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoScalingGroupProcessesToSuspend(str, Enum):
    TERMINATE = "Terminate"
    AZ_REBALANCE = "AZRebalance"
    INSTANCE_REFRESH = "InstanceRefresh"
    SCHEDULED_ACTIONS = "ScheduledActions"

    __str__ = str.__str__


AutoScalingGroupProcessesToSuspendOrStr: TypeAlias = Annotated[
    AutoScalingGroupProcessesToSuspend | str, open_enum_validator(AutoScalingGroupProcessesToSuspend)
]
