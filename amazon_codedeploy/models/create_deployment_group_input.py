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
from .tag_model import TagModel, TagModelDict
from .trigger_config import TriggerConfig, TriggerConfigDict


class CreateDeploymentGroupInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account."""

    deployment_group_name: str = Field(alias="deploymentGroupName")
    """The name of a new deployment group for the specified application."""

    deployment_config_name: Optional[str] = Field(default=UNSET, alias="deploymentConfigName")
    """If specified, the deployment configuration name can be either one of the predefined configurations provided with
    CodeDeploy or a custom deployment configuration that you create by calling the create deployment configuration
    operation. CodeDeployDefault.OneAtATime is the default deployment configuration. It is used if a configuration isn't
    specified for the deployment or deployment group. For more information about the predefined deployment
    configurations in CodeDeploy, see Working with Deployment Configurations in CodeDeploy in the CodeDeploy User
    Guide."""

    ec2_tag_filters: Optional[list[Ec2TagFilter]] = Field(default=UNSET, alias="ec2TagFilters")
    """The Amazon EC2 tags on which to filter. The deployment group includes Amazon EC2 instances with any of the
    specified tags. Cannot be used in the same call as ec2TagSet."""

    on_premises_instance_tag_filters: Optional[list[TagFilter]] = Field(
        default=UNSET, alias="onPremisesInstanceTagFilters"
    )
    """The on-premises instance tags on which to filter. The deployment group includes on-premises instances with any of
    the specified tags. Cannot be used in the same call as OnPremisesTagSet."""

    auto_scaling_groups: Optional[list[str]] = Field(default=UNSET, alias="autoScalingGroups")
    """A list of associated Amazon EC2 Auto Scaling groups."""

    service_role_arn: str = Field(alias="serviceRoleArn")
    """A service role Amazon Resource Name (ARN) that allows CodeDeploy to act on the user's behalf when interacting
    with Amazon Web Services services."""

    trigger_configurations: Optional[list[TriggerConfig]] = Field(default=UNSET, alias="triggerConfigurations")
    """Information about triggers to create when the deployment group is created. For examples, see Create a Trigger for
    an CodeDeploy Event in the CodeDeploy User Guide."""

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
    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to CodeDeploy deployment groups to help you organize and categorize them. Each tag
    consists of a key and an optional value, both of which you define."""

    ec2_deployment_options: Optional[Ec2DeploymentOptions] = Field(default=UNSET, alias="ec2DeploymentOptions")
    termination_hook_enabled: Optional[bool] = Field(default=UNSET, alias="terminationHookEnabled")
    """This parameter only applies if you are using CodeDeploy with Amazon EC2 Auto Scaling. For more information, see
    Integrating CodeDeploy with Amazon EC2 Auto Scaling in the CodeDeploy User Guide. Set terminationHookEnabled to true
    to have CodeDeploy install a termination hook into your Auto Scaling group when you create a deployment group. When
    this hook is installed, CodeDeploy will perform termination deployments. For information about termination
    deployments, see Enabling termination deployments during Auto Scaling scale-in events in the CodeDeploy User Guide.
    For more information about Auto"""


class CreateDeploymentGroupInputDict(TypedDict):
    application_name: str
    deployment_group_name: str
    deployment_config_name: NotRequired[str]
    ec2_tag_filters: NotRequired[list[Ec2TagFilterDict]]
    on_premises_instance_tag_filters: NotRequired[list[TagFilterDict]]
    auto_scaling_groups: NotRequired[list[str]]
    service_role_arn: str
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
    tags: NotRequired[list[TagModelDict]]
    ec2_deployment_options: NotRequired[Ec2DeploymentOptionsDict]
    termination_hook_enabled: NotRequired[bool]
