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
from ..errors.get_stream_key_error import GetStreamKeyErrorBody, get_stream_key_error_mapper
from ..models.get_stream_key_request import GetStreamKeyRequest, GetStreamKeyRequestDict
from ..models.get_stream_key_response import GetStreamKeyResponse
from ..server.server import Server


class Getstreamkey:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetstreamkeyWithRawResponse(client, server, auth)

    def get_stream_key(
        self,
        *,
        body: GetStreamKeyRequest | GetStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStreamKeyResponse:
        """Gets stream-key information for a specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GetstreamkeyWithRawResponse:
        return self._with_raw_response


class AsyncGetstreamkey:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetstreamkeyWithRawResponse(client, server, auth)

    async def get_stream_key(
        self,
        *,
        body: GetStreamKeyRequest | GetStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStreamKeyResponse:
        """Gets stream-key information for a specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_stream_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetstreamkeyWithRawResponse:
        return self._with_raw_response


class GetstreamkeyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_stream_key(
        self,
        *,
        body: GetStreamKeyRequest | GetStreamKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamKeyResponse, GetStreamKeyErrorBody]:
        """Gets stream-key information for a specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStreamKeyRequest | GetStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamKeyResponse],
            error_mapper=get_stream_key_error_mapper,
            request_options=request_options,
        )


class AsyncGetstreamkeyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_stream_key(
        self,
        *,
        body: GetStreamKeyRequest | GetStreamKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamKeyResponse, GetStreamKeyErrorBody]:
        """Gets stream-key information for a specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetStreamKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStreamKeyRequest | GetStreamKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamKeyResponse],
            error_mapper=get_stream_key_error_mapper,
            request_options=request_options,
        )
