from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compute_platform_variant_veytha import ComputePlatformVariantVeythaOrStr
from .minimum_healthy_hosts import MinimumHealthyHosts, MinimumHealthyHostsDict
from .traffic_routing_config import TrafficRoutingConfig, TrafficRoutingConfigDict
from .zonal_config import ZonalConfig, ZonalConfigDict


class CreateDeploymentConfigInput(SdkBaseModel):
    deployment_config_name: str = Field(alias="deploymentConfigName")
    """The name of the deployment configuration to create."""

    minimum_healthy_hosts: Optional[MinimumHealthyHosts] = Field(default=UNSET, alias="minimumHealthyHosts")
    traffic_routing_config: Optional[TrafficRoutingConfig] = Field(default=UNSET, alias="trafficRoutingConfig")
    compute_platform: Optional[ComputePlatformVariantVeythaOrStr] = Field(default=UNSET, alias="computePlatform")
    """The destination platform type for the deployment (Lambda, Server, or ECS)."""

    zonal_config: Optional[ZonalConfig] = Field(default=UNSET, alias="zonalConfig")


class CreateDeploymentConfigInputDict(TypedDict):
    deployment_config_name: str
    minimum_healthy_hosts: NotRequired[MinimumHealthyHostsDict]
    traffic_routing_config: NotRequired[TrafficRoutingConfigDict]
    compute_platform: NotRequired[ComputePlatformVariantVeythaOrStr]
    zonal_config: NotRequired[ZonalConfigDict]
