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
from ..errors.list_channels_error import ListChannelsErrorBody, list_channels_error_mapper
from ..models.list_channels_request import ListChannelsRequest, ListChannelsRequestDict
from ..models.list_channels_response import ListChannelsResponse
from ..server.server import Server


class Listchannels:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListchannelsWithRawResponse(client, server, auth)

    def list_channels(
        self,
        *,
        body: ListChannelsRequest | ListChannelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListChannelsResponse:
        """Gets summary information about all channels in your account, in the Amazon Web Services region where the API
        request is processed. This list can be filtered to match a specified name or recording-configuration ARN.
        Filters are mutually exclusive and cannot be used together. If you try to use both filters, you will get an
        error (409 ConflictException).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.list_channels(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListchannelsWithRawResponse:
        return self._with_raw_response


class AsyncListchannels:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListchannelsWithRawResponse(client, server, auth)

    async def list_channels(
        self,
        *,
        body: ListChannelsRequest | ListChannelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListChannelsResponse:
        """Gets summary information about all channels in your account, in the Amazon Web Services region where the API
        request is processed. This list can be filtered to match a specified name or recording-configuration ARN.
        Filters are mutually exclusive and cannot be used together. If you try to use both filters, you will get an
        error (409 ConflictException).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.list_channels(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListchannelsWithRawResponse:
        return self._with_raw_response


class ListchannelsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_channels(
        self,
        *,
        body: ListChannelsRequest | ListChannelsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListChannelsResponse, ListChannelsErrorBody]:
        """Gets summary information about all channels in your account, in the Amazon Web Services region where the API
        request is processed. This list can be filtered to match a specified name or recording-configuration ARN.
        Filters are mutually exclusive and cannot be used together. If you try to use both filters, you will get an
        error (409 ConflictException).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListChannels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListChannelsRequest | ListChannelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListChannelsResponse],
            error_mapper=list_channels_error_mapper,
            request_options=request_options,
        )


class AsyncListchannelsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_channels(
        self,
        *,
        body: ListChannelsRequest | ListChannelsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListChannelsResponse, ListChannelsErrorBody]:
        """Gets summary information about all channels in your account, in the Amazon Web Services region where the API
        request is processed. This list can be filtered to match a specified name or recording-configuration ARN.
        Filters are mutually exclusive and cannot be used together. If you try to use both filters, you will get an
        error (409 ConflictException).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListChannels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListChannelsRequest | ListChannelsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListChannelsResponse],
            error_mapper=list_channels_error_mapper,
            request_options=request_options,
        )
