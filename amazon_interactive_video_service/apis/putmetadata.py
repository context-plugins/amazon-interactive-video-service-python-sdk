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
from ..errors.put_metadata_error import PutMetadataErrorBody, put_metadata_error_mapper
from ..models.put_metadata_request import PutMetadataRequest, PutMetadataRequestDict
from ..server.server import Server


class Putmetadata:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PutmetadataWithRawResponse(client, server, auth)

    def put_metadata(
        self,
        *,
        body: PutMetadataRequest | PutMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Inserts metadata into the active stream of the specified channel. At most 5 requests per second per channel
        are allowed, each with a maximum 1 KB payload. (If 5 TPS is not sufficient for your needs, we recommend batching
        your data into a single PutMetadata call.) At most 155 requests per second per account are allowed. Also see
        Embedding Metadata within a Video Stream in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ChannelNotBroadcasting
                | ThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.put_metadata(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PutmetadataWithRawResponse:
        return self._with_raw_response


class AsyncPutmetadata:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPutmetadataWithRawResponse(client, server, auth)

    async def put_metadata(
        self,
        *,
        body: PutMetadataRequest | PutMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Inserts metadata into the active stream of the specified channel. At most 5 requests per second per channel
        are allowed, each with a maximum 1 KB payload. (If 5 TPS is not sufficient for your needs, we recommend batching
        your data into a single PutMetadata call.) At most 155 requests per second per account are allowed. Also see
        Embedding Metadata within a Video Stream in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ChannelNotBroadcasting
                | ThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.put_metadata(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPutmetadataWithRawResponse:
        return self._with_raw_response


class PutmetadataWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_metadata(
        self,
        *,
        body: PutMetadataRequest | PutMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PutMetadataErrorBody]:
        """Inserts metadata into the active stream of the specified channel. At most 5 requests per second per channel
        are allowed, each with a maximum 1 KB payload. (If 5 TPS is not sufficient for your needs, we recommend batching
        your data into a single PutMetadata call.) At most 155 requests per second per account are allowed. Also see
        Embedding Metadata within a Video Stream in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PutMetadata"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutMetadataRequest | PutMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=put_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncPutmetadataWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_metadata(
        self,
        *,
        body: PutMetadataRequest | PutMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PutMetadataErrorBody]:
        """Inserts metadata into the active stream of the specified channel. At most 5 requests per second per channel
        are allowed, each with a maximum 1 KB payload. (If 5 TPS is not sufficient for your needs, we recommend batching
        your data into a single PutMetadata call.) At most 155 requests per second per account are allowed. Also see
        Embedding Metadata within a Video Stream in the Amazon IVS User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/PutMetadata"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutMetadataRequest | PutMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=put_metadata_error_mapper,
            request_options=request_options,
        )
