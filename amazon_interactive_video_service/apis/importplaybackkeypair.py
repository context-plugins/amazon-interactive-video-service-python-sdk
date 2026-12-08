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
from ..errors.import_playback_key_pair_error import (
    ImportPlaybackKeyPairErrorBody,
    import_playback_key_pair_error_mapper,
)
from ..models.import_playback_key_pair_request import ImportPlaybackKeyPairRequest, ImportPlaybackKeyPairRequestDict
from ..models.import_playback_key_pair_response import ImportPlaybackKeyPairResponse
from ..server.server import Server


class Importplaybackkeypair:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImportplaybackkeypairWithRawResponse(client, server, auth)

    def import_playback_key_pair(
        self,
        *,
        body: ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportPlaybackKeyPairResponse:
        """Imports the public portion of a new key pair and returns its arn and fingerprint. The privateKey can then be
        used to generate viewer authorization tokens, to grant viewers access to private channels. For more information,
        see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.import_playback_key_pair(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImportplaybackkeypairWithRawResponse:
        return self._with_raw_response


class AsyncImportplaybackkeypair:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImportplaybackkeypairWithRawResponse(client, server, auth)

    async def import_playback_key_pair(
        self,
        *,
        body: ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportPlaybackKeyPairResponse:
        """Imports the public portion of a new key pair and returns its arn and fingerprint. The privateKey can then be
        used to generate viewer authorization tokens, to grant viewers access to private channels. For more information,
        see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.import_playback_key_pair(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncImportplaybackkeypairWithRawResponse:
        return self._with_raw_response


class ImportplaybackkeypairWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def import_playback_key_pair(
        self,
        *,
        body: ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportPlaybackKeyPairResponse, ImportPlaybackKeyPairErrorBody]:
        """Imports the public portion of a new key pair and returns its arn and fingerprint. The privateKey can then be
        used to generate viewer authorization tokens, to grant viewers access to private channels. For more information,
        see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ImportPlaybackKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ImportPlaybackKeyPairResponse],
            error_mapper=import_playback_key_pair_error_mapper,
            request_options=request_options,
        )


class AsyncImportplaybackkeypairWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def import_playback_key_pair(
        self,
        *,
        body: ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportPlaybackKeyPairResponse, ImportPlaybackKeyPairErrorBody]:
        """Imports the public portion of a new key pair and returns its arn and fingerprint. The privateKey can then be
        used to generate viewer authorization tokens, to grant viewers access to private channels. For more information,
        see Setting Up Private Channels in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ImportPlaybackKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ImportPlaybackKeyPairResponse],
            error_mapper=import_playback_key_pair_error_mapper,
            request_options=request_options,
        )
