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
from ..errors.batch_start_viewer_session_revocation_error import (
    BatchStartViewerSessionRevocationErrorBody,
    batch_start_viewer_session_revocation_error_mapper,
)
from ..models.batch_start_viewer_session_revocation_request import (
    BatchStartViewerSessionRevocationRequest,
    BatchStartViewerSessionRevocationRequestDict,
)
from ..models.batch_start_viewer_session_revocation_response import BatchStartViewerSessionRevocationResponse
from ..server.server import Server


class Batchstartviewersessionrevocation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BatchstartviewersessionrevocationWithRawResponse(client, server, auth)

    def batch_start_viewer_session_revocation(
        self,
        *,
        body: BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchStartViewerSessionRevocationResponse:
        """Performs StartViewerSessionRevocation on multiple channel ARN and viewer ID pairs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_start_viewer_session_revocation(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> BatchstartviewersessionrevocationWithRawResponse:
        return self._with_raw_response


class AsyncBatchstartviewersessionrevocation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBatchstartviewersessionrevocationWithRawResponse(client, server, auth)

    async def batch_start_viewer_session_revocation(
        self,
        *,
        body: BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchStartViewerSessionRevocationResponse:
        """Performs StartViewerSessionRevocation on multiple channel ARN and viewer ID pairs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_start_viewer_session_revocation(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBatchstartviewersessionrevocationWithRawResponse:
        return self._with_raw_response


class BatchstartviewersessionrevocationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_start_viewer_session_revocation(
        self,
        *,
        body: BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchStartViewerSessionRevocationResponse, BatchStartViewerSessionRevocationErrorBody]:
        """Performs StartViewerSessionRevocation on multiple channel ARN and viewer ID pairs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/BatchStartViewerSessionRevocation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchStartViewerSessionRevocationResponse],
            error_mapper=batch_start_viewer_session_revocation_error_mapper,
            request_options=request_options,
        )


class AsyncBatchstartviewersessionrevocationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def batch_start_viewer_session_revocation(
        self,
        *,
        body: BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchStartViewerSessionRevocationResponse, BatchStartViewerSessionRevocationErrorBody]:
        """Performs StartViewerSessionRevocation on multiple channel ARN and viewer ID pairs simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/BatchStartViewerSessionRevocation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchStartViewerSessionRevocationResponse],
            error_mapper=batch_start_viewer_session_revocation_error_mapper,
            request_options=request_options,
        )
