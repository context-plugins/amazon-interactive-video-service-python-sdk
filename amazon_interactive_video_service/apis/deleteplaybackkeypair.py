from __future__ import annotations

from typing import Any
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
from ..errors.delete_playback_key_pair_error import (
    DeletePlaybackKeyPairErrorBody,
    delete_playback_key_pair_error_mapper,
)
from ..models.delete_playback_key_pair_request import DeletePlaybackKeyPairRequest, DeletePlaybackKeyPairRequestDict
from ..server.server import Server


class Deleteplaybackkeypair:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteplaybackkeypairWithRawResponse(client, server, auth)

    def delete_playback_key_pair(
        self,
        *,
        body: DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specified authorization key pair. This invalidates future viewer tokens generated using the key
        pair’s privateKey. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.delete_playback_key_pair(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DeleteplaybackkeypairWithRawResponse:
        return self._with_raw_response


class AsyncDeleteplaybackkeypair:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteplaybackkeypairWithRawResponse(client, server, auth)

    async def delete_playback_key_pair(
        self,
        *,
        body: DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specified authorization key pair. This invalidates future viewer tokens generated using the key
        pair’s privateKey. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_playback_key_pair(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeleteplaybackkeypairWithRawResponse:
        return self._with_raw_response


class DeleteplaybackkeypairWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_playback_key_pair(
        self,
        *,
        body: DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePlaybackKeyPairErrorBody]:
        """Deletes a specified authorization key pair. This invalidates future viewer tokens generated using the key
        pair’s privateKey. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeletePlaybackKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_playback_key_pair_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteplaybackkeypairWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_playback_key_pair(
        self,
        *,
        body: DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePlaybackKeyPairErrorBody]:
        """Deletes a specified authorization key pair. This invalidates future viewer tokens generated using the key
        pair’s privateKey. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeletePlaybackKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_playback_key_pair_error_mapper,
            request_options=request_options,
        )
