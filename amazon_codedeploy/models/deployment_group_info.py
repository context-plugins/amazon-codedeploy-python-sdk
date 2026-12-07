from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_configuration import AlarmConfiguration, AlarmConfigurationDict
from .auto_rollback_configuration import AutoRollbackConfiguration, AutoRollbackConfigurationDict
from .auto_scaling_group import AutoScalingGroup, AutoScalingGroupDict
from .blue_green_deployment_configuration import BlueGreenDeploymentConfiguration, BlueGreenDeploymentConfigurationDict
from .deployment_style import DeploymentStyle, DeploymentStyleDict
from .ec2_deployment_options import Ec2DeploymentOptions, Ec2DeploymentOptionsDict
from .ec2_tag_filter import Ec2TagFilter, Ec2TagFilterDict
from .ec2_tag_set import Ec2TagSet, Ec2TagSetDict
from .ecs_service import EcsService, EcsServiceDict
from .enums.compute_platform_variant_veytha import ComputePlatformVariantVeythaOrStr
from .enums.outdated_instances_strategy import OutdatedInstancesStrategyOrStr
from .last_deployment_info import LastDeploymentInfo, LastDeploymentInfoDict
from .load_balancer_info import LoadBalancerInfo, LoadBalancerInfoDict
from .on_premises_tag_set import OnPremisesTagSet, OnPremisesTagSetDict
from .revision_location import RevisionLocation, RevisionLocationDict
from .tag_filter import TagFilter, TagFilterDict
from .trigger_config import TriggerConfig, TriggerConfigDict


