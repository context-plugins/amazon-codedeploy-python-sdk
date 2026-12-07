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
from ..errors.batch_get_applications_error import BatchGetApplicationsErrorBody, batch_get_applications_error_mapper
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.get_application_error import GetApplicationErrorBody, get_application_error_mapper
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_create_application import XAmzTargetCreateApplicationOrStr
from ..models.enums.x_amz_target_delete_application import XAmzTargetDeleteApplicationOrStr
from ..models.enums.x_amz_target_get_application import XAmzTargetGetApplicationOrStr
from ..models.enums.x_amz_target_list_applications import XAmzTargetListApplicationsOrStr
from ..models.enums.x_amz_target_update_application import XAmzTargetUpdateApplicationOrStr
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def batch_get_applications(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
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
        return unwrap(self._with_raw_response.batch_get_applications(x_amz_target, request_options=request_options))

    def create_application(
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
        return unwrap(self._with_raw_response.create_application(x_amz_target, request_options=request_options))

    def delete_application(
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
        return unwrap(self._with_raw_response.delete_application(x_amz_target, request_options=request_options))

    def get_application(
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
        return unwrap(self._with_raw_response.get_application(x_amz_target, request_options=request_options))

    def list_applications(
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
        return unwrap(self._with_raw_response.list_applications(x_amz_target, request_options=request_options))

    def update_application(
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
        return unwrap(self._with_raw_response.update_application(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def batch_get_applications(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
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
            await self._with_raw_response.batch_get_applications(x_amz_target, request_options=request_options)
        )

    async def create_application(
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
        return unwrap(await self._with_raw_response.create_application(x_amz_target, request_options=request_options))

    async def delete_application(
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
        return unwrap(await self._with_raw_response.delete_application(x_amz_target, request_options=request_options))

    async def get_application(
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
        return unwrap(await self._with_raw_response.get_application(x_amz_target, request_options=request_options))

    async def list_applications(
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
        return unwrap(await self._with_raw_response.list_applications(x_amz_target, request_options=request_options))

    async def update_application(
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
        return unwrap(await self._with_raw_response.update_application(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_applications(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetApplicationsErrorBody]:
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
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_applications_error_mapper,
            request_options=request_options,
        )

    def create_application(
        self, x_amz_target: XAmzTargetCreateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateApplicationErrorBody]:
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
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApplicationErrorBody]:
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
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def get_application(
        self, x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetApplicationErrorBody]:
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
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplicationsErrorBody]:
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
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self, x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateApplicationErrorBody]:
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
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_applications(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetApplicationsErrorBody]:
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
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_applications_error_mapper,
            request_options=request_options,
        )

    async def create_application(
        self,
        x_amz_target: XAmzTargetCreateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplicationErrorBody]:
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
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self,
        x_amz_target: XAmzTargetDeleteApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationErrorBody]:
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
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def get_application(
        self, x_amz_target: XAmzTargetGetApplicationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetApplicationErrorBody]:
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
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplicationsErrorBody]:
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
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        x_amz_target: XAmzTargetUpdateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApplicationErrorBody]:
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
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
