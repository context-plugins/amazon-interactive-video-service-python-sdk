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
from ..errors.batch_get_channel_error import BatchGetChannelErrorBody, batch_get_channel_error_mapper
from ..models.batch_get_channel_request import BatchGetChannelRequest, BatchGetChannelRequestDict
from ..models.batch_get_channel_response import BatchGetChannelResponse
from ..server.server import Server


class Batchgetchannel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BatchgetchannelWithRawResponse(client, server, auth)

    def batch_get_channel(
        self,
        *,
        body: BatchGetChannelRequest | BatchGetChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetChannelResponse:
        """Performs GetChannel on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailable ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ServiceUnavailable | RawError``."""
        return unwrap(self._with_raw_response.batch_get_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> BatchgetchannelWithRawResponse:
        return self._with_raw_response


class AsyncBatchgetchannel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBatchgetchannelWithRawResponse(client, server, auth)

    async def batch_get_channel(
        self,
        *,
        body: BatchGetChannelRequest | BatchGetChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetChannelResponse:
        """Performs GetChannel on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailable ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ServiceUnavailable | RawError``."""
        return unwrap(await self._with_raw_response.batch_get_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBatchgetchannelWithRawResponse:
        return self._with_raw_response


class BatchgetchannelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_channel(
        self,
        *,
        body: BatchGetChannelRequest | BatchGetChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetChannelResponse, BatchGetChannelErrorBody]:
        """Performs GetChannel on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/BatchGetChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetChannelRequest | BatchGetChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetChannelResponse],
            error_mapper=batch_get_channel_error_mapper,
            request_options=request_options,
        )


class AsyncBatchgetchannelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_channel(
        self,
        *,
        body: BatchGetChannelRequest | BatchGetChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetChannelResponse, BatchGetChannelErrorBody]:
        """Performs GetChannel on multiple ARNs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/BatchGetChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetChannelRequest | BatchGetChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetChannelResponse],
            error_mapper=batch_get_channel_error_mapper,
            request_options=request_options,
        )
