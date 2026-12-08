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
from ..errors.list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from ..models.list_streams_request import ListStreamsRequest, ListStreamsRequestDict
from ..models.list_streams_response import ListStreamsResponse
from ..server.server import Server


class Liststreams:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListstreamsWithRawResponse(client, server, auth)

    def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamsResponse:
        """Gets summary information about live streams in your account, in the Amazon Web Services region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_streams(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListstreamsWithRawResponse:
        return self._with_raw_response


class AsyncListstreams:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListstreamsWithRawResponse(client, server, auth)

    async def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamsResponse:
        """Gets summary information about live streams in your account, in the Amazon Web Services region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.list_streams(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListstreamsWithRawResponse:
        return self._with_raw_response


class ListstreamsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsResponse, ListStreamsErrorBody]:
        """Gets summary information about live streams in your account, in the Amazon Web Services region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListStreams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamsRequest | ListStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamsResponse],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )


class AsyncListstreamsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_streams(
        self,
        *,
        body: ListStreamsRequest | ListStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsResponse, ListStreamsErrorBody]:
        """Gets summary information about live streams in your account, in the Amazon Web Services region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListStreams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamsRequest | ListStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamsResponse],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )
