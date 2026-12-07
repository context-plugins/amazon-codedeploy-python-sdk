from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_configuration import AlarmConfiguration, AlarmConfigurationDict
from .auto_rollback_configuration import AutoRollbackConfiguration, AutoRollbackConfigurationDict
from .blue_green_deployment_configuration import BlueGreenDeploymentConfiguration, BlueGreenDeploymentConfigurationDict
from .deployment_style import DeploymentStyle, DeploymentStyleDict
from .ec2_deployment_options import Ec2DeploymentOptions, Ec2DeploymentOptionsDict
from .ec2_tag_filter import Ec2TagFilter, Ec2TagFilterDict
from .ec2_tag_set import Ec2TagSet, Ec2TagSetDict
from .ecs_service import EcsService, EcsServiceDict
from .enums.outdated_instances_strategy import OutdatedInstancesStrategyOrStr
from .load_balancer_info import LoadBalancerInfo, LoadBalancerInfoDict
from .on_premises_tag_set import OnPremisesTagSet, OnPremisesTagSetDict
from .tag_filter import TagFilter, TagFilterDict
from .trigger_config import TriggerConfig, TriggerConfigDict


class UpdateDeploymentGroupInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The application name that corresponds to the deployment group to update."""

    current_deployment_group_name: str = Field(alias="currentDeploymentGroupName")
    """The current name of the deployment group."""

    new_deployment_group_name: Optional[str] = Field(default=UNSET, alias="newDeploymentGroupName")
    """The new name of the deployment group, if you want to change it."""

    deployment_config_name: Optional[str] = Field(default=UNSET, alias="deploymentConfigName")
    """The replacement deployment configuration name to use, if you want to change it."""

    ec2_tag_filters: Optional[list[Ec2TagFilter]] = Field(default=UNSET, alias="ec2TagFilters")
    """The replacement set of Amazon EC2 tags on which to filter, if you want to change them. To keep the existing tags,
    enter their names. To remove tags, do not enter any tag names."""

    on_premises_instance_tag_filters: Optional[list[TagFilter]] = Field(
        default=UNSET, alias="onPremisesInstanceTagFilters"
    )
    """The replacement set of on-premises instance tags on which to filter, if you want to change them. To keep the
    existing tags, enter their names. To remove tags, do not enter any tag names."""

    auto_scaling_groups: Optional[list[str]] = Field(default=UNSET, alias="autoScalingGroups")
    """The replacement list of Auto Scaling groups to be included in the deployment group, if you want to change them.
    To keep the Auto Scaling groups, enter their names or do not specify this parameter. To remove Auto Scaling groups,
    specify a non-null empty list of Auto Scaling group names to detach all CodeDeploy-managed Auto Scaling lifecycle
    hooks. For examples, see Amazon EC2 instances in an Amazon EC2 Auto Scaling group fail to launch and receive the
    error "Heartbeat Timeout" in the CodeDeploy User Guide."""

    service_role_arn: Optional[str] = Field(default=UNSET, alias="serviceRoleArn")
    """A replacement ARN for the service role, if you want to change it."""

    trigger_configurations: Optional[list[TriggerConfig]] = Field(default=UNSET, alias="triggerConfigurations")
    """Information about triggers to change when the deployment group is updated. For examples, see Edit a Trigger in a
    CodeDeploy Deployment Group in the CodeDeploy User Guide."""

    alarm_configuration: Optional[AlarmConfiguration] = Field(default=UNSET, alias="alarmConfiguration")
    auto_rollback_configuration: Optional[AutoRollbackConfiguration] = Field(
        default=UNSET, alias="autoRollbackConfiguration"
    )
    outdated_instances_strategy: Optional[OutdatedInstancesStrategyOrStr] = Field(
        default=UNSET, alias="outdatedInstancesStrategy"
    )
    """Indicates what happens when new Amazon EC2 instances are launched mid-deployment and do not receive the deployed
    application revision. If this option is set to UPDATE or is unspecified, CodeDeploy initiates one or more
    'auto-update outdated instances' deployments to apply the deployed application revision to the new Amazon EC2
    instances. If this option is set to IGNORE, CodeDeploy does not initiate a deployment to update the new Amazon EC2
    instances. This may result in instances having different revisions."""

    deployment_style: Optional[DeploymentStyle] = Field(default=UNSET, alias="deploymentStyle")
    blue_green_deployment_configuration: Optional[BlueGreenDeploymentConfiguration] = Field(
        default=UNSET, alias="blueGreenDeploymentConfiguration"
    )
    load_balancer_info: Optional[LoadBalancerInfo] = Field(default=UNSET, alias="loadBalancerInfo")
    ec2_tag_set: Optional[Ec2TagSet] = Field(default=UNSET, alias="ec2TagSet")
    ecs_services: Optional[list[EcsService]] = Field(default=UNSET, alias="ecsServices")
    """The target Amazon ECS services in the deployment group. This applies only to deployment groups that use the
    Amazon ECS compute platform. A target Amazon ECS service is specified as an Amazon ECS cluster and service name pair
    using the format :."""

    on_premises_tag_set: Optional[OnPremisesTagSet] = Field(default=UNSET, alias="onPremisesTagSet")
    ec2_deployment_options: Optional[Ec2DeploymentOptions] = Field(default=UNSET, alias="ec2DeploymentOptions")
    termination_hook_enabled: Optional[bool] = Field(default=UNSET, alias="terminationHookEnabled")
    """This parameter only applies if you are using CodeDeploy with Amazon EC2 Auto Scaling. For more information, see
    Integrating CodeDeploy with Amazon EC2 Auto Scaling in the CodeDeploy User Guide. Set terminationHookEnabled to true
    to have CodeDeploy install a termination hook into your Auto Scaling group when you update a deployment group. When
    this hook is installed, CodeDeploy will perform termination deployments. For information about termination
    deployments, see Enabling termination deployments during Auto Scaling scale-in events in the CodeDeploy User Guide.
    For more information about Auto"""


class UpdateDeploymentGroupInputDict(TypedDict):
    application_name: str
    current_deployment_group_name: str
    new_deployment_group_name: NotRequired[str]
    deployment_config_name: NotRequired[str]
    ec2_tag_filters: NotRequired[list[Ec2TagFilterDict]]
    on_premises_instance_tag_filters: NotRequired[list[TagFilterDict]]
    auto_scaling_groups: NotRequired[list[str]]
    service_role_arn: NotRequired[str]
    trigger_configurations: NotRequired[list[TriggerConfigDict]]
    alarm_configuration: NotRequired[AlarmConfigurationDict]
    auto_rollback_configuration: NotRequired[AutoRollbackConfigurationDict]
    outdated_instances_strategy: NotRequired[OutdatedInstancesStrategyOrStr]
    deployment_style: NotRequired[DeploymentStyleDict]
    blue_green_deployment_configuration: NotRequired[BlueGreenDeploymentConfigurationDict]
    load_balancer_info: NotRequired[LoadBalancerInfoDict]
    ec2_tag_set: NotRequired[Ec2TagSetDict]
    ecs_services: NotRequired[list[EcsServiceDict]]
    on_premises_tag_set: NotRequired[OnPremisesTagSetDict]
    ec2_deployment_options: NotRequired[Ec2DeploymentOptionsDict]
    termination_hook_enabled: NotRequired[bool]
