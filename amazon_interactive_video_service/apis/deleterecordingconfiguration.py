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
from ..errors.delete_recording_configuration_error import (
    DeleteRecordingConfigurationErrorBody,
    delete_recording_configuration_error_mapper,
)
from ..models.delete_recording_configuration_request import (
    DeleteRecordingConfigurationRequest,
    DeleteRecordingConfigurationRequestDict,
)
from ..server.server import Server


class Deleterecordingconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleterecordingconfigurationWithRawResponse(client, server, auth)

    def delete_recording_configuration(
        self,
        *,
        body: DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the recording configuration for the specified ARN. If you try to delete a recording configuration
        that is associated with a channel, you will get an error (409 ConflictException). To avoid this, for all
        channels that reference the recording configuration, first use UpdateChannel to set the
        recordingConfigurationArn field to an empty string, then use DeleteRecordingConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_recording_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DeleterecordingconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncDeleterecordingconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleterecordingconfigurationWithRawResponse(client, server, auth)

    async def delete_recording_configuration(
        self,
        *,
        body: DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the recording configuration for the specified ARN. If you try to delete a recording configuration
        that is associated with a channel, you will get an error (409 ConflictException). To avoid this, for all
        channels that reference the recording configuration, first use UpdateChannel to set the
        recordingConfigurationArn field to an empty string, then use DeleteRecordingConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_recording_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeleterecordingconfigurationWithRawResponse:
        return self._with_raw_response


class DeleterecordingconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_recording_configuration(
        self,
        *,
        body: DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRecordingConfigurationErrorBody]:
        """Deletes the recording configuration for the specified ARN. If you try to delete a recording configuration
        that is associated with a channel, you will get an error (409 ConflictException). To avoid this, for all
        channels that reference the recording configuration, first use UpdateChannel to set the
        recordingConfigurationArn field to an empty string, then use DeleteRecordingConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteRecordingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_recording_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncDeleterecordingconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_recording_configuration(
        self,
        *,
        body: DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRecordingConfigurationErrorBody]:
        """Deletes the recording configuration for the specified ARN. If you try to delete a recording configuration
        that is associated with a channel, you will get an error (409 ConflictException). To avoid this, for all
        channels that reference the recording configuration, first use UpdateChannel to set the
        recordingConfigurationArn field to an empty string, then use DeleteRecordingConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteRecordingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_recording_configuration_error_mapper,
            request_options=request_options,
        )
