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
from ..errors.batch_get_stream_key_error import BatchGetStreamKeyErrorBody, batch_get_stream_key_error_mapper
from ..models.batch_get_stream_key_request import BatchGetStreamKeyRequest, BatchGetStreamKeyRequestDict
from ..models.batch_get_stream_key_response import BatchGetStreamKeyResponse
from ..server.server import Server


class Batchgetstreamkey:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BatchgetstreamkeyWithRawResponse(client, server, auth)

    def batch_get_stream_key(
        self,
        *,
        body: BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetStreamKeyResponse:
        """Performs GetStreamKey on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailable ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ServiceUnavailable | RawError``."""
        return unwrap(self._with_raw_response.batch_get_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> BatchgetstreamkeyWithRawResponse:
        return self._with_raw_response


class AsyncBatchgetstreamkey:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBatchgetstreamkeyWithRawResponse(client, server, auth)

    async def batch_get_stream_key(
        self,
        *,
        body: BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetStreamKeyResponse:
        """Performs GetStreamKey on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailable ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ServiceUnavailable | RawError``."""
        return unwrap(await self._with_raw_response.batch_get_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBatchgetstreamkeyWithRawResponse:
        return self._with_raw_response


class BatchgetstreamkeyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_stream_key(
        self,
        *,
        body: BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetStreamKeyResponse, BatchGetStreamKeyErrorBody]:
        """Performs GetStreamKey on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/BatchGetStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetStreamKeyResponse],
            error_mapper=batch_get_stream_key_error_mapper,
            request_options=request_options,
        )


class AsyncBatchgetstreamkeyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_stream_key(
        self,
        *,
        body: BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetStreamKeyResponse, BatchGetStreamKeyErrorBody]:
        """Performs GetStreamKey on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/BatchGetStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetStreamKeyResponse],
            error_mapper=batch_get_stream_key_error_mapper,
            request_options=request_options,
        )
