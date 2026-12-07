from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGreenFleetProvisioningOption(str, Enum):
    """The method used to add instances to a replacement environment. DISCOVER_EXISTING: Use instances that already
    exist or will be created manually. COPY_AUTO_SCALING_GROUP: Use settings from a specified Auto Scaling group to
    define and create instances in a new Auto Scaling group."""

    DISCOVER_EXISTING = "DISCOVER_EXISTING"
    COPY_AUTO_SCALING_GROUP = "COPY_AUTO_SCALING_GROUP"

    __str__ = str.__str__


ActionGreenFleetProvisioningOptionOrStr: TypeAlias = Annotated[
    ActionGreenFleetProvisioningOption | str, open_enum_validator(ActionGreenFleetProvisioningOption)
]
