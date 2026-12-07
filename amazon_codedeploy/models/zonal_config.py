from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .minimum_healthy_hosts_per_zone import MinimumHealthyHostsPerZone, MinimumHealthyHostsPerZoneDict


class ZonalConfig(SdkBaseModel):
    first_zone_monitor_duration_in_seconds: Optional[int] = Field(
        default=UNSET, alias="firstZoneMonitorDurationInSeconds"
    )
    """The period of time, in seconds, that CodeDeploy must wait after completing a deployment to the first Availability
    Zone. CodeDeploy will wait this amount of time before starting a deployment to the second Availability Zone. You
    might set this option if you want to allow extra bake time for the first Availability Zone. If you don't specify a
    value for firstZoneMonitorDurationInSeconds, then CodeDeploy uses the monitorDurationInSeconds value for the first
    Availability Zone. For more information about the zonal configuration feature, see zonal configuration in the
    CodeDeploy User Guide."""

    monitor_duration_in_seconds: Optional[int] = Field(default=UNSET, alias="monitorDurationInSeconds")
    """The period of time, in seconds, that CodeDeploy must wait after completing a deployment to an Availability Zone.
    CodeDeploy will wait this amount of time before starting a deployment to the next Availability Zone. Consider adding
    a monitor duration to give the deployment some time to prove itself (or 'bake') in one Availability Zone before it
    is released in the next zone. If you don't specify a monitorDurationInSeconds, CodeDeploy starts deploying to the
    next Availability Zone immediately. For more information about the zonal configuration feature, see zonal
    configuration in the CodeDeploy Use"""

    minimum_healthy_hosts_per_zone: Optional[MinimumHealthyHostsPerZone] = Field(
        default=UNSET, alias="minimumHealthyHostsPerZone"
    )


class ZonalConfigDict(TypedDict):
    first_zone_monitor_duration_in_seconds: NotRequired[int]
    monitor_duration_in_seconds: NotRequired[int]
    minimum_healthy_hosts_per_zone: NotRequired[MinimumHealthyHostsPerZoneDict]
