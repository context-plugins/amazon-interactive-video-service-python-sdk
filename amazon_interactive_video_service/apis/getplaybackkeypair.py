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
from ..errors.get_playback_key_pair_error import GetPlaybackKeyPairErrorBody, get_playback_key_pair_error_mapper
from ..models.get_playback_key_pair_request import GetPlaybackKeyPairRequest, GetPlaybackKeyPairRequestDict
from ..models.get_playback_key_pair_response import GetPlaybackKeyPairResponse
from ..server.server import Server


class Getplaybackkeypair:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetplaybackkeypairWithRawResponse(client, server, auth)

    def get_playback_key_pair(
        self,
        *,
        body: GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPlaybackKeyPairResponse:
        """Gets a specified playback authorization key pair and returns the arn and fingerprint. The privateKey held by
        the caller can be used to generate viewer authorization tokens, to grant viewers access to private channels. For
        more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_playback_key_pair(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> GetplaybackkeypairWithRawResponse:
        return self._with_raw_response


class AsyncGetplaybackkeypair:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetplaybackkeypairWithRawResponse(client, server, auth)

    async def get_playback_key_pair(
        self,
        *,
        body: GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPlaybackKeyPairResponse:
        """Gets a specified playback authorization key pair and returns the arn and fingerprint. The privateKey held by
        the caller can be used to generate viewer authorization tokens, to grant viewers access to private channels. For
        more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_playback_key_pair(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetplaybackkeypairWithRawResponse:
        return self._with_raw_response


class GetplaybackkeypairWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_playback_key_pair(
        self,
        *,
        body: GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPlaybackKeyPairResponse, GetPlaybackKeyPairErrorBody]:
        """Gets a specified playback authorization key pair and returns the arn and fingerprint. The privateKey held by
        the caller can be used to generate viewer authorization tokens, to grant viewers access to private channels. For
        more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetPlaybackKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPlaybackKeyPairResponse],
            error_mapper=get_playback_key_pair_error_mapper,
            request_options=request_options,
        )


class AsyncGetplaybackkeypairWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_playback_key_pair(
        self,
        *,
        body: GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPlaybackKeyPairResponse, GetPlaybackKeyPairErrorBody]:
        """Gets a specified playback authorization key pair and returns the arn and fingerprint. The privateKey held by
        the caller can be used to generate viewer authorization tokens, to grant viewers access to private channels. For
        more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetPlaybackKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPlaybackKeyPairResponse],
            error_mapper=get_playback_key_pair_error_mapper,
            request_options=request_options,
        )
