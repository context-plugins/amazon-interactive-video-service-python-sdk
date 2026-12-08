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
from ..errors.list_playback_key_pairs_error import ListPlaybackKeyPairsErrorBody, list_playback_key_pairs_error_mapper
from ..models.list_playback_key_pairs_request import ListPlaybackKeyPairsRequest, ListPlaybackKeyPairsRequestDict
from ..models.list_playback_key_pairs_response import ListPlaybackKeyPairsResponse
from ..server.server import Server


class Listplaybackkeypairs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListplaybackkeypairsWithRawResponse(client, server, auth)

    def list_playback_key_pairs(
        self,
        *,
        body: ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPlaybackKeyPairsResponse:
        """Gets summary information about playback key pairs. For more information, see Setting Up Private Channels in
        the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_playback_key_pairs(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListplaybackkeypairsWithRawResponse:
        return self._with_raw_response


class AsyncListplaybackkeypairs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListplaybackkeypairsWithRawResponse(client, server, auth)

    async def list_playback_key_pairs(
        self,
        *,
        body: ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPlaybackKeyPairsResponse:
        """Gets summary information about playback key pairs. For more information, see Setting Up Private Channels in
        the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.list_playback_key_pairs(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListplaybackkeypairsWithRawResponse:
        return self._with_raw_response


class ListplaybackkeypairsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_playback_key_pairs(
        self,
        *,
        body: ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPlaybackKeyPairsResponse, ListPlaybackKeyPairsErrorBody]:
        """Gets summary information about playback key pairs. For more information, see Setting Up Private Channels in
        the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListPlaybackKeyPairs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPlaybackKeyPairsResponse],
            error_mapper=list_playback_key_pairs_error_mapper,
            request_options=request_options,
        )


class AsyncListplaybackkeypairsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_playback_key_pairs(
        self,
        *,
        body: ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPlaybackKeyPairsResponse, ListPlaybackKeyPairsErrorBody]:
        """Gets summary information about playback key pairs. For more information, see Setting Up Private Channels in
        the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListPlaybackKeyPairs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPlaybackKeyPairsResponse],
            error_mapper=list_playback_key_pairs_error_mapper,
            request_options=request_options,
        )
