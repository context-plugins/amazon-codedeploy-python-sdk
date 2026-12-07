from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_group import AutoScalingGroup, AutoScalingGroupDict


class DeleteDeploymentGroupOutput(SdkBaseModel):
    hooks_not_cleaned_up: Optional[list[AutoScalingGroup]] = Field(default=UNSET, alias="hooksNotCleanedUp")
    """If the output contains no data, and the corresponding deployment group contained at least one Auto Scaling group,
    CodeDeploy successfully removed all corresponding Auto Scaling lifecycle event hooks from the Amazon EC2 instances
    in the Auto Scaling group. If the output contains data, CodeDeploy could not remove some Auto Scaling lifecycle
    event hooks from the Amazon EC2 instances in the Auto Scaling group."""


class DeleteDeploymentGroupOutputDict(TypedDict):
    hooks_not_cleaned_up: NotRequired[list[AutoScalingGroupDict]]
