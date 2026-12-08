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
from ..errors.get_stream_session_error import GetStreamSessionErrorBody, get_stream_session_error_mapper
from ..models.get_stream_session_request import GetStreamSessionRequest, GetStreamSessionRequestDict
from ..models.get_stream_session_response import GetStreamSessionResponse
from ..server.server import Server


class Getstreamsession:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetstreamsessionWithRawResponse(client, server, auth)

    def get_stream_session(
        self,
        *,
        body: GetStreamSessionRequest | GetStreamSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStreamSessionResponse:
        """Gets metadata on a specified stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_stream_session(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GetstreamsessionWithRawResponse:
        return self._with_raw_response


class AsyncGetstreamsession:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetstreamsessionWithRawResponse(client, server, auth)

    async def get_stream_session(
        self,
        *,
        body: GetStreamSessionRequest | GetStreamSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStreamSessionResponse:
        """Gets metadata on a specified stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_stream_session(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetstreamsessionWithRawResponse:
        return self._with_raw_response


class GetstreamsessionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_stream_session(
        self,
        *,
        body: GetStreamSessionRequest | GetStreamSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamSessionResponse, GetStreamSessionErrorBody]:
        """Gets metadata on a specified stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetStreamSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStreamSessionRequest | GetStreamSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamSessionResponse],
            error_mapper=get_stream_session_error_mapper,
            request_options=request_options,
        )


class AsyncGetstreamsessionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_stream_session(
        self,
        *,
        body: GetStreamSessionRequest | GetStreamSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamSessionResponse, GetStreamSessionErrorBody]:
        """Gets metadata on a specified stream.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetStreamSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStreamSessionRequest | GetStreamSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamSessionResponse],
            error_mapper=get_stream_session_error_mapper,
            request_options=request_options,
        )
