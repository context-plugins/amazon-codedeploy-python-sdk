from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_tag_filter import Ec2TagFilter, Ec2TagFilterDict
from .ec2_tag_set import Ec2TagSet, Ec2TagSetDict


class TargetInstances(SdkBaseModel):
    tag_filters: Optional[list[Ec2TagFilter]] = Field(default=UNSET, alias="tagFilters")
    """The tag filter key, type, and value used to identify Amazon EC2 instances in a replacement environment for a
    blue/green deployment. Cannot be used in the same call as ec2TagSet."""

    auto_scaling_groups: Optional[list[str]] = Field(default=UNSET, alias="autoScalingGroups")
    """The names of one or more Auto Scaling groups to identify a replacement environment for a blue/green
    deployment."""

    ec2_tag_set: Optional[Ec2TagSet] = Field(default=UNSET, alias="ec2TagSet")


class TargetInstancesDict(TypedDict):
    tag_filters: NotRequired[list[Ec2TagFilterDict]]
    auto_scaling_groups: NotRequired[list[str]]
    ec2_tag_set: NotRequired[Ec2TagSetDict]
