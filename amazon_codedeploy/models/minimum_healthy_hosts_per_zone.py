from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_minimum_healthy_hosts_per_zone import TypeMinimumHealthyHostsPerZoneOrStr


class MinimumHealthyHostsPerZone(SdkBaseModel):
    type_: Optional[TypeMinimumHealthyHostsPerZoneOrStr] = Field(default=UNSET, alias="type")
    """The type associated with the MinimumHealthyHostsPerZone option."""

    value: Optional[int] = UNSET
    """The value associated with the MinimumHealthyHostsPerZone option."""


class MinimumHealthyHostsPerZoneDict(TypedDict):
    type_: NotRequired[TypeMinimumHealthyHostsPerZoneOrStr]
    value: NotRequired[int]
