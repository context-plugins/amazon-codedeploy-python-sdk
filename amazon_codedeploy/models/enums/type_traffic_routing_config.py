from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTrafficRoutingConfig(str, Enum):
    """The type of traffic shifting (TimeBasedCanary or TimeBasedLinear) used by a deployment configuration."""

    TIME_BASED_CANARY = "TimeBasedCanary"
    TIME_BASED_LINEAR = "TimeBasedLinear"
    ALL_AT_ONCE = "AllAtOnce"

    __str__ = str.__str__


TypeTrafficRoutingConfigOrStr: TypeAlias = Annotated[
    TypeTrafficRoutingConfig | str, open_enum_validator(TypeTrafficRoutingConfig)
]
