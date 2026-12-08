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
from ..errors.list_stream_keys_error import ListStreamKeysErrorBody, list_stream_keys_error_mapper
from ..models.list_stream_keys_request import ListStreamKeysRequest, ListStreamKeysRequestDict
from ..models.list_stream_keys_response import ListStreamKeysResponse
from ..server.server import Server


class Liststreamkeys:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListstreamkeysWithRawResponse(client, server, auth)

    def list_stream_keys(
        self,
        *,
        body: ListStreamKeysRequest | ListStreamKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamKeysResponse:
        """Gets summary information about stream keys for the specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.list_stream_keys(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListstreamkeysWithRawResponse:
        return self._with_raw_response


class AsyncListstreamkeys:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListstreamkeysWithRawResponse(client, server, auth)

    async def list_stream_keys(
        self,
        *,
        body: ListStreamKeysRequest | ListStreamKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamKeysResponse:
        """Gets summary information about stream keys for the specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.list_stream_keys(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListstreamkeysWithRawResponse:
        return self._with_raw_response


class ListstreamkeysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_stream_keys(
        self,
        *,
        body: ListStreamKeysRequest | ListStreamKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamKeysResponse, ListStreamKeysErrorBody]:
        """Gets summary information about stream keys for the specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListStreamKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamKeysRequest | ListStreamKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamKeysResponse],
            error_mapper=list_stream_keys_error_mapper,
            request_options=request_options,
        )


class AsyncListstreamkeysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_stream_keys(
        self,
        *,
        body: ListStreamKeysRequest | ListStreamKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamKeysResponse, ListStreamKeysErrorBody]:
        """Gets summary information about stream keys for the specified channel.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListStreamKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamKeysRequest | ListStreamKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamKeysResponse],
            error_mapper=list_stream_keys_error_mapper,
            request_options=request_options,
        )
