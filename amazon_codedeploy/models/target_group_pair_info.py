from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_group_info import TargetGroupInfo, TargetGroupInfoDict
from .traffic_route import TrafficRoute, TrafficRouteDict


class TargetGroupPairInfo(SdkBaseModel):
    target_groups: Optional[list[TargetGroupInfo]] = Field(default=UNSET, alias="targetGroups")
    """One pair of target groups. One is associated with the original task set. The second is associated with the task
    set that serves traffic after the deployment is complete."""

    prod_traffic_route: Optional[TrafficRoute] = Field(default=UNSET, alias="prodTrafficRoute")
    test_traffic_route: Optional[TrafficRoute] = Field(default=UNSET, alias="testTrafficRoute")


class TargetGroupPairInfoDict(TypedDict):
    target_groups: NotRequired[list[TargetGroupInfoDict]]
    prod_traffic_route: NotRequired[TrafficRouteDict]
    test_traffic_route: NotRequired[TrafficRouteDict]
