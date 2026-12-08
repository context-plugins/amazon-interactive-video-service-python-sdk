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
from ..errors.get_stream_error import GetStreamErrorBody, get_stream_error_mapper
from ..models.get_stream_request import GetStreamRequest, GetStreamRequestDict
from ..models.get_stream_response import GetStreamResponse
from ..server.server import Server


class Getstream:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetstreamWithRawResponse(client, server, auth)

    def get_stream(
        self,
        *,
        body: GetStreamRequest | GetStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStreamResponse:
        """Gets information about the active (live) stream on a specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ChannelNotBroadcasting | RawError``."""
        return unwrap(self._with_raw_response.get_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GetstreamWithRawResponse:
        return self._with_raw_response


class AsyncGetstream:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetstreamWithRawResponse(client, server, auth)

    async def get_stream(
        self,
        *,
        body: GetStreamRequest | GetStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStreamResponse:
        """Gets information about the active (live) stream on a specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ChannelNotBroadcasting | RawError``."""
        return unwrap(await self._with_raw_response.get_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetstreamWithRawResponse:
        return self._with_raw_response


class GetstreamWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_stream(
        self,
        *,
        body: GetStreamRequest | GetStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamResponse, GetStreamErrorBody]:
        """Gets information about the active (live) stream on a specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStreamRequest | GetStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamResponse],
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )


class AsyncGetstreamWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_stream(
        self,
        *,
        body: GetStreamRequest | GetStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamResponse, GetStreamErrorBody]:
        """Gets information about the active (live) stream on a specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStreamRequest | GetStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamResponse],
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )
