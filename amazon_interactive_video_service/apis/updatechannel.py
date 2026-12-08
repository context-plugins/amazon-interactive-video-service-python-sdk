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
from ..errors.update_channel_error import UpdateChannelErrorBody, update_channel_error_mapper
from ..models.update_channel_request import UpdateChannelRequest, UpdateChannelRequestDict
from ..models.update_channel_response import UpdateChannelResponse
from ..server.server import Server


class Updatechannel:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdatechannelWithRawResponse(client, server, auth)

    def update_channel(
        self,
        *,
        body: UpdateChannelRequest | UpdateChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateChannelResponse:
        """Updates a channel's configuration. Live channels cannot be updated. You must stop the ongoing stream, update
        the channel, and restart the stream for the changes to take effect.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.update_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdatechannelWithRawResponse:
        return self._with_raw_response


class AsyncUpdatechannel:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdatechannelWithRawResponse(client, server, auth)

    async def update_channel(
        self,
        *,
        body: UpdateChannelRequest | UpdateChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateChannelResponse:
        """Updates a channel's configuration. Live channels cannot be updated. You must stop the ongoing stream, update
        the channel, and restart the stream for the changes to take effect.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.update_channel(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdatechannelWithRawResponse:
        return self._with_raw_response


class UpdatechannelWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_channel(
        self,
        *,
        body: UpdateChannelRequest | UpdateChannelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateChannelResponse, UpdateChannelErrorBody]:
        """Updates a channel's configuration. Live channels cannot be updated. You must stop the ongoing stream, update
        the channel, and restart the stream for the changes to take effect.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateChannelRequest | UpdateChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateChannelResponse],
            error_mapper=update_channel_error_mapper,
            request_options=request_options,
        )


class AsyncUpdatechannelWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_channel(
        self,
        *,
        body: UpdateChannelRequest | UpdateChannelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateChannelResponse, UpdateChannelErrorBody]:
        """Updates a channel's configuration. Live channels cannot be updated. You must stop the ongoing stream, update
        the channel, and restart the stream for the changes to take effect.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateChannel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateChannelRequest | UpdateChannelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateChannelResponse],
            error_mapper=update_channel_error_mapper,
            request_options=request_options,
        )
