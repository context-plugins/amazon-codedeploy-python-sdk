from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TargetGroupInfo(SdkBaseModel):
    name: Optional[str] = UNSET
    """For blue/green deployments, the name of the target group that instances in the original environment are
    deregistered from, and instances in the replacement environment are registered with. For in-place deployments, the
    name of the target group that instances are deregistered from, so they are not serving traffic during a deployment,
    and then re-registered with after the deployment is complete."""


class TargetGroupInfoDict(TypedDict):
    name: NotRequired[str]
