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
from ..errors.delete_stream_key_error import DeleteStreamKeyErrorBody, delete_stream_key_error_mapper
from ..models.delete_stream_key_request import DeleteStreamKeyRequest, DeleteStreamKeyRequestDict
from ..server.server import Server


class Deletestreamkey:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeletestreamkeyWithRawResponse(client, server, auth)

    def delete_stream_key(
        self,
        *,
        body: DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the stream key for the specified ARN, so it can no longer be used to stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DeletestreamkeyWithRawResponse:
        return self._with_raw_response


class AsyncDeletestreamkey:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeletestreamkeyWithRawResponse(client, server, auth)

    async def delete_stream_key(
        self,
        *,
        body: DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the stream key for the specified ARN, so it can no longer be used to stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.delete_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeletestreamkeyWithRawResponse:
        return self._with_raw_response


class DeletestreamkeyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_stream_key(
        self,
        *,
        body: DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteStreamKeyErrorBody]:
        """Deletes the stream key for the specified ARN, so it can no longer be used to stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_stream_key_error_mapper,
            request_options=request_options,
        )


class AsyncDeletestreamkeyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_stream_key(
        self,
        *,
        body: DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteStreamKeyErrorBody]:
        """Deletes the stream key for the specified ARN, so it can no longer be used to stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_stream_key_error_mapper,
            request_options=request_options,
        )
