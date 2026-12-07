from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_configuration import AlarmConfiguration, AlarmConfigurationDict
from .auto_rollback_configuration import AutoRollbackConfiguration, AutoRollbackConfigurationDict
from .ec2_deployment_options import Ec2DeploymentOptions, Ec2DeploymentOptionsDict
from .enums.deployment_mode_create_deployment_input import DeploymentModeCreateDeploymentInputOrStr
from .enums.file_exists_behavior_create_deployment_input import FileExistsBehaviorCreateDeploymentInputOrStr
from .revision_location import RevisionLocation, RevisionLocationDict
from .target_instances import TargetInstances, TargetInstancesDict


class CreateDeploymentInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account."""

    deployment_group_name: Optional[str] = Field(default=UNSET, alias="deploymentGroupName")
    """The name of the deployment group."""

    revision: Optional[RevisionLocation] = UNSET
    deployment_config_name: Optional[str] = Field(default=UNSET, alias="deploymentConfigName")
    """The name of a deployment configuration associated with the user or Amazon Web Services account. If not specified,
    the value configured in the deployment group is used as the default. If the deployment group does not have a
    deployment configuration associated with it, CodeDeployDefault.OneAtATime is used by default."""

    description: Optional[str] = UNSET
    """A comment about the deployment."""

    ignore_application_stop_failures: Optional[bool] = Field(default=UNSET, alias="ignoreApplicationStopFailures")
    """If true, then if an ApplicationStop, BeforeBlockTraffic, or AfterBlockTraffic deployment lifecycle event to an
    instance fails, then the deployment continues to the next deployment lifecycle event. For example, if
    ApplicationStop fails, the deployment continues with DownloadBundle. If BeforeBlockTraffic fails, the deployment
    continues with BlockTraffic. If AfterBlockTraffic fails, the deployment continues with ApplicationStop. If false or
    not specified, then if a lifecycle event fails during a deployment to an instance, that deployment fails. If
    deployment to that instance is part of an overall"""

    target_instances: Optional[TargetInstances] = Field(default=UNSET, alias="targetInstances")
    auto_rollback_configuration: Optional[AutoRollbackConfiguration] = Field(
        default=UNSET, alias="autoRollbackConfiguration"
    )
    update_outdated_instances_only: Optional[bool] = Field(default=UNSET, alias="updateOutdatedInstancesOnly")
    """Indicates whether to deploy to all instances or only to instances that are not running the latest application
    revision."""

    file_exists_behavior: Optional[FileExistsBehaviorCreateDeploymentInputOrStr] = Field(
        default=UNSET, alias="fileExistsBehavior"
    )
    """Information about how CodeDeploy handles files that already exist in a deployment target location but weren't
    part of the previous successful deployment. The fileExistsBehavior parameter takes any of the following values:
    DISALLOW: The deployment fails. This is also the default behavior if no option is specified. OVERWRITE: The version
    of the file from the application revision currently being deployed replaces the version already on the instance.
    RETAIN: The version of the file already on the instance is kept and used as part of the new deployment."""

    deployment_mode: Optional[DeploymentModeCreateDeploymentInputOrStr] = Field(default=UNSET, alias="deploymentMode")
    """The type of deployment to create. Valid values are: STANDARD: Deploys the specified revision. This is the default
    behavior if deploymentMode is not specified. RESTART: Restarts the application on the target instances using the
    revision from the deployment group's last successful deployment, without downloading a new revision. RESTART is
    supported only for EC2/On-premises in-place deployments. When deploymentMode is RESTART, the following apply: The
    call is rejected for Amazon ECS and Lambda deployments. The revision parameter (including its s3Location and
    gitHubLocation) must not be specified,"""

    override_alarm_configuration: Optional[AlarmConfiguration] = Field(
        default=UNSET, alias="overrideAlarmConfiguration"
    )
    ec2_deployment_options: Optional[Ec2DeploymentOptions] = Field(default=UNSET, alias="ec2DeploymentOptions")


class CreateDeploymentInputDict(TypedDict):
    application_name: str
    deployment_group_name: NotRequired[str]
    revision: NotRequired[RevisionLocationDict]
    deployment_config_name: NotRequired[str]
    description: NotRequired[str]
    ignore_application_stop_failures: NotRequired[bool]
    target_instances: NotRequired[TargetInstancesDict]
    auto_rollback_configuration: NotRequired[AutoRollbackConfigurationDict]
    update_outdated_instances_only: NotRequired[bool]
    file_exists_behavior: NotRequired[FileExistsBehaviorCreateDeploymentInputOrStr]
    deployment_mode: NotRequired[DeploymentModeCreateDeploymentInputOrStr]
    override_alarm_configuration: NotRequired[AlarmConfigurationDict]
    ec2_deployment_options: NotRequired[Ec2DeploymentOptionsDict]
