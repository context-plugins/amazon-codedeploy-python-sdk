from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.batch_get_deployments2_error import BatchGetDeployments2ErrorBody, batch_get_deployments2_error_mapper
from ..errors.create_deployment2_error import CreateDeployment2ErrorBody, create_deployment2_error_mapper
from ..errors.get_deployment2_error import GetDeployment2ErrorBody, get_deployment2_error_mapper
from ..errors.list_deployments2_error import ListDeployments2ErrorBody, list_deployments2_error_mapper
from ..errors.stop_deployment2_error import StopDeployment2ErrorBody, stop_deployment2_error_mapper
from ..models.enums.x_amz_target_batch_get_deployments import XAmzTargetBatchGetDeploymentsOrStr
from ..models.enums.x_amz_target_create_deployment import XAmzTargetCreateDeploymentOrStr
from ..models.enums.x_amz_target_get_deployment import XAmzTargetGetDeploymentOrStr
from ..models.enums.x_amz_target_list_deployments import XAmzTargetListDeploymentsOrStr
from ..models.enums.x_amz_target_stop_deployment import XAmzTargetStopDeploymentOrStr
from ..server.server import Server


class Deployments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeploymentsWithRawResponse(client, server, auth)

    def batch_get_deployments2(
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
        return unwrap(self._with_raw_response.batch_get_deployments2(x_amz_target, request_options=request_options))

    def create_deployment2(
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
        return unwrap(self._with_raw_response.create_deployment2(x_amz_target, request_options=request_options))

    def get_deployment2(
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
        return unwrap(self._with_raw_response.get_deployment2(x_amz_target, request_options=request_options))

    def list_deployments2(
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
        return unwrap(self._with_raw_response.list_deployments2(x_amz_target, request_options=request_options))

    def stop_deployment2(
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
        return unwrap(self._with_raw_response.stop_deployment2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DeploymentsWithRawResponse:
        return self._with_raw_response


class AsyncDeployments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeploymentsWithRawResponse(client, server, auth)

    async def batch_get_deployments2(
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
            await self._with_raw_response.batch_get_deployments2(x_amz_target, request_options=request_options)
        )

    async def create_deployment2(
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
        return unwrap(await self._with_raw_response.create_deployment2(x_amz_target, request_options=request_options))

    async def get_deployment2(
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
        return unwrap(await self._with_raw_response.get_deployment2(x_amz_target, request_options=request_options))

    async def list_deployments2(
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
        return unwrap(await self._with_raw_response.list_deployments2(x_amz_target, request_options=request_options))

    async def stop_deployment2(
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
        return unwrap(await self._with_raw_response.stop_deployment2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeploymentsWithRawResponse:
        return self._with_raw_response


class DeploymentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_deployments2(
        self, x_amz_target: XAmzTargetBatchGetDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetDeployments2ErrorBody]:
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
            error_mapper=batch_get_deployments2_error_mapper,
            request_options=request_options,
        )

    def create_deployment2(
        self, x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDeployment2ErrorBody]:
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
            error_mapper=create_deployment2_error_mapper,
            request_options=request_options,
        )

    def get_deployment2(
        self, x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeployment2ErrorBody]:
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
            error_mapper=get_deployment2_error_mapper,
            request_options=request_options,
        )

    def list_deployments2(
        self, x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDeployments2ErrorBody]:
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
            error_mapper=list_deployments2_error_mapper,
            request_options=request_options,
        )

    def stop_deployment2(
        self, x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopDeployment2ErrorBody]:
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
            error_mapper=stop_deployment2_error_mapper,
            request_options=request_options,
        )


class AsyncDeploymentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_deployments2(
        self,
        x_amz_target: XAmzTargetBatchGetDeploymentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDeployments2ErrorBody]:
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
            error_mapper=batch_get_deployments2_error_mapper,
            request_options=request_options,
        )

    async def create_deployment2(
        self, x_amz_target: XAmzTargetCreateDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDeployment2ErrorBody]:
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
            error_mapper=create_deployment2_error_mapper,
            request_options=request_options,
        )

    async def get_deployment2(
        self, x_amz_target: XAmzTargetGetDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeployment2ErrorBody]:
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
            error_mapper=get_deployment2_error_mapper,
            request_options=request_options,
        )

    async def list_deployments2(
        self, x_amz_target: XAmzTargetListDeploymentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDeployments2ErrorBody]:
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
            error_mapper=list_deployments2_error_mapper,
            request_options=request_options,
        )

    async def stop_deployment2(
        self, x_amz_target: XAmzTargetStopDeploymentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopDeployment2ErrorBody]:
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
            error_mapper=stop_deployment2_error_mapper,
            request_options=request_options,
        )
