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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_recording_configurations_error import (
    ListRecordingConfigurationsErrorBody,
    list_recording_configurations_error_mapper,
)
from ..models.list_recording_configurations_request import (
    ListRecordingConfigurationsRequest,
    ListRecordingConfigurationsRequestDict,
)
from ..models.list_recording_configurations_response import ListRecordingConfigurationsResponse
from ..server.server import Server


class Listrecordingconfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListrecordingconfigurationsWithRawResponse(client, server, auth)

    def list_recording_configurations(
        self,
        *,
        body: ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecordingConfigurationsResponse:
        """Gets summary information about all recording configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_recording_configurations(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListrecordingconfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncListrecordingconfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListrecordingconfigurationsWithRawResponse(client, server, auth)

    async def list_recording_configurations(
        self,
        *,
        body: ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecordingConfigurationsResponse:
        """Gets summary information about all recording configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_recording_configurations(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListrecordingconfigurationsWithRawResponse:
        return self._with_raw_response


class ListrecordingconfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_recording_configurations(
        self,
        *,
        body: ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecordingConfigurationsResponse, ListRecordingConfigurationsErrorBody]:
        """Gets summary information about all recording configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListRecordingConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecordingConfigurationsResponse],
            error_mapper=list_recording_configurations_error_mapper,
            request_options=request_options,
        )


class AsyncListrecordingconfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_recording_configurations(
        self,
        *,
        body: ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecordingConfigurationsResponse, ListRecordingConfigurationsErrorBody]:
        """Gets summary information about all recording configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListRecordingConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecordingConfigurationsResponse],
            error_mapper=list_recording_configurations_error_mapper,
            request_options=request_options,
        )
