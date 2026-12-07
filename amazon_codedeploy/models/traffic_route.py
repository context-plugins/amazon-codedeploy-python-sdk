from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrafficRoute(SdkBaseModel):
    listener_arns: Optional[list[str]] = Field(default=UNSET, alias="listenerArns")
    """The Amazon Resource Name (ARN) of one listener. The listener identifies the route between a target group and a
    load balancer. This is an array of strings with a maximum size of one."""


class TrafficRouteDict(TypedDict):
    listener_arns: NotRequired[list[str]]
