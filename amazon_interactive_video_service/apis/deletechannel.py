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
from ..errors.delete_channel_error import DeleteChannelErrorBody, delete_channel_error_mapper
from ..models.delete_channel_request import DeleteChannelRequest, DeleteChannelRequestDict
from ..server.server import Server


class Deletechannel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeletechannelWithRawResponse(client, server, auth)

    def delete_channel(
        self,
        *,
        body: DeleteChannelRequest | DeleteChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified channel and its associated stream keys. If you try to delete a live channel, you will
        get an error (409 ConflictException). To delete a channel that is live, call StopStream, wait for the Amazon
        EventBridge "Stream End" event (to verify that the stream's state is no longer Live), then call DeleteChannel.
        (See Using EventBridge with Amazon IVS.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DeletechannelWithRawResponse:
        return self._with_raw_response


class AsyncDeletechannel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeletechannelWithRawResponse(client, server, auth)

    async def delete_channel(
        self,
        *,
        body: DeleteChannelRequest | DeleteChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified channel and its associated stream keys. If you try to delete a live channel, you will
        get an error (409 ConflictException). To delete a channel that is live, call StopStream, wait for the Amazon
        EventBridge "Stream End" event (to verify that the stream's state is no longer Live), then call DeleteChannel.
        (See Using EventBridge with Amazon IVS.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeletechannelWithRawResponse:
        return self._with_raw_response


class DeletechannelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_channel(
        self,
        *,
        body: DeleteChannelRequest | DeleteChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteChannelErrorBody]:
        """Deletes the specified channel and its associated stream keys. If you try to delete a live channel, you will
        get an error (409 ConflictException). To delete a channel that is live, call StopStream, wait for the Amazon
        EventBridge "Stream End" event (to verify that the stream's state is no longer Live), then call DeleteChannel.
        (See Using EventBridge with Amazon IVS.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteChannelRequest | DeleteChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_channel_error_mapper,
            request_options=request_options,
        )


class AsyncDeletechannelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_channel(
        self,
        *,
        body: DeleteChannelRequest | DeleteChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteChannelErrorBody]:
        """Deletes the specified channel and its associated stream keys. If you try to delete a live channel, you will
        get an error (409 ConflictException). To delete a channel that is live, call StopStream, wait for the Amazon
        EventBridge "Stream End" event (to verify that the stream's state is no longer Live), then call DeleteChannel.
        (See Using EventBridge with Amazon IVS.)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteChannelRequest | DeleteChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_channel_error_mapper,
            request_options=request_options,
        )
