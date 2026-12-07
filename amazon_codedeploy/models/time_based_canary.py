from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeBasedCanary(SdkBaseModel):
    canary_percentage: Optional[int] = Field(default=UNSET, alias="canaryPercentage")
    """The percentage of traffic to shift in the first increment of a TimeBasedCanary deployment."""

    canary_interval: Optional[int] = Field(default=UNSET, alias="canaryInterval")
    """The number of minutes between the first and second traffic shifts of a TimeBasedCanary deployment."""


class TimeBasedCanaryDict(TypedDict):
    canary_percentage: NotRequired[int]
    canary_interval: NotRequired[int]
