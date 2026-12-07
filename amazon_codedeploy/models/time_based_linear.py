from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TimeBasedLinear(SdkBaseModel):
    linear_percentage: Optional[int] = Field(default=UNSET, alias="linearPercentage")
    """The percentage of traffic that is shifted at the start of each increment of a TimeBasedLinear deployment."""

    linear_interval: Optional[int] = Field(default=UNSET, alias="linearInterval")
    """The number of minutes between each incremental traffic shift of a TimeBasedLinear deployment."""


class TimeBasedLinearDict(TypedDict):
    linear_percentage: NotRequired[int]
    linear_interval: NotRequired[int]
