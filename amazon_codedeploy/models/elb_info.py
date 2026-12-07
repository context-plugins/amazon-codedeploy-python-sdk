from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElbInfo(SdkBaseModel):
    name: Optional[str] = UNSET
    """For blue/green deployments, the name of the Classic Load Balancer that is used to route traffic from original
    instances to replacement instances in a blue/green deployment. For in-place deployments, the name of the Classic
    Load Balancer that instances are deregistered from so they are not serving traffic during a deployment, and then
    re-registered with after the deployment is complete."""


class ElbInfoDict(TypedDict):
    name: NotRequired[str]
