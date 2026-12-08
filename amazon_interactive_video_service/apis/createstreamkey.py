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
from ..errors.create_stream_key_error import CreateStreamKeyErrorBody, create_stream_key_error_mapper
from ..models.create_stream_key_request import CreateStreamKeyRequest, CreateStreamKeyRequestDict
from ..models.create_stream_key_response import CreateStreamKeyResponse
from ..server.server import Server


class Createstreamkey:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreatestreamkeyWithRawResponse(client, server, auth)

    def create_stream_key(
        self,
        *,
        body: CreateStreamKeyRequest | CreateStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStreamKeyResponse:
        """Creates a stream key, used to initiate a stream, for the specified channel ARN. Note that CreateChannel
        creates a stream key. If you subsequently use CreateStreamKey on the same channel, it will fail because a stream
        key already exists and there is a limit of 1 stream key per channel. To reset the stream key on a channel, use
        DeleteStreamKey and then CreateStreamKey.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.create_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreatestreamkeyWithRawResponse:
        return self._with_raw_response


class AsyncCreatestreamkey:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreatestreamkeyWithRawResponse(client, server, auth)

    async def create_stream_key(
        self,
        *,
        body: CreateStreamKeyRequest | CreateStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamKeyResponse:
        """Creates a stream key, used to initiate a stream, for the specified channel ARN. Note that CreateChannel
        creates a stream key. If you subsequently use CreateStreamKey on the same channel, it will fail because a stream
        key already exists and there is a limit of 1 stream key per channel. To reset the stream key on a channel, use
        DeleteStreamKey and then CreateStreamKey.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.create_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreatestreamkeyWithRawResponse:
        return self._with_raw_response


class CreatestreamkeyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stream_key(
        self,
        *,
        body: CreateStreamKeyRequest | CreateStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamKeyResponse, CreateStreamKeyErrorBody]:
        """Creates a stream key, used to initiate a stream, for the specified channel ARN. Note that CreateChannel
        creates a stream key. If you subsequently use CreateStreamKey on the same channel, it will fail because a stream
        key already exists and there is a limit of 1 stream key per channel. To reset the stream key on a channel, use
        DeleteStreamKey and then CreateStreamKey.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStreamKeyRequest | CreateStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStreamKeyResponse],
            error_mapper=create_stream_key_error_mapper,
            request_options=request_options,
        )


class AsyncCreatestreamkeyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stream_key(
        self,
        *,
        body: CreateStreamKeyRequest | CreateStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamKeyResponse, CreateStreamKeyErrorBody]:
        """Creates a stream key, used to initiate a stream, for the specified channel ARN. Note that CreateChannel
        creates a stream key. If you subsequently use CreateStreamKey on the same channel, it will fail because a stream
        key already exists and there is a limit of 1 stream key per channel. To reset the stream key on a channel, use
        DeleteStreamKey and then CreateStreamKey.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStreamKeyRequest | CreateStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStreamKeyResponse],
            error_mapper=create_stream_key_error_mapper,
            request_options=request_options,
        )
