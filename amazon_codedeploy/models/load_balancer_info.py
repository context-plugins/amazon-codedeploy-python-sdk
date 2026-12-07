from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .elb_info import ElbInfo, ElbInfoDict
from .target_group_info import TargetGroupInfo, TargetGroupInfoDict
from .target_group_pair_info import TargetGroupPairInfo, TargetGroupPairInfoDict


class LoadBalancerInfo(SdkBaseModel):
    elb_info_list: Optional[list[ElbInfo]] = Field(default=UNSET, alias="elbInfoList")
    """An array that contains information about the load balancers to use for load balancing in a deployment. If you're
    using Classic Load Balancers, specify those load balancers in this array. You can add up to 10 load balancers to the
    array. If you're using Application Load Balancers or Network Load Balancers, use the targetGroupInfoList array
    instead of this one."""

    target_group_info_list: Optional[list[TargetGroupInfo]] = Field(default=UNSET, alias="targetGroupInfoList")
    """An array that contains information about the target groups to use for load balancing in a deployment. If you're
    using Application Load Balancers and Network Load Balancers, specify their associated target groups in this array.
    You can add up to 10 target groups to the array. If you're using Classic Load Balancers, use the elbInfoList array
    instead of this one."""

    target_group_pair_info_list: Optional[list[TargetGroupPairInfo]] = Field(
        default=UNSET, alias="targetGroupPairInfoList"
    )
    """The target group pair information. This is an array of TargeGroupPairInfo objects with a maximum size of one."""


class LoadBalancerInfoDict(TypedDict):
    elb_info_list: NotRequired[list[ElbInfoDict]]
    target_group_info_list: NotRequired[list[TargetGroupInfoDict]]
    target_group_pair_info_list: NotRequired[list[TargetGroupPairInfoDict]]
