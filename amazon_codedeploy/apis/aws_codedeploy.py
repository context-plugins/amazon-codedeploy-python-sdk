from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.add_tags_to_on_premises_instances_error import (
    AddTagsToOnPremisesInstancesErrorBody,
    add_tags_to_on_premises_instances_error_mapper,
)
from ..errors.batch_get_application_revisions_error import (
    BatchGetApplicationRevisionsErrorBody,
    batch_get_application_revisions_error_mapper,
)
from ..errors.batch_get_applications2_error import BatchGetApplications2ErrorBody, batch_get_applications2_error_mapper
from ..errors.batch_get_deployment_groups_error import (
    BatchGetDeploymentGroupsErrorBody,
    batch_get_deployment_groups_error_mapper,
)
from ..errors.batch_get_deployment_instances_error import (
    BatchGetDeploymentInstancesErrorBody,
    batch_get_deployment_instances_error_mapper,
)
from ..errors.batch_get_deployment_targets_error import (
    BatchGetDeploymentTargetsErrorBody,
    batch_get_deployment_targets_error_mapper,
)
from ..errors.batch_get_deployments_error import BatchGetDeploymentsErrorBody, batch_get_deployments_error_mapper
from ..errors.batch_get_on_premises_instances_error import (
    BatchGetOnPremisesInstancesErrorBody,
    batch_get_on_premises_instances_error_mapper,
)
from ..errors.continue_deployment_error import ContinueDeploymentErrorBody, continue_deployment_error_mapper
from ..errors.create_application2_error import CreateApplication2ErrorBody, create_application2_error_mapper
from ..errors.create_deployment_config_error import (
    CreateDeploymentConfigErrorBody,
    create_deployment_config_error_mapper,
)
from ..errors.create_deployment_error import CreateDeploymentErrorBody, create_deployment_error_mapper
from ..errors.create_deployment_group_error import CreateDeploymentGroupErrorBody, create_deployment_group_error_mapper
from ..errors.delete_application2_error import DeleteApplication2ErrorBody, delete_application2_error_mapper
from ..errors.delete_deployment_config_error import (
    DeleteDeploymentConfigErrorBody,
    delete_deployment_config_error_mapper,
)
from ..errors.delete_deployment_group_error import DeleteDeploymentGroupErrorBody, delete_deployment_group_error_mapper
from ..errors.delete_git_hub_account_token_error import (
    DeleteGitHubAccountTokenErrorBody,
    delete_git_hub_account_token_error_mapper,
)
from ..errors.deregister_on_premises_instance_error import (
    DeregisterOnPremisesInstanceErrorBody,
    deregister_on_premises_instance_error_mapper,
)
from ..errors.get_application2_error import GetApplication2ErrorBody, get_application2_error_mapper
from ..errors.get_application_revision_error import (
    GetApplicationRevisionErrorBody,
    get_application_revision_error_mapper,
)
from ..errors.get_deployment_config_error import GetDeploymentConfigErrorBody, get_deployment_config_error_mapper
from ..errors.get_deployment_error import GetDeploymentErrorBody, get_deployment_error_mapper
from ..errors.get_deployment_group_error import GetDeploymentGroupErrorBody, get_deployment_group_error_mapper
from ..errors.get_deployment_instance_error import GetDeploymentInstanceErrorBody, get_deployment_instance_error_mapper
from ..errors.get_deployment_target_error import GetDeploymentTargetErrorBody, get_deployment_target_error_mapper
from ..errors.get_on_premises_instance_error import (
    GetOnPremisesInstanceErrorBody,
    get_on_premises_instance_error_mapper,
)
from ..errors.list_application_revisions_error import (
    ListApplicationRevisionsErrorBody,
    list_application_revisions_error_mapper,
)
from ..errors.list_applications2_error import ListApplications2ErrorBody, list_applications2_error_mapper
from ..errors.list_deployment_configs_error import ListDeploymentConfigsErrorBody, list_deployment_configs_error_mapper
from ..errors.list_deployment_groups_error import ListDeploymentGroupsErrorBody, list_deployment_groups_error_mapper
from ..errors.list_deployment_instances_error import (
    ListDeploymentInstancesErrorBody,
    list_deployment_instances_error_mapper,
)
from ..errors.list_deployment_targets_error import ListDeploymentTargetsErrorBody, list_deployment_targets_error_mapper
from ..errors.list_deployments_error import ListDeploymentsErrorBody, list_deployments_error_mapper
from ..errors.list_git_hub_account_token_names_error import (
    ListGitHubAccountTokenNamesErrorBody,
    list_git_hub_account_token_names_error_mapper,
)
from ..errors.list_on_premises_instances_error import (
    ListOnPremisesInstancesErrorBody,
    list_on_premises_instances_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.put_lifecycle_event_hook_execution_status_error import (
    PutLifecycleEventHookExecutionStatusErrorBody,
    put_lifecycle_event_hook_execution_status_error_mapper,
)
from ..errors.register_application_revision_error import (
    RegisterApplicationRevisionErrorBody,
    register_application_revision_error_mapper,
)
from ..errors.register_on_premises_instance_error import (
    RegisterOnPremisesInstanceErrorBody,
    register_on_premises_instance_error_mapper,
)
from ..errors.remove_tags_from_on_premises_instances_error import (
    RemoveTagsFromOnPremisesInstancesErrorBody,
    remove_tags_from_on_premises_instances_error_mapper,
)
from ..errors.skip_wait_time_for_instance_termination_error import (
    SkipWaitTimeForInstanceTerminationErrorBody,
    skip_wait_time_for_instance_termination_error_mapper,
)
from ..errors.stop_deployment_error import StopDeploymentErrorBody, stop_deployment_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_application2_error import UpdateApplication2ErrorBody, update_application2_error_mapper
from ..errors.update_deployment_group_error import UpdateDeploymentGroupErrorBody, update_deployment_group_error_mapper
from ..models.enums.x_amz_target_aws_code_deploy_aws_codedeploy_api import XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr
from ..models.enums.x_amz_target_batch_get_application_revisions import XAmzTargetBatchGetApplicationRevisionsOrStr
from ..models.enums.x_amz_target_batch_get_applications import XAmzTargetBatchGetApplicationsOrStr
from ..models.enums.x_amz_target_batch_get_deployment_groups import XAmzTargetBatchGetDeploymentGroupsOrStr
from ..models.enums.x_amz_target_batch_get_deployment_instances import XAmzTargetBatchGetDeploymentInstancesOrStr
from ..models.enums.x_amz_target_batch_get_deployment_targets import XAmzTargetBatchGetDeploymentTargetsOrStr
from ..models.enums.x_amz_target_batch_get_deployments import XAmzTargetBatchGetDeploymentsOrStr
from ..models.enums.x_amz_target_batch_get_on_premises_instances import XAmzTargetBatchGetOnPremisesInstancesOrStr
from ..models.enums.x_amz_target_continue_deployment import XAmzTargetContinueDeploymentOrStr
from ..models.enums.x_amz_target_create_application import XAmzTargetCreateApplicationOrStr
from ..models.enums.x_amz_target_create_deployment import XAmzTargetCreateDeploymentOrStr
from ..models.enums.x_amz_target_create_deployment_config import XAmzTargetCreateDeploymentConfigOrStr
from ..models.enums.x_amz_target_create_deployment_group import XAmzTargetCreateDeploymentGroupOrStr
from ..models.enums.x_amz_target_delete_application import XAmzTargetDeleteApplicationOrStr
from ..models.enums.x_amz_target_delete_deployment_config import XAmzTargetDeleteDeploymentConfigOrStr
from ..models.enums.x_amz_target_delete_deployment_group import XAmzTargetDeleteDeploymentGroupOrStr
from ..models.enums.x_amz_target_delete_git_hub_account_token import XAmzTargetDeleteGitHubAccountTokenOrStr
from ..models.enums.x_amz_target_delete_resources_by_external_id import XAmzTargetDeleteResourcesByExternalIdOrStr
from ..models.enums.x_amz_target_deregister_on_premises_instance import XAmzTargetDeregisterOnPremisesInstanceOrStr
from ..models.enums.x_amz_target_get_application import XAmzTargetGetApplicationOrStr
from ..models.enums.x_amz_target_get_application_revision import XAmzTargetGetApplicationRevisionOrStr
from ..models.enums.x_amz_target_get_deployment import XAmzTargetGetDeploymentOrStr
from ..models.enums.x_amz_target_get_deployment_config import XAmzTargetGetDeploymentConfigOrStr
from ..models.enums.x_amz_target_get_deployment_group import XAmzTargetGetDeploymentGroupOrStr
from ..models.enums.x_amz_target_get_deployment_instance import XAmzTargetGetDeploymentInstanceOrStr
from ..models.enums.x_amz_target_get_deployment_target import XAmzTargetGetDeploymentTargetOrStr
from ..models.enums.x_amz_target_get_on_premises_instance import XAmzTargetGetOnPremisesInstanceOrStr
from ..models.enums.x_amz_target_list_application_revisions import XAmzTargetListApplicationRevisionsOrStr
from ..models.enums.x_amz_target_list_applications import XAmzTargetListApplicationsOrStr
from ..models.enums.x_amz_target_list_deployment_configs import XAmzTargetListDeploymentConfigsOrStr
from ..models.enums.x_amz_target_list_deployment_groups import XAmzTargetListDeploymentGroupsOrStr
from ..models.enums.x_amz_target_list_deployment_instances import XAmzTargetListDeploymentInstancesOrStr
from ..models.enums.x_amz_target_list_deployment_targets import XAmzTargetListDeploymentTargetsOrStr
from ..models.enums.x_amz_target_list_deployments import XAmzTargetListDeploymentsOrStr
from ..models.enums.x_amz_target_list_git_hub_account_token_names import XAmzTargetListGitHubAccountTokenNamesOrStr
from ..models.enums.x_amz_target_list_on_premises_instances import XAmzTargetListOnPremisesInstancesOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_put_lifecycle_event_hook_execution_status import (
    XAmzTargetPutLifecycleEventHookExecutionStatusOrStr,
)
from ..models.enums.x_amz_target_register_application_revision import XAmzTargetRegisterApplicationRevisionOrStr
from ..models.enums.x_amz_target_register_on_premises_instance import XAmzTargetRegisterOnPremisesInstanceOrStr
from ..models.enums.x_amz_target_remove_tags_from_on_premises_instances import (
    XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr,
)
from ..models.enums.x_amz_target_skip_wait_time_for_instance_termination import (
    XAmzTargetSkipWaitTimeForInstanceTerminationOrStr,
)
from ..models.enums.x_amz_target_stop_deployment import XAmzTargetStopDeploymentOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_application import XAmzTargetUpdateApplicationOrStr
from ..models.enums.x_amz_target_update_deployment_group import XAmzTargetUpdateDeploymentGroupOrStr
from ..server.server import Server


class AwsCodedeploy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsCodedeployWithRawResponse(client, server, auth)

    def add_tags_to_on_premises_instances(
        self,
        x_amz_target: XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds tags to on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceLimitExceededException; InstanceNameRequiredException; InstanceNotRegisteredException;
                InvalidInstanceNameException; InvalidTagException; TagLimitExceededException; TagRequiredException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.add_tags_to_on_premises_instances(x_amz_target, request_options=request_options)
        )

    def batch_get_application_revisions(
        self,
        x_amz_target: XAmzTargetBatchGetApplicationRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more application revisions. The maximum number of application revisions that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; BatchLimitExceededException;
                InvalidApplicationNameException; InvalidRevisionException; RevisionRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_application_revisions(x_amz_target, request_options=request_options)
        )

    def batch_get_applications2(
        self, x_amz_target: XAmzTargetBatchGetApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about one or more applications. The maximum number of applications that can be returned is
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; BatchLimitExceededException;
                InvalidApplicationNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_applications2(x_amz_target, request_options=request_options))

    def batch_get_deployment_groups(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more deployment groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; BatchLimitExceededException;
                DeploymentConfigDoesNotExistException; DeploymentGroupNameRequiredException;
                InvalidApplicationNameException; InvalidDeploymentGroupNameException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_deployment_groups(x_amz_target, request_options=request_options)
        )

    def batch_get_deployment_instances(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This method works, but is deprecated. Use BatchGetDeploymentTargets instead. Returns an array of one or more
        instances associated with a deployment. This method works with EC2/On-premises and Lambda compute platforms. The
        newer BatchGetDeploymentTargets works with all compute platforms. The maximum number of instances that can be
        returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BatchLimitExceededException; DeploymentDoesNotExistException; DeploymentIdRequiredException;
                InstanceIdRequiredException; InvalidComputePlatformException; InvalidDeploymentIdException;
                InvalidInstanceNameException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_deployment_instances(x_amz_target, request_options=request_options)
        )

    def batch_get_deployment_targets(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentTargetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of one or more targets associated with a deployment. This method works with all compute
        types and should be used instead of the deprecated BatchGetDeploymentInstances. The maximum number of targets
        that can be returned is 25. The type of targets returned depends on the deployment's compute platform or
        deployment method: EC2/On-premises: Information about Amazon EC2 instance targets. Lambda: Information about
        Lambda functions targets. Amazon ECS: Information about Amazon ECS service targets. CloudFormation: Information
        about targets of blue/green deployments initiated by a CloudFormation stack update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                DeploymentTargetDoesNotExistException; DeploymentTargetIdRequiredException;
                DeploymentTargetListSizeExceededException; InstanceDoesNotExistException; InvalidDeploymentIdException;
                InvalidDeploymentTargetIdException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_deployment_targets(x_amz_target, request_options=request_options)
        )

    def batch_get_deployments(
        self, x_amz_target: XAmzTargetBatchGetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about one or more deployments. The maximum number of deployments that can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BatchLimitExceededException; DeploymentIdRequiredException; InvalidDeploymentIdException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_deployments(x_amz_target, request_options=request_options))

    def batch_get_on_premises_instances(
        self,
        x_amz_target: XAmzTargetBatchGetOnPremisesInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more on-premises instances. The maximum number of on-premises instances that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BatchLimitExceededException; InstanceNameRequiredException; InvalidInstanceNameException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_on_premises_instances(x_amz_target, request_options=request_options)
        )

    def continue_deployment(
        self, x_amz_target: XAmzTargetContinueDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """For a blue/green deployment, starts the process of rerouting traffic from instances in the original
        environment to instances in the replacement environment without waiting for a specified wait time to elapse.
        (Traffic rerouting, which is achieved by registering instances in the replacement environment with the load
        balancer, can start as soon as all instances have a status of Ready.)

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentAlreadyCompletedException; DeploymentDoesNotExistException;
                DeploymentIdRequiredException; DeploymentIsNotInReadyStateException; InvalidDeploymentIdException;
                InvalidDeploymentStatusException; InvalidDeploymentWaitTypeException;
                UnsupportedActionForDeploymentTypeException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.continue_deployment(x_amz_target, request_options=request_options))

    def create_application2(
        self, x_amz_target: XAmzTargetCreateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationAlreadyExistsException; ApplicationLimitExceededException;
                ApplicationNameRequiredException; InvalidApplicationNameException; InvalidComputePlatformException;
                InvalidTagsToAddException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_application2(x_amz_target, request_options=request_options))

    def create_deployment(
        self, x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deploys an application revision through the specified deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlarmsLimitExceededException; ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupDoesNotExistException;
                DeploymentGroupNameRequiredException; DeploymentLimitExceededException; DescriptionTooLongException;
                InvalidAlarmConfigException; InvalidApplicationNameException; InvalidAutoRollbackConfigException;
                InvalidAutoScalingGroupException; InvalidAutoScalingGroupProcessToSuspendException;
                InvalidComputePlatformException; InvalidDeploymentConfigNameException;
                InvalidDeploymentGroupNameException; InvalidECSServiceException; InvalidFileExistsBehaviorException;
                InvalidGitHubAccountTokenException; InvalidIgnoreApplicationStopFailuresValueException;
                InvalidInputException; InvalidLoadBalancerInfoException; InvalidRevisionException; InvalidRoleException;
                InvalidTargetInstancesException; InvalidTrafficRoutingConfigurationException;
                InvalidUpdateOutdatedInstancesOnlyValueException; RevisionDoesNotExistException;
                RevisionRequiredException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_deployment(x_amz_target, request_options=request_options))

    def create_deployment_config(
        self,
        x_amz_target: XAmzTargetCreateDeploymentConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentConfigAlreadyExistsException; DeploymentConfigLimitExceededException;
                DeploymentConfigNameRequiredException; InvalidComputePlatformException;
                InvalidDeploymentConfigNameException; InvalidMinimumHealthyHostValueException;
                InvalidTrafficRoutingConfigurationException; InvalidZonalDeploymentConfigurationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_deployment_config(x_amz_target, request_options=request_options))

    def create_deployment_group(
        self, x_amz_target: XAmzTargetCreateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a deployment group to which application revisions are deployed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlarmsLimitExceededException; ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupAlreadyExistsException;
                DeploymentGroupLimitExceededException; DeploymentGroupNameRequiredException;
                ECSServiceMappingLimitExceededException; InvalidAlarmConfigException; InvalidApplicationNameException;
                InvalidAutoRollbackConfigException; InvalidAutoScalingGroupException;
                InvalidAutoScalingGroupProcessToSuspendException; InvalidBlueGreenDeploymentConfigurationException;
                InvalidDeploymentConfigNameException; InvalidDeploymentGroupNameException;
                InvalidDeploymentStyleException; InvalidEC2TagCombinationException; InvalidEC2TagException;
                InvalidECSServiceException; InvalidInputException; InvalidLoadBalancerInfoException;
                InvalidOnPremisesTagCombinationException; InvalidRoleException; InvalidTagException;
                InvalidTagsToAddException; InvalidTargetGroupPairException; InvalidTrafficRoutingConfigurationException;
                InvalidTriggerConfigException; LifecycleHookLimitExceededException; RoleRequiredException;
                TagSetListLimitExceededException; ThrottlingException; TriggerTargetsLimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_deployment_group(x_amz_target, request_options=request_options))

    def delete_application2(
        self, x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationNameRequiredException; InvalidApplicationNameException; InvalidRoleException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_application2(x_amz_target, request_options=request_options))

    def delete_deployment_config(
        self,
        x_amz_target: XAmzTargetDeleteDeploymentConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a deployment configuration. A deployment configuration cannot be deleted if it is currently in use.
        Predefined configurations cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentConfigInUseException; DeploymentConfigNameRequiredException;
                InvalidDeploymentConfigNameException; InvalidOperationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_deployment_config(x_amz_target, request_options=request_options))

    def delete_deployment_group(
        self, x_amz_target: XAmzTargetDeleteDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationNameRequiredException; DeploymentGroupNameRequiredException;
                InvalidApplicationNameException; InvalidDeploymentGroupNameException; InvalidRoleException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_deployment_group(x_amz_target, request_options=request_options))

    def delete_git_hub_account_token(
        self,
        x_amz_target: XAmzTargetDeleteGitHubAccountTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a GitHub account connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GitHubAccountTokenDoesNotExistException; GitHubAccountTokenNameRequiredException;
                InvalidGitHubAccountTokenNameException; OperationNotSupportedException; ResourceValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_git_hub_account_token(x_amz_target, request_options=request_options)
        )

    def delete_resources_by_external_id(
        self,
        x_amz_target: XAmzTargetDeleteResourcesByExternalIdOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes resources linked to an external ID. This action only applies if you have configured blue/green
        deployments through CloudFormation. It is not necessary to call this action directly. CloudFormation calls it on
        your behalf when it needs to delete stack resources. This action is offered publicly in case you need to delete
        resources to comply with General Data Protection Regulation (GDPR) requirements.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_resources_by_external_id(x_amz_target, request_options=request_options)
        )

    def deregister_on_premises_instance(
        self,
        x_amz_target: XAmzTargetDeregisterOnPremisesInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNameRequiredException; InvalidInstanceNameException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.deregister_on_premises_instance(x_amz_target, request_options=request_options)
        )

    def get_application2(
        self, x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                InvalidApplicationNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_application2(x_amz_target, request_options=request_options))

    def get_application_revision(
        self,
        x_amz_target: XAmzTargetGetApplicationRevisionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an application revision.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                InvalidApplicationNameException; InvalidRevisionException; RevisionDoesNotExistException;
                RevisionRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_application_revision(x_amz_target, request_options=request_options))

    def get_deployment(
        self, x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a deployment. The content property of the appSpecContent object in the returned
        revision is always null. Use GetApplicationRevision and the sha256 property of the returned appSpecContent
        object to get the content of the deployment’s AppSpec file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; InvalidDeploymentIdException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_deployment(x_amz_target, request_options=request_options))

    def get_deployment_config(
        self, x_amz_target: XAmzTargetGetDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentConfigDoesNotExistException; DeploymentConfigNameRequiredException;
                InvalidComputePlatformException; InvalidDeploymentConfigNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_deployment_config(x_amz_target, request_options=request_options))

    def get_deployment_group(
        self, x_amz_target: XAmzTargetGetDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupDoesNotExistException;
                DeploymentGroupNameRequiredException; InvalidApplicationNameException;
                InvalidDeploymentGroupNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_deployment_group(x_amz_target, request_options=request_options))

    def get_deployment_instance(
        self, x_amz_target: XAmzTargetGetDeploymentInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an instance as part of a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; InstanceDoesNotExistException;
                InstanceIdRequiredException; InvalidComputePlatformException; InvalidDeploymentIdException;
                InvalidInstanceNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_deployment_instance(x_amz_target, request_options=request_options))

    def get_deployment_target(
        self, x_amz_target: XAmzTargetGetDeploymentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a deployment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                DeploymentTargetDoesNotExistException; DeploymentTargetIdRequiredException;
                InvalidDeploymentIdException; InvalidDeploymentTargetIdException; InvalidInstanceNameException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.get_deployment_target(x_amz_target, request_options=request_options))

    def get_on_premises_instance(
        self, x_amz_target: XAmzTargetGetOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNameRequiredException; InstanceNotRegisteredException; InvalidInstanceNameException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_on_premises_instance(x_amz_target, request_options=request_options))

    def list_application_revisions(
        self,
        x_amz_target: XAmzTargetListApplicationRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about revisions for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                BucketNameFilterRequiredException; InvalidApplicationNameException; InvalidBucketNameFilterException;
                InvalidDeployedStateFilterException; InvalidKeyPrefixFilterException; InvalidNextTokenException;
                InvalidSortByException; InvalidSortOrderException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_application_revisions(x_amz_target, request_options=request_options))

    def list_applications2(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the applications registered with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_applications2(x_amz_target, request_options=request_options))

    def list_deployment_configs(
        self, x_amz_target: XAmzTargetListDeploymentConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the deployment configurations with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_deployment_configs(x_amz_target, request_options=request_options))

    def list_deployment_groups(
        self, x_amz_target: XAmzTargetListDeploymentGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the deployment groups for an application registered with the Amazon Web Services user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                InvalidApplicationNameException; InvalidNextTokenException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_deployment_groups(x_amz_target, request_options=request_options))

    def list_deployment_instances(
        self,
        x_amz_target: XAmzTargetListDeploymentInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The newer BatchGetDeploymentTargets should be used instead because it works with all compute types.
        ListDeploymentInstances throws an exception if it is used with a compute platform other than EC2/On-premises or
        Lambda. Lists the instance for a deployment associated with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; DeploymentDoesNotExistException;
                DeploymentGroupDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                InvalidComputePlatformException; InvalidDeploymentIdException; InvalidDeploymentInstanceTypeException;
                InvalidInstanceStatusException; InvalidInstanceTypeException; InvalidNextTokenException;
                InvalidTargetFilterNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_deployment_instances(x_amz_target, request_options=request_options))

    def list_deployment_targets(
        self, x_amz_target: XAmzTargetListDeploymentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns an array of target IDs that are associated a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; DeploymentDoesNotExistException;
                DeploymentGroupDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                InvalidDeploymentIdException; InvalidDeploymentInstanceTypeException; InvalidInstanceStatusException;
                InvalidInstanceTypeException; InvalidNextTokenException; InvalidTargetFilterNameException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_deployment_targets(x_amz_target, request_options=request_options))

    def list_deployments(
        self, x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the deployments in a deployment group for an application registered with the user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentGroupDoesNotExistException; DeploymentGroupNameRequiredException;
                InvalidApplicationNameException; InvalidDeploymentGroupNameException; InvalidDeploymentStatusException;
                InvalidExternalIdException; InvalidInputException; InvalidNextTokenException; InvalidTimeRangeException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_deployments(x_amz_target, request_options=request_options))

    def list_git_hub_account_token_names(
        self,
        x_amz_target: XAmzTargetListGitHubAccountTokenNamesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of stored connections to GitHub accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; OperationNotSupportedException; ResourceValidationException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_git_hub_account_token_names(x_amz_target, request_options=request_options)
        )

    def list_on_premises_instances(
        self,
        x_amz_target: XAmzTargetListOnPremisesInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of names for one or more on-premises instances. Unless otherwise specified, both registered and
        deregistered on-premises instance names are listed. To list only registered or deregistered on-premises instance
        names, use the registration status parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidRegistrationStatusException; InvalidTagFilterException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.list_on_premises_instances(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of tags for the resource identified by a specified Amazon Resource Name (ARN). Tags are used
        to organize and categorize your CodeDeploy resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArnNotSupportedException; InvalidArnException; ResourceArnRequiredException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def put_lifecycle_event_hook_execution_status(
        self,
        x_amz_target: XAmzTargetPutLifecycleEventHookExecutionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the result of a Lambda validation function. The function validates lifecycle hooks during a deployment
        that uses the Lambda or Amazon ECS compute platform. For Lambda deployments, the available lifecycle hooks are
        BeforeAllowTraffic and AfterAllowTraffic. For Amazon ECS deployments, the available lifecycle hooks are
        BeforeInstall, AfterInstall, AfterAllowTestTraffic, BeforeAllowTraffic, and AfterAllowTraffic. Lambda validation
        functions return Succeeded or Failed. For more information, see AppSpec 'hooks' Section for an Lambda Deployment
        and AppSpec 'hooks' Section for an Amazon ECS Deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; InvalidDeploymentIdException;
                InvalidLifecycleEventHookExecutionIdException; InvalidLifecycleEventHookExecutionStatusException;
                LifecycleEventAlreadyCompletedException; UnsupportedActionForDeploymentTypeException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.put_lifecycle_event_hook_execution_status(
                x_amz_target, request_options=request_options
            ),
        )

    def register_application_revision(
        self,
        x_amz_target: XAmzTargetRegisterApplicationRevisionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers with CodeDeploy a revision for the specified application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; DescriptionTooLongException;
                InvalidApplicationNameException; InvalidRevisionException; RevisionRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.register_application_revision(x_amz_target, request_options=request_options)
        )

    def register_on_premises_instance(
        self,
        x_amz_target: XAmzTargetRegisterOnPremisesInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an on-premises instance. Only one IAM ARN (an IAM session ARN or IAM user ARN) is supported in the
        request. You cannot use both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IamArnRequiredException; IamSessionArnAlreadyRegisteredException;
                IamUserArnAlreadyRegisteredException; IamUserArnRequiredException;
                InstanceNameAlreadyRegisteredException; InstanceNameRequiredException; InvalidIamSessionArnException;
                InvalidIamUserArnException; InvalidInstanceNameException; MultipleIamArnsProvidedException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.register_on_premises_instance(x_amz_target, request_options=request_options)
        )

    def remove_tags_from_on_premises_instances(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more tags from one or more on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceLimitExceededException; InstanceNameRequiredException; InstanceNotRegisteredException;
                InvalidInstanceNameException; InvalidTagException; TagLimitExceededException; TagRequiredException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_tags_from_on_premises_instances(
                x_amz_target, request_options=request_options
            ),
        )

    def skip_wait_time_for_instance_termination(
        self,
        x_amz_target: XAmzTargetSkipWaitTimeForInstanceTerminationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """In a blue/green deployment, overrides any specified wait time and starts terminating instances immediately
        after the traffic routing is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentAlreadyCompletedException; DeploymentDoesNotExistException;
                DeploymentIdRequiredException; DeploymentNotStartedException; InvalidDeploymentIdException;
                UnsupportedActionForDeploymentTypeException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.skip_wait_time_for_instance_termination(
                x_amz_target, request_options=request_options
            ),
        )

    def stop_deployment(
        self, x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Attempts to stop an ongoing deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentAlreadyCompletedException; DeploymentDoesNotExistException;
                DeploymentGroupDoesNotExistException; DeploymentIdRequiredException; InvalidDeploymentIdException;
                UnsupportedActionForDeploymentTypeException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_deployment(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates the list of tags in the input Tags parameter with the resource identified by the ResourceArn input
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ArnNotSupportedException; DeploymentConfigDoesNotExistException;
                DeploymentGroupDoesNotExistException; InvalidArnException; InvalidTagsToAddException;
                ResourceArnRequiredException; TagRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disassociates a resource from a list of tags. The resource is identified by the ResourceArn input parameter.
        The tags are identified by the list of keys in the TagKeys input parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ArnNotSupportedException; DeploymentConfigDoesNotExistException;
                DeploymentGroupDoesNotExistException; InvalidArnException; InvalidTagsToAddException;
                ResourceArnRequiredException; TagRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_application2(
        self, x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Changes the name of an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationAlreadyExistsException; ApplicationDoesNotExistException;
                ApplicationNameRequiredException; InvalidApplicationNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_application2(x_amz_target, request_options=request_options))

    def update_deployment_group(
        self, x_amz_target: XAmzTargetUpdateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Changes information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlarmsLimitExceededException; ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupAlreadyExistsException;
                DeploymentGroupDoesNotExistException; DeploymentGroupNameRequiredException;
                ECSServiceMappingLimitExceededException; InvalidAlarmConfigException; InvalidApplicationNameException;
                InvalidAutoRollbackConfigException; InvalidAutoScalingGroupException;
                InvalidAutoScalingGroupProcessToSuspendException; InvalidBlueGreenDeploymentConfigurationException;
                InvalidDeploymentConfigNameException; InvalidDeploymentGroupNameException;
                InvalidDeploymentStyleException; InvalidEC2TagCombinationException; InvalidEC2TagException;
                InvalidECSServiceException; InvalidInputException; InvalidLoadBalancerInfoException;
                InvalidOnPremisesTagCombinationException; InvalidRoleException; InvalidTagException;
                InvalidTargetGroupPairException; InvalidTrafficRoutingConfigurationException;
                InvalidTriggerConfigException; LifecycleHookLimitExceededException; TagSetListLimitExceededException;
                ThrottlingException; TriggerTargetsLimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_deployment_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsCodedeployWithRawResponse:
        return self._with_raw_response


class AsyncAwsCodedeploy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsCodedeployWithRawResponse(client, server, auth)

    async def add_tags_to_on_premises_instances(
        self,
        x_amz_target: XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds tags to on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceLimitExceededException; InstanceNameRequiredException; InstanceNotRegisteredException;
                InvalidInstanceNameException; InvalidTagException; TagLimitExceededException; TagRequiredException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_tags_to_on_premises_instances(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_get_application_revisions(
        self,
        x_amz_target: XAmzTargetBatchGetApplicationRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more application revisions. The maximum number of application revisions that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; BatchLimitExceededException;
                InvalidApplicationNameException; InvalidRevisionException; RevisionRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_application_revisions(x_amz_target, request_options=request_options)
        )

    async def batch_get_applications2(
        self,
        x_amz_target: XAmzTargetBatchGetApplicationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more applications. The maximum number of applications that can be returned is
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; BatchLimitExceededException;
                InvalidApplicationNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_applications2(x_amz_target, request_options=request_options)
        )

    async def batch_get_deployment_groups(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more deployment groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; BatchLimitExceededException;
                DeploymentConfigDoesNotExistException; DeploymentGroupNameRequiredException;
                InvalidApplicationNameException; InvalidDeploymentGroupNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_deployment_groups(x_amz_target, request_options=request_options)
        )

    async def batch_get_deployment_instances(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This method works, but is deprecated. Use BatchGetDeploymentTargets instead. Returns an array of one or more
        instances associated with a deployment. This method works with EC2/On-premises and Lambda compute platforms. The
        newer BatchGetDeploymentTargets works with all compute platforms. The maximum number of instances that can be
        returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BatchLimitExceededException; DeploymentDoesNotExistException; DeploymentIdRequiredException;
                InstanceIdRequiredException; InvalidComputePlatformException; InvalidDeploymentIdException;
                InvalidInstanceNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_deployment_instances(x_amz_target, request_options=request_options)
        )

    async def batch_get_deployment_targets(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentTargetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of one or more targets associated with a deployment. This method works with all compute
        types and should be used instead of the deprecated BatchGetDeploymentInstances. The maximum number of targets
        that can be returned is 25. The type of targets returned depends on the deployment's compute platform or
        deployment method: EC2/On-premises: Information about Amazon EC2 instance targets. Lambda: Information about
        Lambda functions targets. Amazon ECS: Information about Amazon ECS service targets. CloudFormation: Information
        about targets of blue/green deployments initiated by a CloudFormation stack update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                DeploymentTargetDoesNotExistException; DeploymentTargetIdRequiredException;
                DeploymentTargetListSizeExceededException; InstanceDoesNotExistException; InvalidDeploymentIdException;
                InvalidDeploymentTargetIdException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_deployment_targets(x_amz_target, request_options=request_options)
        )

    async def batch_get_deployments(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more deployments. The maximum number of deployments that can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BatchLimitExceededException; DeploymentIdRequiredException; InvalidDeploymentIdException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_deployments(x_amz_target, request_options=request_options)
        )

    async def batch_get_on_premises_instances(
        self,
        x_amz_target: XAmzTargetBatchGetOnPremisesInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about one or more on-premises instances. The maximum number of on-premises instances that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BatchLimitExceededException; InstanceNameRequiredException; InvalidInstanceNameException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_on_premises_instances(x_amz_target, request_options=request_options)
        )

    async def continue_deployment(
        self,
        x_amz_target: XAmzTargetContinueDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For a blue/green deployment, starts the process of rerouting traffic from instances in the original
        environment to instances in the replacement environment without waiting for a specified wait time to elapse.
        (Traffic rerouting, which is achieved by registering instances in the replacement environment with the load
        balancer, can start as soon as all instances have a status of Ready.)

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentAlreadyCompletedException; DeploymentDoesNotExistException;
                DeploymentIdRequiredException; DeploymentIsNotInReadyStateException; InvalidDeploymentIdException;
                InvalidDeploymentStatusException; InvalidDeploymentWaitTypeException;
                UnsupportedActionForDeploymentTypeException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.continue_deployment(x_amz_target, request_options=request_options))

    async def create_application2(
        self,
        x_amz_target: XAmzTargetCreateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationAlreadyExistsException; ApplicationLimitExceededException;
                ApplicationNameRequiredException; InvalidApplicationNameException; InvalidComputePlatformException;
                InvalidTagsToAddException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_application2(x_amz_target, request_options=request_options))

    async def create_deployment(
        self, x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deploys an application revision through the specified deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlarmsLimitExceededException; ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupDoesNotExistException;
                DeploymentGroupNameRequiredException; DeploymentLimitExceededException; DescriptionTooLongException;
                InvalidAlarmConfigException; InvalidApplicationNameException; InvalidAutoRollbackConfigException;
                InvalidAutoScalingGroupException; InvalidAutoScalingGroupProcessToSuspendException;
                InvalidComputePlatformException; InvalidDeploymentConfigNameException;
                InvalidDeploymentGroupNameException; InvalidECSServiceException; InvalidFileExistsBehaviorException;
                InvalidGitHubAccountTokenException; InvalidIgnoreApplicationStopFailuresValueException;
                InvalidInputException; InvalidLoadBalancerInfoException; InvalidRevisionException; InvalidRoleException;
                InvalidTargetInstancesException; InvalidTrafficRoutingConfigurationException;
                InvalidUpdateOutdatedInstancesOnlyValueException; RevisionDoesNotExistException;
                RevisionRequiredException; ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_deployment(x_amz_target, request_options=request_options))

    async def create_deployment_config(
        self,
        x_amz_target: XAmzTargetCreateDeploymentConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentConfigAlreadyExistsException; DeploymentConfigLimitExceededException;
                DeploymentConfigNameRequiredException; InvalidComputePlatformException;
                InvalidDeploymentConfigNameException; InvalidMinimumHealthyHostValueException;
                InvalidTrafficRoutingConfigurationException; InvalidZonalDeploymentConfigurationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_deployment_config(x_amz_target, request_options=request_options)
        )

    async def create_deployment_group(
        self,
        x_amz_target: XAmzTargetCreateDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a deployment group to which application revisions are deployed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlarmsLimitExceededException; ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupAlreadyExistsException;
                DeploymentGroupLimitExceededException; DeploymentGroupNameRequiredException;
                ECSServiceMappingLimitExceededException; InvalidAlarmConfigException; InvalidApplicationNameException;
                InvalidAutoRollbackConfigException; InvalidAutoScalingGroupException;
                InvalidAutoScalingGroupProcessToSuspendException; InvalidBlueGreenDeploymentConfigurationException;
                InvalidDeploymentConfigNameException; InvalidDeploymentGroupNameException;
                InvalidDeploymentStyleException; InvalidEC2TagCombinationException; InvalidEC2TagException;
                InvalidECSServiceException; InvalidInputException; InvalidLoadBalancerInfoException;
                InvalidOnPremisesTagCombinationException; InvalidRoleException; InvalidTagException;
                InvalidTagsToAddException; InvalidTargetGroupPairException; InvalidTrafficRoutingConfigurationException;
                InvalidTriggerConfigException; LifecycleHookLimitExceededException; RoleRequiredException;
                TagSetListLimitExceededException; ThrottlingException; TriggerTargetsLimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_deployment_group(x_amz_target, request_options=request_options)
        )

    async def delete_application2(
        self,
        x_amz_target: XAmzTargetDeleteApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationNameRequiredException; InvalidApplicationNameException; InvalidRoleException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_application2(x_amz_target, request_options=request_options))

    async def delete_deployment_config(
        self,
        x_amz_target: XAmzTargetDeleteDeploymentConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a deployment configuration. A deployment configuration cannot be deleted if it is currently in use.
        Predefined configurations cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentConfigInUseException; DeploymentConfigNameRequiredException;
                InvalidDeploymentConfigNameException; InvalidOperationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_deployment_config(x_amz_target, request_options=request_options)
        )

    async def delete_deployment_group(
        self,
        x_amz_target: XAmzTargetDeleteDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationNameRequiredException; DeploymentGroupNameRequiredException;
                InvalidApplicationNameException; InvalidDeploymentGroupNameException; InvalidRoleException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_deployment_group(x_amz_target, request_options=request_options)
        )

    async def delete_git_hub_account_token(
        self,
        x_amz_target: XAmzTargetDeleteGitHubAccountTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a GitHub account connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: GitHubAccountTokenDoesNotExistException; GitHubAccountTokenNameRequiredException;
                InvalidGitHubAccountTokenNameException; OperationNotSupportedException; ResourceValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_git_hub_account_token(x_amz_target, request_options=request_options)
        )

    async def delete_resources_by_external_id(
        self,
        x_amz_target: XAmzTargetDeleteResourcesByExternalIdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes resources linked to an external ID. This action only applies if you have configured blue/green
        deployments through CloudFormation. It is not necessary to call this action directly. CloudFormation calls it on
        your behalf when it needs to delete stack resources. This action is offered publicly in case you need to delete
        resources to comply with General Data Protection Regulation (GDPR) requirements.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resources_by_external_id(x_amz_target, request_options=request_options)
        )

    async def deregister_on_premises_instance(
        self,
        x_amz_target: XAmzTargetDeregisterOnPremisesInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNameRequiredException; InvalidInstanceNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_on_premises_instance(x_amz_target, request_options=request_options)
        )

    async def get_application2(
        self, x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                InvalidApplicationNameException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_application2(x_amz_target, request_options=request_options))

    async def get_application_revision(
        self,
        x_amz_target: XAmzTargetGetApplicationRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an application revision.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                InvalidApplicationNameException; InvalidRevisionException; RevisionDoesNotExistException;
                RevisionRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_application_revision(x_amz_target, request_options=request_options)
        )

    async def get_deployment(
        self, x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a deployment. The content property of the appSpecContent object in the returned
        revision is always null. Use GetApplicationRevision and the sha256 property of the returned appSpecContent
        object to get the content of the deployment’s AppSpec file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; InvalidDeploymentIdException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_deployment(x_amz_target, request_options=request_options))

    async def get_deployment_config(
        self,
        x_amz_target: XAmzTargetGetDeploymentConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentConfigDoesNotExistException; DeploymentConfigNameRequiredException;
                InvalidComputePlatformException; InvalidDeploymentConfigNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployment_config(x_amz_target, request_options=request_options)
        )

    async def get_deployment_group(
        self,
        x_amz_target: XAmzTargetGetDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupDoesNotExistException;
                DeploymentGroupNameRequiredException; InvalidApplicationNameException;
                InvalidDeploymentGroupNameException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_deployment_group(x_amz_target, request_options=request_options))

    async def get_deployment_instance(
        self,
        x_amz_target: XAmzTargetGetDeploymentInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an instance as part of a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; InstanceDoesNotExistException;
                InstanceIdRequiredException; InvalidComputePlatformException; InvalidDeploymentIdException;
                InvalidInstanceNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployment_instance(x_amz_target, request_options=request_options)
        )

    async def get_deployment_target(
        self,
        x_amz_target: XAmzTargetGetDeploymentTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a deployment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                DeploymentTargetDoesNotExistException; DeploymentTargetIdRequiredException;
                InvalidDeploymentIdException; InvalidDeploymentTargetIdException; InvalidInstanceNameException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployment_target(x_amz_target, request_options=request_options)
        )

    async def get_on_premises_instance(
        self,
        x_amz_target: XAmzTargetGetOnPremisesInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceNameRequiredException; InstanceNotRegisteredException; InvalidInstanceNameException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_on_premises_instance(x_amz_target, request_options=request_options)
        )

    async def list_application_revisions(
        self,
        x_amz_target: XAmzTargetListApplicationRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about revisions for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                BucketNameFilterRequiredException; InvalidApplicationNameException; InvalidBucketNameFilterException;
                InvalidDeployedStateFilterException; InvalidKeyPrefixFilterException; InvalidNextTokenException;
                InvalidSortByException; InvalidSortOrderException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_application_revisions(x_amz_target, request_options=request_options)
        )

    async def list_applications2(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the applications registered with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_applications2(x_amz_target, request_options=request_options))

    async def list_deployment_configs(
        self,
        x_amz_target: XAmzTargetListDeploymentConfigsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the deployment configurations with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_deployment_configs(x_amz_target, request_options=request_options)
        )

    async def list_deployment_groups(
        self,
        x_amz_target: XAmzTargetListDeploymentGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the deployment groups for an application registered with the Amazon Web Services user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                InvalidApplicationNameException; InvalidNextTokenException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_deployment_groups(x_amz_target, request_options=request_options)
        )

    async def list_deployment_instances(
        self,
        x_amz_target: XAmzTargetListDeploymentInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The newer BatchGetDeploymentTargets should be used instead because it works with all compute types.
        ListDeploymentInstances throws an exception if it is used with a compute platform other than EC2/On-premises or
        Lambda. Lists the instance for a deployment associated with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; DeploymentDoesNotExistException;
                DeploymentGroupDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                InvalidComputePlatformException; InvalidDeploymentIdException; InvalidDeploymentInstanceTypeException;
                InvalidInstanceStatusException; InvalidInstanceTypeException; InvalidNextTokenException;
                InvalidTargetFilterNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_deployment_instances(x_amz_target, request_options=request_options)
        )

    async def list_deployment_targets(
        self,
        x_amz_target: XAmzTargetListDeploymentTargetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns an array of target IDs that are associated a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; DeploymentDoesNotExistException;
                DeploymentGroupDoesNotExistException; DeploymentIdRequiredException; DeploymentNotStartedException;
                InvalidDeploymentIdException; InvalidDeploymentInstanceTypeException; InvalidInstanceStatusException;
                InvalidInstanceTypeException; InvalidNextTokenException; InvalidTargetFilterNameException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_deployment_targets(x_amz_target, request_options=request_options)
        )

    async def list_deployments(
        self, x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the deployments in a deployment group for an application registered with the user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentGroupDoesNotExistException; DeploymentGroupNameRequiredException;
                InvalidApplicationNameException; InvalidDeploymentGroupNameException; InvalidDeploymentStatusException;
                InvalidExternalIdException; InvalidInputException; InvalidNextTokenException; InvalidTimeRangeException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_deployments(x_amz_target, request_options=request_options))

    async def list_git_hub_account_token_names(
        self,
        x_amz_target: XAmzTargetListGitHubAccountTokenNamesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of stored connections to GitHub accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; OperationNotSupportedException; ResourceValidationException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_git_hub_account_token_names(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_on_premises_instances(
        self,
        x_amz_target: XAmzTargetListOnPremisesInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of names for one or more on-premises instances. Unless otherwise specified, both registered and
        deregistered on-premises instance names are listed. To list only registered or deregistered on-premises instance
        names, use the registration status parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidRegistrationStatusException; InvalidTagFilterException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_on_premises_instances(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of tags for the resource identified by a specified Amazon Resource Name (ARN). Tags are used
        to organize and categorize your CodeDeploy resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ArnNotSupportedException; InvalidArnException; ResourceArnRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def put_lifecycle_event_hook_execution_status(
        self,
        x_amz_target: XAmzTargetPutLifecycleEventHookExecutionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the result of a Lambda validation function. The function validates lifecycle hooks during a deployment
        that uses the Lambda or Amazon ECS compute platform. For Lambda deployments, the available lifecycle hooks are
        BeforeAllowTraffic and AfterAllowTraffic. For Amazon ECS deployments, the available lifecycle hooks are
        BeforeInstall, AfterInstall, AfterAllowTestTraffic, BeforeAllowTraffic, and AfterAllowTraffic. Lambda validation
        functions return Succeeded or Failed. For more information, see AppSpec 'hooks' Section for an Lambda Deployment
        and AppSpec 'hooks' Section for an Amazon ECS Deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentDoesNotExistException; DeploymentIdRequiredException; InvalidDeploymentIdException;
                InvalidLifecycleEventHookExecutionIdException; InvalidLifecycleEventHookExecutionStatusException;
                LifecycleEventAlreadyCompletedException; UnsupportedActionForDeploymentTypeException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_lifecycle_event_hook_execution_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def register_application_revision(
        self,
        x_amz_target: XAmzTargetRegisterApplicationRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers with CodeDeploy a revision for the specified application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ApplicationNameRequiredException; DescriptionTooLongException;
                InvalidApplicationNameException; InvalidRevisionException; RevisionRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_application_revision(x_amz_target, request_options=request_options)
        )

    async def register_on_premises_instance(
        self,
        x_amz_target: XAmzTargetRegisterOnPremisesInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers an on-premises instance. Only one IAM ARN (an IAM session ARN or IAM user ARN) is supported in the
        request. You cannot use both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IamArnRequiredException; IamSessionArnAlreadyRegisteredException;
                IamUserArnAlreadyRegisteredException; IamUserArnRequiredException;
                InstanceNameAlreadyRegisteredException; InstanceNameRequiredException; InvalidIamSessionArnException;
                InvalidIamUserArnException; InvalidInstanceNameException; MultipleIamArnsProvidedException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_on_premises_instance(x_amz_target, request_options=request_options)
        )

    async def remove_tags_from_on_premises_instances(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more tags from one or more on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InstanceLimitExceededException; InstanceNameRequiredException; InstanceNotRegisteredException;
                InvalidInstanceNameException; InvalidTagException; TagLimitExceededException; TagRequiredException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_tags_from_on_premises_instances(
                x_amz_target, request_options=request_options
            ),
        )

    async def skip_wait_time_for_instance_termination(
        self,
        x_amz_target: XAmzTargetSkipWaitTimeForInstanceTerminationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """In a blue/green deployment, overrides any specified wait time and starts terminating instances immediately
        after the traffic routing is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentAlreadyCompletedException; DeploymentDoesNotExistException;
                DeploymentIdRequiredException; DeploymentNotStartedException; InvalidDeploymentIdException;
                UnsupportedActionForDeploymentTypeException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.skip_wait_time_for_instance_termination(
                x_amz_target, request_options=request_options
            ),
        )

    async def stop_deployment(
        self, x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Attempts to stop an ongoing deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeploymentAlreadyCompletedException; DeploymentDoesNotExistException;
                DeploymentGroupDoesNotExistException; DeploymentIdRequiredException; InvalidDeploymentIdException;
                UnsupportedActionForDeploymentTypeException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_deployment(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates the list of tags in the input Tags parameter with the resource identified by the ResourceArn input
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ArnNotSupportedException; DeploymentConfigDoesNotExistException;
                DeploymentGroupDoesNotExistException; InvalidArnException; InvalidTagsToAddException;
                ResourceArnRequiredException; TagRequiredException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Disassociates a resource from a list of tags. The resource is identified by the ResourceArn input parameter.
        The tags are identified by the list of keys in the TagKeys input parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationDoesNotExistException; ArnNotSupportedException; DeploymentConfigDoesNotExistException;
                DeploymentGroupDoesNotExistException; InvalidArnException; InvalidTagsToAddException;
                ResourceArnRequiredException; TagRequiredException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_application2(
        self,
        x_amz_target: XAmzTargetUpdateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the name of an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApplicationAlreadyExistsException; ApplicationDoesNotExistException;
                ApplicationNameRequiredException; InvalidApplicationNameException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_application2(x_amz_target, request_options=request_options))

    async def update_deployment_group(
        self,
        x_amz_target: XAmzTargetUpdateDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlarmsLimitExceededException; ApplicationDoesNotExistException; ApplicationNameRequiredException;
                DeploymentConfigDoesNotExistException; DeploymentGroupAlreadyExistsException;
                DeploymentGroupDoesNotExistException; DeploymentGroupNameRequiredException;
                ECSServiceMappingLimitExceededException; InvalidAlarmConfigException; InvalidApplicationNameException;
                InvalidAutoRollbackConfigException; InvalidAutoScalingGroupException;
                InvalidAutoScalingGroupProcessToSuspendException; InvalidBlueGreenDeploymentConfigurationException;
                InvalidDeploymentConfigNameException; InvalidDeploymentGroupNameException;
                InvalidDeploymentStyleException; InvalidEC2TagCombinationException; InvalidEC2TagException;
                InvalidECSServiceException; InvalidInputException; InvalidLoadBalancerInfoException;
                InvalidOnPremisesTagCombinationException; InvalidRoleException; InvalidTagException;
                InvalidTargetGroupPairException; InvalidTrafficRoutingConfigurationException;
                InvalidTriggerConfigException; LifecycleHookLimitExceededException; TagSetListLimitExceededException;
                ThrottlingException; TriggerTargetsLimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_deployment_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAwsCodedeployWithRawResponse:
        return self._with_raw_response


class AwsCodedeployWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags_to_on_premises_instances(
        self,
        x_amz_target: XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToOnPremisesInstancesErrorBody]:
        """Adds tags to on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTagsToOnPremisesInstances"),
            headers=[
                param[XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_to_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    def batch_get_application_revisions(
        self,
        x_amz_target: XAmzTargetBatchGetApplicationRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetApplicationRevisionsErrorBody]:
        """Gets information about one or more application revisions. The maximum number of application revisions that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetApplicationRevisions"),
            headers=[
                param[XAmzTargetBatchGetApplicationRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_application_revisions_error_mapper,
            request_options=request_options,
        )

    def batch_get_applications2(
        self, x_amz_target: XAmzTargetBatchGetApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetApplications2ErrorBody]:
        """Gets information about one or more applications. The maximum number of applications that can be returned is
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetApplications"),
            headers=[
                param[XAmzTargetBatchGetApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_applications2_error_mapper,
            request_options=request_options,
        )

    def batch_get_deployment_groups(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentGroupsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeploymentGroupsErrorBody]:
        """Gets information about one or more deployment groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeploymentGroups"),
            headers=[
                param[XAmzTargetBatchGetDeploymentGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_deployment_groups_error_mapper,
            request_options=request_options,
        )

    def batch_get_deployment_instances(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeploymentInstancesErrorBody]:
        """This method works, but is deprecated. Use BatchGetDeploymentTargets instead. Returns an array of one or more
        instances associated with a deployment. This method works with EC2/On-premises and Lambda compute platforms. The
        newer BatchGetDeploymentTargets works with all compute platforms. The maximum number of instances that can be
        returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeploymentInstances"),
            headers=[
                param[XAmzTargetBatchGetDeploymentInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_deployment_instances_error_mapper,
            request_options=request_options,
        )

    def batch_get_deployment_targets(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentTargetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeploymentTargetsErrorBody]:
        """Returns an array of one or more targets associated with a deployment. This method works with all compute
        types and should be used instead of the deprecated BatchGetDeploymentInstances. The maximum number of targets
        that can be returned is 25. The type of targets returned depends on the deployment's compute platform or
        deployment method: EC2/On-premises: Information about Amazon EC2 instance targets. Lambda: Information about
        Lambda functions targets. Amazon ECS: Information about Amazon ECS service targets. CloudFormation: Information
        about targets of blue/green deployments initiated by a CloudFormation stack update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeploymentTargets"),
            headers=[
                param[XAmzTargetBatchGetDeploymentTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_deployment_targets_error_mapper,
            request_options=request_options,
        )

    def batch_get_deployments(
        self, x_amz_target: XAmzTargetBatchGetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetDeploymentsErrorBody]:
        """Gets information about one or more deployments. The maximum number of deployments that can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeployments"),
            headers=[
                param[XAmzTargetBatchGetDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_deployments_error_mapper,
            request_options=request_options,
        )

    def batch_get_on_premises_instances(
        self,
        x_amz_target: XAmzTargetBatchGetOnPremisesInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetOnPremisesInstancesErrorBody]:
        """Gets information about one or more on-premises instances. The maximum number of on-premises instances that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetOnPremisesInstances"),
            headers=[
                param[XAmzTargetBatchGetOnPremisesInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    def continue_deployment(
        self, x_amz_target: XAmzTargetContinueDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ContinueDeploymentErrorBody]:
        """For a blue/green deployment, starts the process of rerouting traffic from instances in the original
        environment to instances in the replacement environment without waiting for a specified wait time to elapse.
        (Traffic rerouting, which is achieved by registering instances in the replacement environment with the load
        balancer, can start as soon as all instances have a status of Ready.)

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ContinueDeployment"),
            headers=[
                param[XAmzTargetContinueDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=continue_deployment_error_mapper,
            request_options=request_options,
        )

    def create_application2(
        self, x_amz_target: XAmzTargetCreateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateApplication2ErrorBody]:
        """Creates an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApplication"),
            headers=[
                param[XAmzTargetCreateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_application2_error_mapper,
            request_options=request_options,
        )

    def create_deployment(
        self, x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDeploymentErrorBody]:
        """Deploys an application revision through the specified deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeployment"),
            headers=[
                param[XAmzTargetCreateDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    def create_deployment_config(
        self,
        x_amz_target: XAmzTargetCreateDeploymentConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDeploymentConfigErrorBody]:
        """Creates a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeploymentConfig"),
            headers=[
                param[XAmzTargetCreateDeploymentConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_deployment_config_error_mapper,
            request_options=request_options,
        )

    def create_deployment_group(
        self, x_amz_target: XAmzTargetCreateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDeploymentGroupErrorBody]:
        """Creates a deployment group to which application revisions are deployed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeploymentGroup"),
            headers=[
                param[XAmzTargetCreateDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_deployment_group_error_mapper,
            request_options=request_options,
        )

    def delete_application2(
        self, x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApplication2ErrorBody]:
        """Deletes an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplication"),
            headers=[
                param[XAmzTargetDeleteApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_application2_error_mapper,
            request_options=request_options,
        )

    def delete_deployment_config(
        self,
        x_amz_target: XAmzTargetDeleteDeploymentConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeploymentConfigErrorBody]:
        """Deletes a deployment configuration. A deployment configuration cannot be deleted if it is currently in use.
        Predefined configurations cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeploymentConfig"),
            headers=[
                param[XAmzTargetDeleteDeploymentConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_deployment_config_error_mapper,
            request_options=request_options,
        )

    def delete_deployment_group(
        self, x_amz_target: XAmzTargetDeleteDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDeploymentGroupErrorBody]:
        """Deletes a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeploymentGroup"),
            headers=[
                param[XAmzTargetDeleteDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_deployment_group_error_mapper,
            request_options=request_options,
        )

    def delete_git_hub_account_token(
        self,
        x_amz_target: XAmzTargetDeleteGitHubAccountTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGitHubAccountTokenErrorBody]:
        """Deletes a GitHub account connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteGitHubAccountToken"),
            headers=[
                param[XAmzTargetDeleteGitHubAccountTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_git_hub_account_token_error_mapper,
            request_options=request_options,
        )

    def delete_resources_by_external_id(
        self,
        x_amz_target: XAmzTargetDeleteResourcesByExternalIdOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes resources linked to an external ID. This action only applies if you have configured blue/green
        deployments through CloudFormation. It is not necessary to call this action directly. CloudFormation calls it on
        your behalf when it needs to delete stack resources. This action is offered publicly in case you need to delete
        resources to comply with General Data Protection Regulation (GDPR) requirements.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcesByExternalId"),
            headers=[
                param[XAmzTargetDeleteResourcesByExternalIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def deregister_on_premises_instance(
        self,
        x_amz_target: XAmzTargetDeregisterOnPremisesInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterOnPremisesInstanceErrorBody]:
        """Deregisters an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterOnPremisesInstance"),
            headers=[
                param[XAmzTargetDeregisterOnPremisesInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_on_premises_instance_error_mapper,
            request_options=request_options,
        )

    def get_application2(
        self, x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetApplication2ErrorBody]:
        """Gets information about an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplication"),
            headers=[
                param[XAmzTargetGetApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_application2_error_mapper,
            request_options=request_options,
        )

    def get_application_revision(
        self,
        x_amz_target: XAmzTargetGetApplicationRevisionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationRevisionErrorBody]:
        """Gets information about an application revision.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationRevision"),
            headers=[
                param[XAmzTargetGetApplicationRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_application_revision_error_mapper,
            request_options=request_options,
        )

    def get_deployment(
        self, x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeploymentErrorBody]:
        """Gets information about a deployment. The content property of the appSpecContent object in the returned
        revision is always null. Use GetApplicationRevision and the sha256 property of the returned appSpecContent
        object to get the content of the deployment’s AppSpec file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeployment"),
            headers=[
                param[XAmzTargetGetDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    def get_deployment_config(
        self, x_amz_target: XAmzTargetGetDeploymentConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeploymentConfigErrorBody]:
        """Gets information about a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentConfig"),
            headers=[
                param[XAmzTargetGetDeploymentConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_deployment_config_error_mapper,
            request_options=request_options,
        )

    def get_deployment_group(
        self, x_amz_target: XAmzTargetGetDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeploymentGroupErrorBody]:
        """Gets information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentGroup"),
            headers=[
                param[XAmzTargetGetDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_deployment_group_error_mapper,
            request_options=request_options,
        )

    def get_deployment_instance(
        self, x_amz_target: XAmzTargetGetDeploymentInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeploymentInstanceErrorBody]:
        """Gets information about an instance as part of a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentInstance"),
            headers=[
                param[XAmzTargetGetDeploymentInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_deployment_instance_error_mapper,
            request_options=request_options,
        )

    def get_deployment_target(
        self, x_amz_target: XAmzTargetGetDeploymentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeploymentTargetErrorBody]:
        """Returns information about a deployment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentTarget"),
            headers=[
                param[XAmzTargetGetDeploymentTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_deployment_target_error_mapper,
            request_options=request_options,
        )

    def get_on_premises_instance(
        self, x_amz_target: XAmzTargetGetOnPremisesInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOnPremisesInstanceErrorBody]:
        """Gets information about an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOnPremisesInstance"),
            headers=[
                param[XAmzTargetGetOnPremisesInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_on_premises_instance_error_mapper,
            request_options=request_options,
        )

    def list_application_revisions(
        self,
        x_amz_target: XAmzTargetListApplicationRevisionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationRevisionsErrorBody]:
        """Lists information about revisions for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationRevisions"),
            headers=[
                param[XAmzTargetListApplicationRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_revisions_error_mapper,
            request_options=request_options,
        )

    def list_applications2(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplications2ErrorBody]:
        """Lists the applications registered with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplications"),
            headers=[
                param[XAmzTargetListApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_applications2_error_mapper,
            request_options=request_options,
        )

    def list_deployment_configs(
        self, x_amz_target: XAmzTargetListDeploymentConfigsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDeploymentConfigsErrorBody]:
        """Lists the deployment configurations with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentConfigs"),
            headers=[
                param[XAmzTargetListDeploymentConfigsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_deployment_configs_error_mapper,
            request_options=request_options,
        )

    def list_deployment_groups(
        self, x_amz_target: XAmzTargetListDeploymentGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDeploymentGroupsErrorBody]:
        """Lists the deployment groups for an application registered with the Amazon Web Services user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentGroups"),
            headers=[
                param[XAmzTargetListDeploymentGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_deployment_groups_error_mapper,
            request_options=request_options,
        )

    def list_deployment_instances(
        self,
        x_amz_target: XAmzTargetListDeploymentInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeploymentInstancesErrorBody]:
        """The newer BatchGetDeploymentTargets should be used instead because it works with all compute types.
        ListDeploymentInstances throws an exception if it is used with a compute platform other than EC2/On-premises or
        Lambda. Lists the instance for a deployment associated with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentInstances"),
            headers=[
                param[XAmzTargetListDeploymentInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_deployment_instances_error_mapper,
            request_options=request_options,
        )

    def list_deployment_targets(
        self, x_amz_target: XAmzTargetListDeploymentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDeploymentTargetsErrorBody]:
        """Returns an array of target IDs that are associated a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentTargets"),
            headers=[
                param[XAmzTargetListDeploymentTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_deployment_targets_error_mapper,
            request_options=request_options,
        )

    def list_deployments(
        self, x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDeploymentsErrorBody]:
        """Lists the deployments in a deployment group for an application registered with the user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeployments"),
            headers=[
                param[XAmzTargetListDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_deployments_error_mapper,
            request_options=request_options,
        )

    def list_git_hub_account_token_names(
        self,
        x_amz_target: XAmzTargetListGitHubAccountTokenNamesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGitHubAccountTokenNamesErrorBody]:
        """Lists the names of stored connections to GitHub accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGitHubAccountTokenNames"),
            headers=[
                param[XAmzTargetListGitHubAccountTokenNamesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_git_hub_account_token_names_error_mapper,
            request_options=request_options,
        )

    def list_on_premises_instances(
        self,
        x_amz_target: XAmzTargetListOnPremisesInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOnPremisesInstancesErrorBody]:
        """Gets a list of names for one or more on-premises instances. Unless otherwise specified, both registered and
        deregistered on-premises instance names are listed. To list only registered or deregistered on-premises instance
        names, use the registration status parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListOnPremisesInstances"),
            headers=[
                param[XAmzTargetListOnPremisesInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns a list of tags for the resource identified by a specified Amazon Resource Name (ARN). Tags are used
        to organize and categorize your CodeDeploy resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def put_lifecycle_event_hook_execution_status(
        self,
        x_amz_target: XAmzTargetPutLifecycleEventHookExecutionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLifecycleEventHookExecutionStatusErrorBody]:
        """Sets the result of a Lambda validation function. The function validates lifecycle hooks during a deployment
        that uses the Lambda or Amazon ECS compute platform. For Lambda deployments, the available lifecycle hooks are
        BeforeAllowTraffic and AfterAllowTraffic. For Amazon ECS deployments, the available lifecycle hooks are
        BeforeInstall, AfterInstall, AfterAllowTestTraffic, BeforeAllowTraffic, and AfterAllowTraffic. Lambda validation
        functions return Succeeded or Failed. For more information, see AppSpec 'hooks' Section for an Lambda Deployment
        and AppSpec 'hooks' Section for an Amazon ECS Deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLifecycleEventHookExecutionStatus"),
            headers=[
                param[XAmzTargetPutLifecycleEventHookExecutionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_lifecycle_event_hook_execution_status_error_mapper,
            request_options=request_options,
        )

    def register_application_revision(
        self,
        x_amz_target: XAmzTargetRegisterApplicationRevisionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterApplicationRevisionErrorBody]:
        """Registers with CodeDeploy a revision for the specified application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterApplicationRevision"),
            headers=[
                param[XAmzTargetRegisterApplicationRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_application_revision_error_mapper,
            request_options=request_options,
        )

    def register_on_premises_instance(
        self,
        x_amz_target: XAmzTargetRegisterOnPremisesInstanceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterOnPremisesInstanceErrorBody]:
        """Registers an on-premises instance. Only one IAM ARN (an IAM session ARN or IAM user ARN) is supported in the
        request. You cannot use both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterOnPremisesInstance"),
            headers=[
                param[XAmzTargetRegisterOnPremisesInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_on_premises_instance_error_mapper,
            request_options=request_options,
        )

    def remove_tags_from_on_premises_instances(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromOnPremisesInstancesErrorBody]:
        """Removes one or more tags from one or more on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTagsFromOnPremisesInstances"),
            headers=[
                param[XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_from_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    def skip_wait_time_for_instance_termination(
        self,
        x_amz_target: XAmzTargetSkipWaitTimeForInstanceTerminationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SkipWaitTimeForInstanceTerminationErrorBody]:
        """In a blue/green deployment, overrides any specified wait time and starts terminating instances immediately
        after the traffic routing is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SkipWaitTimeForInstanceTermination"),
            headers=[
                param[XAmzTargetSkipWaitTimeForInstanceTerminationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=skip_wait_time_for_instance_termination_error_mapper,
            request_options=request_options,
        )

    def stop_deployment(
        self, x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopDeploymentErrorBody]:
        """Attempts to stop an ongoing deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDeployment"),
            headers=[
                param[XAmzTargetStopDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_deployment_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates the list of tags in the input Tags parameter with the resource identified by the ResourceArn input
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Disassociates a resource from a list of tags. The resource is identified by the ResourceArn input parameter.
        The tags are identified by the list of keys in the TagKeys input parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_application2(
        self, x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateApplication2ErrorBody]:
        """Changes the name of an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApplication"),
            headers=[
                param[XAmzTargetUpdateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_application2_error_mapper,
            request_options=request_options,
        )

    def update_deployment_group(
        self, x_amz_target: XAmzTargetUpdateDeploymentGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDeploymentGroupErrorBody]:
        """Changes information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDeploymentGroup"),
            headers=[
                param[XAmzTargetUpdateDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_deployment_group_error_mapper,
            request_options=request_options,
        )


class AsyncAwsCodedeployWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags_to_on_premises_instances(
        self,
        x_amz_target: XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToOnPremisesInstancesErrorBody]:
        """Adds tags to on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddTagsToOnPremisesInstances"),
            headers=[
                param[XAmzTargetAwsCodeDeployAwsCodedeployApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_to_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    async def batch_get_application_revisions(
        self,
        x_amz_target: XAmzTargetBatchGetApplicationRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetApplicationRevisionsErrorBody]:
        """Gets information about one or more application revisions. The maximum number of application revisions that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetApplicationRevisions"),
            headers=[
                param[XAmzTargetBatchGetApplicationRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_application_revisions_error_mapper,
            request_options=request_options,
        )

    async def batch_get_applications2(
        self,
        x_amz_target: XAmzTargetBatchGetApplicationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetApplications2ErrorBody]:
        """Gets information about one or more applications. The maximum number of applications that can be returned is
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetApplications"),
            headers=[
                param[XAmzTargetBatchGetApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_applications2_error_mapper,
            request_options=request_options,
        )

    async def batch_get_deployment_groups(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeploymentGroupsErrorBody]:
        """Gets information about one or more deployment groups.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeploymentGroups"),
            headers=[
                param[XAmzTargetBatchGetDeploymentGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_deployment_groups_error_mapper,
            request_options=request_options,
        )

    async def batch_get_deployment_instances(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeploymentInstancesErrorBody]:
        """This method works, but is deprecated. Use BatchGetDeploymentTargets instead. Returns an array of one or more
        instances associated with a deployment. This method works with EC2/On-premises and Lambda compute platforms. The
        newer BatchGetDeploymentTargets works with all compute platforms. The maximum number of instances that can be
        returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeploymentInstances"),
            headers=[
                param[XAmzTargetBatchGetDeploymentInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_deployment_instances_error_mapper,
            request_options=request_options,
        )

    async def batch_get_deployment_targets(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentTargetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeploymentTargetsErrorBody]:
        """Returns an array of one or more targets associated with a deployment. This method works with all compute
        types and should be used instead of the deprecated BatchGetDeploymentInstances. The maximum number of targets
        that can be returned is 25. The type of targets returned depends on the deployment's compute platform or
        deployment method: EC2/On-premises: Information about Amazon EC2 instance targets. Lambda: Information about
        Lambda functions targets. Amazon ECS: Information about Amazon ECS service targets. CloudFormation: Information
        about targets of blue/green deployments initiated by a CloudFormation stack update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeploymentTargets"),
            headers=[
                param[XAmzTargetBatchGetDeploymentTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_deployment_targets_error_mapper,
            request_options=request_options,
        )

    async def batch_get_deployments(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeploymentsErrorBody]:
        """Gets information about one or more deployments. The maximum number of deployments that can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDeployments"),
            headers=[
                param[XAmzTargetBatchGetDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_deployments_error_mapper,
            request_options=request_options,
        )

    async def batch_get_on_premises_instances(
        self,
        x_amz_target: XAmzTargetBatchGetOnPremisesInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetOnPremisesInstancesErrorBody]:
        """Gets information about one or more on-premises instances. The maximum number of on-premises instances that
        can be returned is 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetOnPremisesInstances"),
            headers=[
                param[XAmzTargetBatchGetOnPremisesInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    async def continue_deployment(
        self,
        x_amz_target: XAmzTargetContinueDeploymentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ContinueDeploymentErrorBody]:
        """For a blue/green deployment, starts the process of rerouting traffic from instances in the original
        environment to instances in the replacement environment without waiting for a specified wait time to elapse.
        (Traffic rerouting, which is achieved by registering instances in the replacement environment with the load
        balancer, can start as soon as all instances have a status of Ready.)

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ContinueDeployment"),
            headers=[
                param[XAmzTargetContinueDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=continue_deployment_error_mapper,
            request_options=request_options,
        )

    async def create_application2(
        self,
        x_amz_target: XAmzTargetCreateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplication2ErrorBody]:
        """Creates an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApplication"),
            headers=[
                param[XAmzTargetCreateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_application2_error_mapper,
            request_options=request_options,
        )

    async def create_deployment(
        self, x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDeploymentErrorBody]:
        """Deploys an application revision through the specified deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeployment"),
            headers=[
                param[XAmzTargetCreateDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    async def create_deployment_config(
        self,
        x_amz_target: XAmzTargetCreateDeploymentConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDeploymentConfigErrorBody]:
        """Creates a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeploymentConfig"),
            headers=[
                param[XAmzTargetCreateDeploymentConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_deployment_config_error_mapper,
            request_options=request_options,
        )

    async def create_deployment_group(
        self,
        x_amz_target: XAmzTargetCreateDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDeploymentGroupErrorBody]:
        """Creates a deployment group to which application revisions are deployed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDeploymentGroup"),
            headers=[
                param[XAmzTargetCreateDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_deployment_group_error_mapper,
            request_options=request_options,
        )

    async def delete_application2(
        self,
        x_amz_target: XAmzTargetDeleteApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplication2ErrorBody]:
        """Deletes an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplication"),
            headers=[
                param[XAmzTargetDeleteApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_application2_error_mapper,
            request_options=request_options,
        )

    async def delete_deployment_config(
        self,
        x_amz_target: XAmzTargetDeleteDeploymentConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeploymentConfigErrorBody]:
        """Deletes a deployment configuration. A deployment configuration cannot be deleted if it is currently in use.
        Predefined configurations cannot be deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeploymentConfig"),
            headers=[
                param[XAmzTargetDeleteDeploymentConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_deployment_config_error_mapper,
            request_options=request_options,
        )

    async def delete_deployment_group(
        self,
        x_amz_target: XAmzTargetDeleteDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeploymentGroupErrorBody]:
        """Deletes a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeploymentGroup"),
            headers=[
                param[XAmzTargetDeleteDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_deployment_group_error_mapper,
            request_options=request_options,
        )

    async def delete_git_hub_account_token(
        self,
        x_amz_target: XAmzTargetDeleteGitHubAccountTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGitHubAccountTokenErrorBody]:
        """Deletes a GitHub account connection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteGitHubAccountToken"),
            headers=[
                param[XAmzTargetDeleteGitHubAccountTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_git_hub_account_token_error_mapper,
            request_options=request_options,
        )

    async def delete_resources_by_external_id(
        self,
        x_amz_target: XAmzTargetDeleteResourcesByExternalIdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes resources linked to an external ID. This action only applies if you have configured blue/green
        deployments through CloudFormation. It is not necessary to call this action directly. CloudFormation calls it on
        your behalf when it needs to delete stack resources. This action is offered publicly in case you need to delete
        resources to comply with General Data Protection Regulation (GDPR) requirements.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourcesByExternalId"),
            headers=[
                param[XAmzTargetDeleteResourcesByExternalIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def deregister_on_premises_instance(
        self,
        x_amz_target: XAmzTargetDeregisterOnPremisesInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterOnPremisesInstanceErrorBody]:
        """Deregisters an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterOnPremisesInstance"),
            headers=[
                param[XAmzTargetDeregisterOnPremisesInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_on_premises_instance_error_mapper,
            request_options=request_options,
        )

    async def get_application2(
        self, x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetApplication2ErrorBody]:
        """Gets information about an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplication"),
            headers=[
                param[XAmzTargetGetApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_application2_error_mapper,
            request_options=request_options,
        )

    async def get_application_revision(
        self,
        x_amz_target: XAmzTargetGetApplicationRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationRevisionErrorBody]:
        """Gets information about an application revision.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationRevision"),
            headers=[
                param[XAmzTargetGetApplicationRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_application_revision_error_mapper,
            request_options=request_options,
        )

    async def get_deployment(
        self, x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeploymentErrorBody]:
        """Gets information about a deployment. The content property of the appSpecContent object in the returned
        revision is always null. Use GetApplicationRevision and the sha256 property of the returned appSpecContent
        object to get the content of the deployment’s AppSpec file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeployment"),
            headers=[
                param[XAmzTargetGetDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    async def get_deployment_config(
        self,
        x_amz_target: XAmzTargetGetDeploymentConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeploymentConfigErrorBody]:
        """Gets information about a deployment configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentConfig"),
            headers=[
                param[XAmzTargetGetDeploymentConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_deployment_config_error_mapper,
            request_options=request_options,
        )

    async def get_deployment_group(
        self,
        x_amz_target: XAmzTargetGetDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeploymentGroupErrorBody]:
        """Gets information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentGroup"),
            headers=[
                param[XAmzTargetGetDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_deployment_group_error_mapper,
            request_options=request_options,
        )

    async def get_deployment_instance(
        self,
        x_amz_target: XAmzTargetGetDeploymentInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeploymentInstanceErrorBody]:
        """Gets information about an instance as part of a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentInstance"),
            headers=[
                param[XAmzTargetGetDeploymentInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_deployment_instance_error_mapper,
            request_options=request_options,
        )

    async def get_deployment_target(
        self,
        x_amz_target: XAmzTargetGetDeploymentTargetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeploymentTargetErrorBody]:
        """Returns information about a deployment target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeploymentTarget"),
            headers=[
                param[XAmzTargetGetDeploymentTargetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_deployment_target_error_mapper,
            request_options=request_options,
        )

    async def get_on_premises_instance(
        self,
        x_amz_target: XAmzTargetGetOnPremisesInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOnPremisesInstanceErrorBody]:
        """Gets information about an on-premises instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOnPremisesInstance"),
            headers=[
                param[XAmzTargetGetOnPremisesInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_on_premises_instance_error_mapper,
            request_options=request_options,
        )

    async def list_application_revisions(
        self,
        x_amz_target: XAmzTargetListApplicationRevisionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationRevisionsErrorBody]:
        """Lists information about revisions for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationRevisions"),
            headers=[
                param[XAmzTargetListApplicationRevisionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_revisions_error_mapper,
            request_options=request_options,
        )

    async def list_applications2(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplications2ErrorBody]:
        """Lists the applications registered with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplications"),
            headers=[
                param[XAmzTargetListApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_applications2_error_mapper,
            request_options=request_options,
        )

    async def list_deployment_configs(
        self,
        x_amz_target: XAmzTargetListDeploymentConfigsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeploymentConfigsErrorBody]:
        """Lists the deployment configurations with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentConfigs"),
            headers=[
                param[XAmzTargetListDeploymentConfigsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_deployment_configs_error_mapper,
            request_options=request_options,
        )

    async def list_deployment_groups(
        self,
        x_amz_target: XAmzTargetListDeploymentGroupsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeploymentGroupsErrorBody]:
        """Lists the deployment groups for an application registered with the Amazon Web Services user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentGroups"),
            headers=[
                param[XAmzTargetListDeploymentGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_deployment_groups_error_mapper,
            request_options=request_options,
        )

    async def list_deployment_instances(
        self,
        x_amz_target: XAmzTargetListDeploymentInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeploymentInstancesErrorBody]:
        """The newer BatchGetDeploymentTargets should be used instead because it works with all compute types.
        ListDeploymentInstances throws an exception if it is used with a compute platform other than EC2/On-premises or
        Lambda. Lists the instance for a deployment associated with the user or Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentInstances"),
            headers=[
                param[XAmzTargetListDeploymentInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_deployment_instances_error_mapper,
            request_options=request_options,
        )

    async def list_deployment_targets(
        self,
        x_amz_target: XAmzTargetListDeploymentTargetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeploymentTargetsErrorBody]:
        """Returns an array of target IDs that are associated a deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeploymentTargets"),
            headers=[
                param[XAmzTargetListDeploymentTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_deployment_targets_error_mapper,
            request_options=request_options,
        )

    async def list_deployments(
        self, x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDeploymentsErrorBody]:
        """Lists the deployments in a deployment group for an application registered with the user or Amazon Web
        Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeployments"),
            headers=[
                param[XAmzTargetListDeploymentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_git_hub_account_token_names(
        self,
        x_amz_target: XAmzTargetListGitHubAccountTokenNamesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGitHubAccountTokenNamesErrorBody]:
        """Lists the names of stored connections to GitHub accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGitHubAccountTokenNames"),
            headers=[
                param[XAmzTargetListGitHubAccountTokenNamesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_git_hub_account_token_names_error_mapper,
            request_options=request_options,
        )

    async def list_on_premises_instances(
        self,
        x_amz_target: XAmzTargetListOnPremisesInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOnPremisesInstancesErrorBody]:
        """Gets a list of names for one or more on-premises instances. Unless otherwise specified, both registered and
        deregistered on-premises instance names are listed. To list only registered or deregistered on-premises instance
        names, use the registration status parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListOnPremisesInstances"),
            headers=[
                param[XAmzTargetListOnPremisesInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns a list of tags for the resource identified by a specified Amazon Resource Name (ARN). Tags are used
        to organize and categorize your CodeDeploy resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def put_lifecycle_event_hook_execution_status(
        self,
        x_amz_target: XAmzTargetPutLifecycleEventHookExecutionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLifecycleEventHookExecutionStatusErrorBody]:
        """Sets the result of a Lambda validation function. The function validates lifecycle hooks during a deployment
        that uses the Lambda or Amazon ECS compute platform. For Lambda deployments, the available lifecycle hooks are
        BeforeAllowTraffic and AfterAllowTraffic. For Amazon ECS deployments, the available lifecycle hooks are
        BeforeInstall, AfterInstall, AfterAllowTestTraffic, BeforeAllowTraffic, and AfterAllowTraffic. Lambda validation
        functions return Succeeded or Failed. For more information, see AppSpec 'hooks' Section for an Lambda Deployment
        and AppSpec 'hooks' Section for an Amazon ECS Deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLifecycleEventHookExecutionStatus"),
            headers=[
                param[XAmzTargetPutLifecycleEventHookExecutionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_lifecycle_event_hook_execution_status_error_mapper,
            request_options=request_options,
        )

    async def register_application_revision(
        self,
        x_amz_target: XAmzTargetRegisterApplicationRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterApplicationRevisionErrorBody]:
        """Registers with CodeDeploy a revision for the specified application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterApplicationRevision"),
            headers=[
                param[XAmzTargetRegisterApplicationRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_application_revision_error_mapper,
            request_options=request_options,
        )

    async def register_on_premises_instance(
        self,
        x_amz_target: XAmzTargetRegisterOnPremisesInstanceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterOnPremisesInstanceErrorBody]:
        """Registers an on-premises instance. Only one IAM ARN (an IAM session ARN or IAM user ARN) is supported in the
        request. You cannot use both.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterOnPremisesInstance"),
            headers=[
                param[XAmzTargetRegisterOnPremisesInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_on_premises_instance_error_mapper,
            request_options=request_options,
        )

    async def remove_tags_from_on_premises_instances(
        self,
        x_amz_target: XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromOnPremisesInstancesErrorBody]:
        """Removes one or more tags from one or more on-premises instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveTagsFromOnPremisesInstances"),
            headers=[
                param[XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_from_on_premises_instances_error_mapper,
            request_options=request_options,
        )

    async def skip_wait_time_for_instance_termination(
        self,
        x_amz_target: XAmzTargetSkipWaitTimeForInstanceTerminationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SkipWaitTimeForInstanceTerminationErrorBody]:
        """In a blue/green deployment, overrides any specified wait time and starts terminating instances immediately
        after the traffic routing is complete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SkipWaitTimeForInstanceTermination"),
            headers=[
                param[XAmzTargetSkipWaitTimeForInstanceTerminationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=skip_wait_time_for_instance_termination_error_mapper,
            request_options=request_options,
        )

    async def stop_deployment(
        self, x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopDeploymentErrorBody]:
        """Attempts to stop an ongoing deployment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDeployment"),
            headers=[
                param[XAmzTargetStopDeploymentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_deployment_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates the list of tags in the input Tags parameter with the resource identified by the ResourceArn input
        parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Disassociates a resource from a list of tags. The resource is identified by the ResourceArn input parameter.
        The tags are identified by the list of keys in the TagKeys input parameter.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_application2(
        self,
        x_amz_target: XAmzTargetUpdateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApplication2ErrorBody]:
        """Changes the name of an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApplication"),
            headers=[
                param[XAmzTargetUpdateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_application2_error_mapper,
            request_options=request_options,
        )

    async def update_deployment_group(
        self,
        x_amz_target: XAmzTargetUpdateDeploymentGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDeploymentGroupErrorBody]:
        """Changes information about a deployment group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDeploymentGroup"),
            headers=[
                param[XAmzTargetUpdateDeploymentGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_deployment_group_error_mapper,
            request_options=request_options,
        )
