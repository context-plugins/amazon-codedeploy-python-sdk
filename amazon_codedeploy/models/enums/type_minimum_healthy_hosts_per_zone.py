from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMinimumHealthyHostsPerZone(str, Enum):
    """The type associated with the MinimumHealthyHostsPerZone option."""

    HOST_COUNT = "HOST_COUNT"
    FLEET_PERCENT = "FLEET_PERCENT"

    __str__ = str.__str__


TypeMinimumHealthyHostsPerZoneOrStr: TypeAlias = Annotated[
    TypeMinimumHealthyHostsPerZone | str, open_enum_validator(TypeMinimumHealthyHostsPerZone)
]
