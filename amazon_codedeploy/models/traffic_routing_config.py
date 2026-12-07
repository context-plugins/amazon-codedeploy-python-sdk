from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_traffic_routing_config import TypeTrafficRoutingConfigOrStr
from .time_based_canary import TimeBasedCanary, TimeBasedCanaryDict
from .time_based_linear import TimeBasedLinear, TimeBasedLinearDict


class TrafficRoutingConfig(SdkBaseModel):
    type_: Optional[TypeTrafficRoutingConfigOrStr] = Field(default=UNSET, alias="type")
    """The type of traffic shifting (TimeBasedCanary or TimeBasedLinear) used by a deployment configuration."""

    time_based_canary: Optional[TimeBasedCanary] = Field(default=UNSET, alias="timeBasedCanary")
    time_based_linear: Optional[TimeBasedLinear] = Field(default=UNSET, alias="timeBasedLinear")


class TrafficRoutingConfigDict(TypedDict):
    type_: NotRequired[TypeTrafficRoutingConfigOrStr]
    time_based_canary: NotRequired[TimeBasedCanaryDict]
    time_based_linear: NotRequired[TimeBasedLinearDict]
