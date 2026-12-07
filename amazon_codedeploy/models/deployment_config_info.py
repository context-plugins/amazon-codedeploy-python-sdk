from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compute_platform_variant_veytha import ComputePlatformVariantVeythaOrStr
from .minimum_healthy_hosts import MinimumHealthyHosts, MinimumHealthyHostsDict
from .traffic_routing_config import TrafficRoutingConfig, TrafficRoutingConfigDict
from .zonal_config import ZonalConfig, ZonalConfigDict


class DeploymentConfigInfo(SdkBaseModel):
    deployment_config_id: Optional[str] = Field(default=UNSET, alias="deploymentConfigId")
    """The deployment configuration ID."""

    deployment_config_name: Optional[str] = Field(default=UNSET, alias="deploymentConfigName")
    """The deployment configuration name."""

    minimum_healthy_hosts: Optional[MinimumHealthyHosts] = Field(default=UNSET, alias="minimumHealthyHosts")
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    """The time at which the deployment configuration was created."""

    compute_platform: Optional[ComputePlatformVariantVeythaOrStr] = Field(default=UNSET, alias="computePlatform")
    """The destination platform type for the deployment (Lambda, Server, or ECS)."""

    traffic_routing_config: Optional[TrafficRoutingConfig] = Field(default=UNSET, alias="trafficRoutingConfig")
    zonal_config: Optional[ZonalConfig] = Field(default=UNSET, alias="zonalConfig")


class DeploymentConfigInfoDict(TypedDict):
    deployment_config_id: NotRequired[str]
    deployment_config_name: NotRequired[str]
    minimum_healthy_hosts: NotRequired[MinimumHealthyHostsDict]
    create_time: NotRequired[RFC3339DateTime]
    compute_platform: NotRequired[ComputePlatformVariantVeythaOrStr]
    traffic_routing_config: NotRequired[TrafficRoutingConfigDict]
    zonal_config: NotRequired[ZonalConfigDict]
