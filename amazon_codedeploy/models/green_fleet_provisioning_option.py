from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_green_fleet_provisioning_option import ActionGreenFleetProvisioningOptionOrStr


class GreenFleetProvisioningOption(SdkBaseModel):
    action: Optional[ActionGreenFleetProvisioningOptionOrStr] = UNSET
    """The method used to add instances to a replacement environment. DISCOVER_EXISTING: Use instances that already
    exist or will be created manually. COPY_AUTO_SCALING_GROUP: Use settings from a specified Auto Scaling group to
    define and create instances in a new Auto Scaling group."""


class GreenFleetProvisioningOptionDict(TypedDict):
    action: NotRequired[ActionGreenFleetProvisioningOptionOrStr]
