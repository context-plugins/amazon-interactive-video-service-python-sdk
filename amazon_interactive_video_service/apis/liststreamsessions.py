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
from ..errors.list_stream_sessions_error import ListStreamSessionsErrorBody, list_stream_sessions_error_mapper
from ..models.list_stream_sessions_request import ListStreamSessionsRequest, ListStreamSessionsRequestDict
from ..models.list_stream_sessions_response import ListStreamSessionsResponse
from ..server.server import Server


class Liststreamsessions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListstreamsessionsWithRawResponse(client, server, auth)

    def list_stream_sessions(
        self,
        *,
        body: ListStreamSessionsRequest | ListStreamSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamSessionsResponse:
        """Gets a summary of current and previous streams for a specified channel in your account, in the AWS region
        where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.list_stream_sessions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListstreamsessionsWithRawResponse:
        return self._with_raw_response


class AsyncListstreamsessions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListstreamsessionsWithRawResponse(client, server, auth)

    async def list_stream_sessions(
        self,
        *,
        body: ListStreamSessionsRequest | ListStreamSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamSessionsResponse:
        """Gets a summary of current and previous streams for a specified channel in your account, in the AWS region
        where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.list_stream_sessions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListstreamsessionsWithRawResponse:
        return self._with_raw_response


class ListstreamsessionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_stream_sessions(
        self,
        *,
        body: ListStreamSessionsRequest | ListStreamSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamSessionsResponse, ListStreamSessionsErrorBody]:
        """Gets a summary of current and previous streams for a specified channel in your account, in the AWS region
        where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListStreamSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamSessionsRequest | ListStreamSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamSessionsResponse],
            error_mapper=list_stream_sessions_error_mapper,
            request_options=request_options,
        )


class AsyncListstreamsessionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_stream_sessions(
        self,
        *,
        body: ListStreamSessionsRequest | ListStreamSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamSessionsResponse, ListStreamSessionsErrorBody]:
        """Gets a summary of current and previous streams for a specified channel in your account, in the AWS region
        where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListStreamSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStreamSessionsRequest | ListStreamSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamSessionsResponse],
            error_mapper=list_stream_sessions_error_mapper,
            request_options=request_options,
        )
