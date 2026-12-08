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
from ..errors.create_channel_error import CreateChannelErrorBody, create_channel_error_mapper
from ..models.create_channel_request import CreateChannelRequest, CreateChannelRequestDict
from ..models.create_channel_response import CreateChannelResponse
from ..server.server import Server


class Createchannel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreatechannelWithRawResponse(client, server, auth)

    def create_channel(
        self,
        *,
        body: CreateChannelRequest | CreateChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateChannelResponse:
        """Creates a new channel and an associated stream key to start streaming.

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
        return unwrap(self._with_raw_response.create_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreatechannelWithRawResponse:
        return self._with_raw_response


class AsyncCreatechannel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreatechannelWithRawResponse(client, server, auth)

    async def create_channel(
        self,
        *,
        body: CreateChannelRequest | CreateChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateChannelResponse:
        """Creates a new channel and an associated stream key to start streaming.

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
        return unwrap(await self._with_raw_response.create_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreatechannelWithRawResponse:
        return self._with_raw_response


class CreatechannelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_channel(
        self,
        *,
        body: CreateChannelRequest | CreateChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateChannelResponse, CreateChannelErrorBody]:
        """Creates a new channel and an associated stream key to start streaming.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateChannelRequest | CreateChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateChannelResponse],
            error_mapper=create_channel_error_mapper,
            request_options=request_options,
        )


class AsyncCreatechannelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_channel(
        self,
        *,
        body: CreateChannelRequest | CreateChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateChannelResponse, CreateChannelErrorBody]:
        """Creates a new channel and an associated stream key to start streaming.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateChannelRequest | CreateChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateChannelResponse],
            error_mapper=create_channel_error_mapper,
            request_options=request_options,
        )
