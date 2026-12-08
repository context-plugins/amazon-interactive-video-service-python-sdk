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
from ..errors.get_recording_configuration_error import (
    GetRecordingConfigurationErrorBody,
    get_recording_configuration_error_mapper,
)
from ..models.get_recording_configuration_request import (
    GetRecordingConfigurationRequest,
    GetRecordingConfigurationRequestDict,
)
from ..models.get_recording_configuration_response import GetRecordingConfigurationResponse
from ..server.server import Server


class Getrecordingconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetrecordingconfigurationWithRawResponse(client, server, auth)

    def get_recording_configuration(
        self,
        *,
        body: GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRecordingConfigurationResponse:
        """Gets the recording configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_recording_configuration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GetrecordingconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncGetrecordingconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetrecordingconfigurationWithRawResponse(client, server, auth)

    async def get_recording_configuration(
        self,
        *,
        body: GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRecordingConfigurationResponse:
        """Gets the recording configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_recording_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetrecordingconfigurationWithRawResponse:
        return self._with_raw_response


class GetrecordingconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_recording_configuration(
        self,
        *,
        body: GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecordingConfigurationResponse, GetRecordingConfigurationErrorBody]:
        """Gets the recording configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetRecordingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRecordingConfigurationResponse],
            error_mapper=get_recording_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncGetrecordingconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_recording_configuration(
        self,
        *,
        body: GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRecordingConfigurationResponse, GetRecordingConfigurationErrorBody]:
        """Gets the recording configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetRecordingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRecordingConfigurationResponse],
            error_mapper=get_recording_configuration_error_mapper,
            request_options=request_options,
        )
