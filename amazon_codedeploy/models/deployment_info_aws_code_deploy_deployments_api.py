from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .alarm_configuration import AlarmConfiguration, AlarmConfigurationDict
from .auto_rollback_configuration import AutoRollbackConfiguration, AutoRollbackConfigurationDict
from .blue_green_deployment_configuration import BlueGreenDeploymentConfiguration, BlueGreenDeploymentConfigurationDict
from .deployment_overview import DeploymentOverview, DeploymentOverviewDict
from .deployment_style import DeploymentStyle, DeploymentStyleDict
from .ec2_deployment_options import Ec2DeploymentOptions, Ec2DeploymentOptionsDict
from .enums.compute_platform_create_application_input import ComputePlatformCreateApplicationInputOrStr
from .enums.creator import CreatorOrStr
from .enums.deployment_mode import DeploymentModeOrStr
from .enums.file_exists_behavior import FileExistsBehaviorOrStr
from .enums.status_deployment_info import StatusDeploymentInfoOrStr
from .error_information import ErrorInformation, ErrorInformationDict
from .load_balancer_info import LoadBalancerInfo, LoadBalancerInfoDict
from .related_deployments import RelatedDeployments, RelatedDeploymentsDict
from .revision_location import RevisionLocation, RevisionLocationDict
from .rollback_info import RollbackInfo, RollbackInfoDict
from .target_instances import TargetInstances, TargetInstancesDict


