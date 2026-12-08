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
from ..errors.start_viewer_session_revocation_error import (
    StartViewerSessionRevocationErrorBody,
    start_viewer_session_revocation_error_mapper,
)
from ..models.start_viewer_session_revocation_request import (
    StartViewerSessionRevocationRequest,
    StartViewerSessionRevocationRequestDict,
)
from ..server.server import Server


class Startviewersessionrevocation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StartviewersessionrevocationWithRawResponse(client, server, auth)

    def start_viewer_session_revocation(
        self,
        *,
        body: StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts the process of revoking the viewer session associated with a specified channel ARN and viewer ID.
        Optionally, you can provide a version to revoke viewer sessions less than and including that version. For
        instructions on associating a viewer ID with a viewer session, see Setting Up Private Channels.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_viewer_session_revocation(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StartviewersessionrevocationWithRawResponse:
        return self._with_raw_response


class AsyncStartviewersessionrevocation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStartviewersessionrevocationWithRawResponse(client, server, auth)

    async def start_viewer_session_revocation(
        self,
        *,
        body: StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts the process of revoking the viewer session associated with a specified channel ARN and viewer ID.
        Optionally, you can provide a version to revoke viewer sessions less than and including that version. For
        instructions on associating a viewer ID with a viewer session, see Setting Up Private Channels.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_viewer_session_revocation(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStartviewersessionrevocationWithRawResponse:
        return self._with_raw_response


class StartviewersessionrevocationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def start_viewer_session_revocation(
        self,
        *,
        body: StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartViewerSessionRevocationErrorBody]:
        """Starts the process of revoking the viewer session associated with a specified channel ARN and viewer ID.
        Optionally, you can provide a version to revoke viewer sessions less than and including that version. For
        instructions on associating a viewer ID with a viewer session, see Setting Up Private Channels.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartViewerSessionRevocation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_viewer_session_revocation_error_mapper,
            request_options=request_options,
        )


class AsyncStartviewersessionrevocationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def start_viewer_session_revocation(
        self,
        *,
        body: StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartViewerSessionRevocationErrorBody]:
        """Starts the process of revoking the viewer session associated with a specified channel ARN and viewer ID.
        Optionally, you can provide a version to revoke viewer sessions less than and including that version. For
        instructions on associating a viewer ID with a viewer session, see Setting Up Private Channels.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/StartViewerSessionRevocation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_viewer_session_revocation_error_mapper,
            request_options=request_options,
        )
