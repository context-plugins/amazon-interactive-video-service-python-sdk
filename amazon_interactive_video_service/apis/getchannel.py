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
from ..errors.get_channel_error import GetChannelErrorBody, get_channel_error_mapper
from ..models.get_channel_request import GetChannelRequest, GetChannelRequestDict
from ..models.get_channel_response import GetChannelResponse
from ..server.server import Server


class Getchannel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetchannelWithRawResponse(client, server, auth)

    def get_channel(
        self,
        *,
        body: GetChannelRequest | GetChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetChannelResponse:
        """Gets the channel configuration for the specified channel ARN. See also BatchGetChannel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GetchannelWithRawResponse:
        return self._with_raw_response


class AsyncGetchannel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetchannelWithRawResponse(client, server, auth)

    async def get_channel(
        self,
        *,
        body: GetChannelRequest | GetChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetChannelResponse:
        """Gets the channel configuration for the specified channel ARN. See also BatchGetChannel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetchannelWithRawResponse:
        return self._with_raw_response


class GetchannelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_channel(
        self,
        *,
        body: GetChannelRequest | GetChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetChannelResponse, GetChannelErrorBody]:
        """Gets the channel configuration for the specified channel ARN. See also BatchGetChannel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetChannelRequest | GetChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetChannelResponse],
            error_mapper=get_channel_error_mapper,
            request_options=request_options,
        )


class AsyncGetchannelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_channel(
        self,
        *,
        body: GetChannelRequest | GetChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetChannelResponse, GetChannelErrorBody]:
        """Gets the channel configuration for the specified channel ARN. See also BatchGetChannel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetChannelRequest | GetChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetChannelResponse],
            error_mapper=get_channel_error_mapper,
            request_options=request_options,
        )