class DeploymentInfoAwsCodeDeployDeploymentsApi(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The application name."""

    deployment_group_name: Optional[str] = Field(default=UNSET, alias="deploymentGroupName")
    """The deployment group name."""

    deployment_config_name: Optional[str] = Field(default=UNSET, alias="deploymentConfigName")
    """The deployment configuration name."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a deployment."""

    previous_revision: Optional[RevisionLocation] = Field(default=UNSET, alias="previousRevision")
    revision: Optional[RevisionLocation] = UNSET
    status: Optional[StatusDeploymentInfoOrStr] = UNSET
    """The current state of the deployment as a whole."""

    error_information: Optional[ErrorInformation] = Field(default=UNSET, alias="errorInformation")
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    """A timestamp that indicates when the deployment was created."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """A timestamp that indicates when the deployment was deployed to the deployment group. In some cases, the reported
    value of the start time might be later than the complete time. This is due to differences in the clock settings of
    backend servers that participate in the deployment process."""

    complete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completeTime")
    """A timestamp that indicates when the deployment was complete."""

    deployment_overview: Optional[DeploymentOverview] = Field(default=UNSET, alias="deploymentOverview")
    description: Optional[str] = UNSET
    """A comment about the deployment."""

    creator: Optional[CreatorOrStr] = UNSET
    """The means by which the deployment was created: user: A user created the deployment. autoscaling: Amazon EC2 Auto
    Scaling created the deployment. codeDeployRollback: A rollback process created the deployment. CodeDeployAutoUpdate:
    An auto-update process created the deployment when it detected outdated Amazon EC2 instances."""

    ignore_application_stop_failures: Optional[bool] = Field(default=UNSET, alias="ignoreApplicationStopFailures")
    """If true, then if an ApplicationStop, BeforeBlockTraffic, or AfterBlockTraffic deployment lifecycle event to an
    instance fails, then the deployment continues to the next deployment lifecycle event. For example, if
    ApplicationStop fails, the deployment continues with DownloadBundle. If BeforeBlockTraffic fails, the deployment
    continues with BlockTraffic. If AfterBlockTraffic fails, the deployment continues with ApplicationStop. If false or
    not specified, then if a lifecycle event fails during a deployment to an instance, that deployment fails. If
    deployment to that instance is part of an overall"""

    auto_rollback_configuration: Optional[AutoRollbackConfiguration] = Field(
        default=UNSET, alias="autoRollbackConfiguration"
    )
    update_outdated_instances_only: Optional[bool] = Field(default=UNSET, alias="updateOutdatedInstancesOnly")
    """Indicates whether only instances that are not running the latest application revision are to be deployed to."""

    rollback_info: Optional[RollbackInfo] = Field(default=UNSET, alias="rollbackInfo")
    deployment_style: Optional[DeploymentStyle] = Field(default=UNSET, alias="deploymentStyle")
    target_instances: Optional[TargetInstances] = Field(default=UNSET, alias="targetInstances")
    instance_termination_wait_time_started: Optional[bool] = Field(
        default=UNSET, alias="instanceTerminationWaitTimeStarted"
    )
    """Indicates whether the wait period set for the termination of instances in the original environment has started.
    Status is 'false' if the KEEP_ALIVE option is specified. Otherwise, 'true' as soon as the termination wait period
    starts."""

    blue_green_deployment_configuration: Optional[BlueGreenDeploymentConfiguration] = Field(
        default=UNSET, alias="blueGreenDeploymentConfiguration"
    )
    load_balancer_info: Optional[LoadBalancerInfo] = Field(default=UNSET, alias="loadBalancerInfo")
    additional_deployment_status_info: Optional[str] = Field(default=UNSET, alias="additionalDeploymentStatusInfo")
    """Provides information about the results of a deployment, such as whether instances in the original environment in
    a blue/green deployment were not terminated."""

    file_exists_behavior: Optional[FileExistsBehaviorOrStr] = Field(default=UNSET, alias="fileExistsBehavior")
    """Information about how CodeDeploy handles files that already exist in a deployment target location but weren't
    part of the previous successful deployment. DISALLOW: The deployment fails. This is also the default behavior if no
    option is specified. OVERWRITE: The version of the file from the application revision currently being deployed
    replaces the version already on the instance. RETAIN: The version of the file already on the instance is kept and
    used as part of the new deployment."""

    deployment_mode: Optional[DeploymentModeOrStr] = Field(default=UNSET, alias="deploymentMode")
    """The deployment's type. Valid values are: STANDARD: The deployment installed the specified revision. RESTART: The
    deployment restarted the application on the target instances using the revision from the deployment group's last
    successful deployment, without downloading a new revision. This field is absent for deployments created before
    deploymentMode existed, and for STANDARD deployments. An absent value must not be interpreted as STANDARD; it simply
    means no value was recorded either way."""

    deployment_status_messages: Optional[list[str]] = Field(default=UNSET, alias="deploymentStatusMessages")
    """Messages that contain information about the status of a deployment."""

    compute_platform: Optional[ComputePlatformCreateApplicationInputOrStr] = Field(
        default=UNSET, alias="computePlatform"
    )
    """The destination platform type for the deployment (Lambda, Server, or ECS)."""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """The unique ID for an external resource (for example, a CloudFormation stack ID) that is linked to this
    deployment."""

    related_deployments: Optional[RelatedDeployments] = Field(default=UNSET, alias="relatedDeployments")
    override_alarm_configuration: Optional[AlarmConfiguration] = Field(
        default=UNSET, alias="overrideAlarmConfiguration"
    )
    ec2_deployment_options: Optional[Ec2DeploymentOptions] = Field(default=UNSET, alias="ec2DeploymentOptions")


class DeploymentInfoAwsCodeDeployDeploymentsApiDict(TypedDict):
    application_name: NotRequired[str]
    deployment_group_name: NotRequired[str]
    deployment_config_name: NotRequired[str]
    deployment_id: NotRequired[str]
    previous_revision: NotRequired[RevisionLocationDict]
    revision: NotRequired[RevisionLocationDict]
    status: NotRequired[StatusDeploymentInfoOrStr]
    error_information: NotRequired[ErrorInformationDict]
    create_time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    complete_time: NotRequired[RFC3339DateTime]
    deployment_overview: NotRequired[DeploymentOverviewDict]
    description: NotRequired[str]
    creator: NotRequired[CreatorOrStr]
    ignore_application_stop_failures: NotRequired[bool]
    auto_rollback_configuration: NotRequired[AutoRollbackConfigurationDict]
    update_outdated_instances_only: NotRequired[bool]
    rollback_info: NotRequired[RollbackInfoDict]
    deployment_style: NotRequired[DeploymentStyleDict]
    target_instances: NotRequired[TargetInstancesDict]
    instance_termination_wait_time_started: NotRequired[bool]
    blue_green_deployment_configuration: NotRequired[BlueGreenDeploymentConfigurationDict]
    load_balancer_info: NotRequired[LoadBalancerInfoDict]
    additional_deployment_status_info: NotRequired[str]
    file_exists_behavior: NotRequired[FileExistsBehaviorOrStr]
    deployment_mode: NotRequired[DeploymentModeOrStr]
    deployment_status_messages: NotRequired[list[str]]
    compute_platform: NotRequired[ComputePlatformCreateApplicationInputOrStr]
    external_id: NotRequired[str]
    related_deployments: NotRequired[RelatedDeploymentsDict]
    override_alarm_configuration: NotRequired[AlarmConfigurationDict]
    ec2_deployment_options: NotRequired[Ec2DeploymentOptionsDict]
