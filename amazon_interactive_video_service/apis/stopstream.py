from __future__ import annotations

from typing import Any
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
from ..errors.stop_stream_error import StopStreamErrorBody, stop_stream_error_mapper
from ..models.stop_stream_request import StopStreamRequest, StopStreamRequestDict
from ..server.server import Server


class Stopstream:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StopstreamWithRawResponse(client, server, auth)

    def stop_stream(
        self,
        *,
        body: StopStreamRequest | StopStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects the incoming RTMPS stream for the specified channel. Can be used in conjunction with
        DeleteStreamKey to prevent further streaming to a channel. Many streaming client-software libraries
        automatically reconnect a dropped RTMPS session, so to stop the stream permanently, you may want to first revoke
        the streamKey attached to the channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException StreamUnavailable
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ChannelNotBroadcasting
                | StreamUnavailable | RawError``."""
        return unwrap(self._with_raw_response.stop_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> StopstreamWithRawResponse:
        return self._with_raw_response


class AsyncStopstream:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStopstreamWithRawResponse(client, server, auth)

    async def stop_stream(
        self,
        *,
        body: StopStreamRequest | StopStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects the incoming RTMPS stream for the specified channel. Can be used in conjunction with
        DeleteStreamKey to prevent further streaming to a channel. Many streaming client-software libraries
        automatically reconnect a dropped RTMPS session, so to stop the stream permanently, you may want to first revoke
        the streamKey attached to the channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException StreamUnavailable
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ChannelNotBroadcasting
                | StreamUnavailable | RawError``."""
        return unwrap(await self._with_raw_response.stop_stream(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStopstreamWithRawResponse:
        return self._with_raw_response


class StopstreamWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def stop_stream(
        self,
        *,
        body: StopStreamRequest | StopStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopStreamErrorBody]:
        """Disconnects the incoming RTMPS stream for the specified channel. Can be used in conjunction with
        DeleteStreamKey to prevent further streaming to a channel. Many streaming client-software libraries
        automatically reconnect a dropped RTMPS session, so to stop the stream permanently, you may want to first revoke
        the streamKey attached to the channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StopStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopStreamRequest | StopStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_stream_error_mapper,
            request_options=request_options,
        )


class AsyncStopstreamWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def stop_stream(
        self,
        *,
        body: StopStreamRequest | StopStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopStreamErrorBody]:
        """Disconnects the incoming RTMPS stream for the specified channel. Can be used in conjunction with
        DeleteStreamKey to prevent further streaming to a channel. Many streaming client-software libraries
        automatically reconnect a dropped RTMPS session, so to stop the stream permanently, you may want to first revoke
        the streamKey attached to the channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StopStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopStreamRequest | StopStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_stream_error_mapper,
            request_options=request_options,
        )
