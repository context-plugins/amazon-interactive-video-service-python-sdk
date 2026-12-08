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
from ..errors.create_recording_configuration_error import (
    CreateRecordingConfigurationErrorBody,
    create_recording_configuration_error_mapper,
)
from ..models.create_recording_configuration_request import (
    CreateRecordingConfigurationRequest,
    CreateRecordingConfigurationRequestDict,
)
from ..models.create_recording_configuration_response import CreateRecordingConfigurationResponse
from ..server.server import Server


class Createrecordingconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreaterecordingconfigurationWithRawResponse(client, server, auth)

    def create_recording_configuration(
        self,
        *,
        body: CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRecordingConfigurationResponse:
        """Creates a new recording configuration, used to enable recording to Amazon S3. Known issue: In the us-east-1
        region, if you use the Amazon Web Services CLI to create a recording configuration, it returns success even if
        the S3 bucket is in a different region. In this case, the state of the recording configuration is CREATE_FAILED
        (instead of ACTIVE). (In other regions, the CLI correctly returns failure if the bucket is in a different
        region.) Workaround: Ensure that your S3 bucket is in the same region as the recording configuration. If you
        create a recording configuration in a different region as your S3 bucket, delete that recording configuration
        and create a new one with an S3 bucket from the correct region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_recording_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CreaterecordingconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncCreaterecordingconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreaterecordingconfigurationWithRawResponse(client, server, auth)

    async def create_recording_configuration(
        self,
        *,
        body: CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRecordingConfigurationResponse:
        """Creates a new recording configuration, used to enable recording to Amazon S3. Known issue: In the us-east-1
        region, if you use the Amazon Web Services CLI to create a recording configuration, it returns success even if
        the S3 bucket is in a different region. In this case, the state of the recording configuration is CREATE_FAILED
        (instead of ACTIVE). (In other regions, the CLI correctly returns failure if the bucket is in a different
        region.) Workaround: Ensure that your S3 bucket is in the same region as the recording configuration. If you
        create a recording configuration in a different region as your S3 bucket, delete that recording configuration
        and create a new one with an S3 bucket from the correct region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_recording_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCreaterecordingconfigurationWithRawResponse:
        return self._with_raw_response


class CreaterecordingconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_recording_configuration(
        self,
        *,
        body: CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecordingConfigurationResponse, CreateRecordingConfigurationErrorBody]:
        """Creates a new recording configuration, used to enable recording to Amazon S3. Known issue: In the us-east-1
        region, if you use the Amazon Web Services CLI to create a recording configuration, it returns success even if
        the S3 bucket is in a different region. In this case, the state of the recording configuration is CREATE_FAILED
        (instead of ACTIVE). (In other regions, the CLI correctly returns failure if the bucket is in a different
        region.) Workaround: Ensure that your S3 bucket is in the same region as the recording configuration. If you
        create a recording configuration in a different region as your S3 bucket, delete that recording configuration
        and create a new one with an S3 bucket from the correct region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateRecordingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRecordingConfigurationResponse],
            error_mapper=create_recording_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncCreaterecordingconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_recording_configuration(
        self,
        *,
        body: CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRecordingConfigurationResponse, CreateRecordingConfigurationErrorBody]:
        """Creates a new recording configuration, used to enable recording to Amazon S3. Known issue: In the us-east-1
        region, if you use the Amazon Web Services CLI to create a recording configuration, it returns success even if
        the S3 bucket is in a different region. In this case, the state of the recording configuration is CREATE_FAILED
        (instead of ACTIVE). (In other regions, the CLI correctly returns failure if the bucket is in a different
        region.) Workaround: Ensure that your S3 bucket is in the same region as the recording configuration. If you
        create a recording configuration in a different region as your S3 bucket, delete that recording configuration
        and create a new one with an S3 bucket from the correct region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateRecordingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRecordingConfigurationResponse],
            error_mapper=create_recording_configuration_error_mapper,
            request_options=request_options,
        )
