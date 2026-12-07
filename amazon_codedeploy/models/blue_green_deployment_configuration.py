from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blue_instance_termination_option import BlueInstanceTerminationOption, BlueInstanceTerminationOptionDict
from .deployment_ready_option import DeploymentReadyOption, DeploymentReadyOptionDict
from .green_fleet_provisioning_option import GreenFleetProvisioningOption, GreenFleetProvisioningOptionDict


class BlueGreenDeploymentConfiguration(SdkBaseModel):
    terminate_blue_instances_on_deployment_success: Optional[BlueInstanceTerminationOption] = Field(
        default=UNSET, alias="terminateBlueInstancesOnDeploymentSuccess"
    )
    deployment_ready_option: Optional[DeploymentReadyOption] = Field(default=UNSET, alias="deploymentReadyOption")
    green_fleet_provisioning_option: Optional[GreenFleetProvisioningOption] = Field(
        default=UNSET, alias="greenFleetProvisioningOption"
    )


class BlueGreenDeploymentConfigurationDict(TypedDict):
    terminate_blue_instances_on_deployment_success: NotRequired[BlueInstanceTerminationOptionDict]
    deployment_ready_option: NotRequired[DeploymentReadyOptionDict]
    green_fleet_provisioning_option: NotRequired[GreenFleetProvisioningOptionDict]