class DeploymentGroupInfo(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The application name."""

    deployment_group_id: Optional[str] = Field(default=UNSET, alias="deploymentGroupId")
    """The deployment group ID."""

    deployment_group_name: Optional[str] = Field(default=UNSET, alias="deploymentGroupName")
    """The deployment group name."""

    deployment_config_name: Optional[str] = Field(default=UNSET, alias="deploymentConfigName")
    """The deployment configuration name."""

    ec2_tag_filters: Optional[list[Ec2TagFilter]] = Field(default=UNSET, alias="ec2TagFilters")
    """The Amazon EC2 tags on which to filter. The deployment group includes EC2 instances with any of the specified
    tags."""

    on_premises_instance_tag_filters: Optional[list[TagFilter]] = Field(
        default=UNSET, alias="onPremisesInstanceTagFilters"
    )
    """The on-premises instance tags on which to filter. The deployment group includes on-premises instances with any of
    the specified tags."""

    auto_scaling_groups: Optional[list[AutoScalingGroup]] = Field(default=UNSET, alias="autoScalingGroups")
    """A list of associated Auto Scaling groups."""

    service_role_arn: Optional[str] = Field(default=UNSET, alias="serviceRoleArn")
    """A service role Amazon Resource Name (ARN) that grants CodeDeploy permission to make calls to Amazon Web Services
    services on your behalf. For more information, see Create a Service Role for CodeDeploy in the CodeDeploy User
    Guide."""

    target_revision: Optional[RevisionLocation] = Field(default=UNSET, alias="targetRevision")
    trigger_configurations: Optional[list[TriggerConfig]] = Field(default=UNSET, alias="triggerConfigurations")
    """Information about triggers associated with the deployment group."""

    alarm_configuration: Optional[AlarmConfiguration] = Field(default=UNSET, alias="alarmConfiguration")
    auto_rollback_configuration: Optional[AutoRollbackConfiguration] = Field(
        default=UNSET, alias="autoRollbackConfiguration"
    )
    deployment_style: Optional[DeploymentStyle] = Field(default=UNSET, alias="deploymentStyle")
    outdated_instances_strategy: Optional[OutdatedInstancesStrategyOrStr] = Field(
        default=UNSET, alias="outdatedInstancesStrategy"
    )
    """Indicates what happens when new Amazon EC2 instances are launched mid-deployment and do not receive the deployed
    application revision. If this option is set to UPDATE or is unspecified, CodeDeploy initiates one or more
    'auto-update outdated instances' deployments to apply the deployed application revision to the new Amazon EC2
    instances. If this option is set to IGNORE, CodeDeploy does not initiate a deployment to update the new Amazon EC2
    instances. This may result in instances having different revisions."""

    blue_green_deployment_configuration: Optional[BlueGreenDeploymentConfiguration] = Field(
        default=UNSET, alias="blueGreenDeploymentConfiguration"
    )
    load_balancer_info: Optional[LoadBalancerInfo] = Field(default=UNSET, alias="loadBalancerInfo")
    last_successful_deployment: Optional[LastDeploymentInfo] = Field(default=UNSET, alias="lastSuccessfulDeployment")
    last_attempted_deployment: Optional[LastDeploymentInfo] = Field(default=UNSET, alias="lastAttemptedDeployment")
    ec2_tag_set: Optional[Ec2TagSet] = Field(default=UNSET, alias="ec2TagSet")
    on_premises_tag_set: Optional[OnPremisesTagSet] = Field(default=UNSET, alias="onPremisesTagSet")
    compute_platform: Optional[ComputePlatformVariantVeythaOrStr] = Field(default=UNSET, alias="computePlatform")
    """The destination platform type for the deployment (Lambda, Server, or ECS)."""

    ecs_services: Optional[list[EcsService]] = Field(default=UNSET, alias="ecsServices")
    """The target Amazon ECS services in the deployment group. This applies only to deployment groups that use the
    Amazon ECS compute platform. A target Amazon ECS service is specified as an Amazon ECS cluster and service name pair
    using the format :."""

    ec2_deployment_options: Optional[Ec2DeploymentOptions] = Field(default=UNSET, alias="ec2DeploymentOptions")
    termination_hook_enabled: Optional[bool] = Field(default=UNSET, alias="terminationHookEnabled")
    """Indicates whether the deployment group was configured to have CodeDeploy install a termination hook into an Auto
    Scaling group. For more information about the termination hook, see How Amazon EC2 Auto Scaling works with
    CodeDeploy in the CodeDeploy User Guide."""


class DeploymentGroupInfoDict(TypedDict):
    application_name: NotRequired[str]
    deployment_group_id: NotRequired[str]
    deployment_group_name: NotRequired[str]
    deployment_config_name: NotRequired[str]
    ec2_tag_filters: NotRequired[list[Ec2TagFilterDict]]
    on_premises_instance_tag_filters: NotRequired[list[TagFilterDict]]
    auto_scaling_groups: NotRequired[list[AutoScalingGroupDict]]
    service_role_arn: NotRequired[str]
    target_revision: NotRequired[RevisionLocationDict]
    trigger_configurations: NotRequired[list[TriggerConfigDict]]
    alarm_configuration: NotRequired[AlarmConfigurationDict]
    auto_rollback_configuration: NotRequired[AutoRollbackConfigurationDict]
    deployment_style: NotRequired[DeploymentStyleDict]
    outdated_instances_strategy: NotRequired[OutdatedInstancesStrategyOrStr]
    blue_green_deployment_configuration: NotRequired[BlueGreenDeploymentConfigurationDict]
    load_balancer_info: NotRequired[LoadBalancerInfoDict]
    last_successful_deployment: NotRequired[LastDeploymentInfoDict]
    last_attempted_deployment: NotRequired[LastDeploymentInfoDict]
    ec2_tag_set: NotRequired[Ec2TagSetDict]
    on_premises_tag_set: NotRequired[OnPremisesTagSetDict]
    compute_platform: NotRequired[ComputePlatformVariantVeythaOrStr]
    ecs_services: NotRequired[list[EcsServiceDict]]
    ec2_deployment_options: NotRequired[Ec2DeploymentOptionsDict]
    termination_hook_enabled: NotRequired[bool]
