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
from ..errors.create_ad_configuration_error import CreateAdConfigurationErrorBody, create_ad_configuration_error_mapper
from ..errors.create_chat_token_error import CreateChatTokenErrorBody, create_chat_token_error_mapper
from ..errors.create_encoder_configuration_error import (
    CreateEncoderConfigurationErrorBody,
    create_encoder_configuration_error_mapper,
)
from ..errors.create_failover_slate_configuration_error import (
    CreateFailoverSlateConfigurationErrorBody,
    create_failover_slate_configuration_error_mapper,
)
from ..errors.create_ingest_configuration_error import (
    CreateIngestConfigurationErrorBody,
    create_ingest_configuration_error_mapper,
)
from ..errors.create_logging_configuration_error import (
    CreateLoggingConfigurationErrorBody,
    create_logging_configuration_error_mapper,
)
from ..errors.create_participant_token_error import (
    CreateParticipantTokenErrorBody,
    create_participant_token_error_mapper,
)
from ..errors.create_playback_restriction_policy_error import (
    CreatePlaybackRestrictionPolicyErrorBody,
    create_playback_restriction_policy_error_mapper,
)
from ..errors.create_room_error import CreateRoomErrorBody, create_room_error_mapper
from ..errors.create_stage_error import CreateStageErrorBody, create_stage_error_mapper
from ..errors.create_storage_configuration_error import (
    CreateStorageConfigurationErrorBody,
    create_storage_configuration_error_mapper,
)
from ..errors.delete_ad_configuration_error import DeleteAdConfigurationErrorBody, delete_ad_configuration_error_mapper
from ..errors.delete_encoder_configuration_error import (
    DeleteEncoderConfigurationErrorBody,
    delete_encoder_configuration_error_mapper,
)
from ..errors.delete_failover_slate_configuration_error import (
    DeleteFailoverSlateConfigurationErrorBody,
    delete_failover_slate_configuration_error_mapper,
)
from ..errors.delete_ingest_configuration_error import (
    DeleteIngestConfigurationErrorBody,
    delete_ingest_configuration_error_mapper,
)
from ..errors.delete_logging_configuration_error import (
    DeleteLoggingConfigurationErrorBody,
    delete_logging_configuration_error_mapper,
)
from ..errors.delete_message_error import DeleteMessageErrorBody, delete_message_error_mapper
from ..errors.delete_playback_restriction_policy_error import (
    DeletePlaybackRestrictionPolicyErrorBody,
    delete_playback_restriction_policy_error_mapper,
)
from ..errors.delete_public_key_error import DeletePublicKeyErrorBody, delete_public_key_error_mapper
from ..errors.delete_room_error import DeleteRoomErrorBody, delete_room_error_mapper
from ..errors.delete_stage_error import DeleteStageErrorBody, delete_stage_error_mapper
from ..errors.delete_storage_configuration_error import (
    DeleteStorageConfigurationErrorBody,
    delete_storage_configuration_error_mapper,
)
from ..errors.disconnect_participant_error import DisconnectParticipantErrorBody, disconnect_participant_error_mapper
from ..errors.disconnect_user_error import DisconnectUserErrorBody, disconnect_user_error_mapper
from ..errors.get_ad_configuration_error import GetAdConfigurationErrorBody, get_ad_configuration_error_mapper
from ..errors.get_composition_error import GetCompositionErrorBody, get_composition_error_mapper
from ..errors.get_encoder_configuration_error import (
    GetEncoderConfigurationErrorBody,
    get_encoder_configuration_error_mapper,
)
from ..errors.get_failover_slate_configuration_error import (
    GetFailoverSlateConfigurationErrorBody,
    get_failover_slate_configuration_error_mapper,
)
from ..errors.get_ingest_configuration_error import (
    GetIngestConfigurationErrorBody,
    get_ingest_configuration_error_mapper,
)
from ..errors.get_logging_configuration_error import (
    GetLoggingConfigurationErrorBody,
    get_logging_configuration_error_mapper,
)
from ..errors.get_participant_error import GetParticipantErrorBody, get_participant_error_mapper
from ..errors.get_playback_restriction_policy_error import (
    GetPlaybackRestrictionPolicyErrorBody,
    get_playback_restriction_policy_error_mapper,
)
from ..errors.get_public_key_error import GetPublicKeyErrorBody, get_public_key_error_mapper
from ..errors.get_room_error import GetRoomErrorBody, get_room_error_mapper
from ..errors.get_stage_error import GetStageErrorBody, get_stage_error_mapper
from ..errors.get_stage_session_error import GetStageSessionErrorBody, get_stage_session_error_mapper
from ..errors.get_storage_configuration_error import (
    GetStorageConfigurationErrorBody,
    get_storage_configuration_error_mapper,
)
from ..errors.import_public_key_error import ImportPublicKeyErrorBody, import_public_key_error_mapper
from ..errors.insert_ad_break_error import InsertAdBreakErrorBody, insert_ad_break_error_mapper
from ..errors.list_ad_configurations_error import ListAdConfigurationsErrorBody, list_ad_configurations_error_mapper
from ..errors.list_compositions_error import ListCompositionsErrorBody, list_compositions_error_mapper
from ..errors.list_encoder_configurations_error import (
    ListEncoderConfigurationsErrorBody,
    list_encoder_configurations_error_mapper,
)
from ..errors.list_failover_slate_configurations_error import (
    ListFailoverSlateConfigurationsErrorBody,
    list_failover_slate_configurations_error_mapper,
)
from ..errors.list_ingest_configurations_error import (
    ListIngestConfigurationsErrorBody,
    list_ingest_configurations_error_mapper,
)
from ..errors.list_logging_configurations_error import (
    ListLoggingConfigurationsErrorBody,
    list_logging_configurations_error_mapper,
)
from ..errors.list_participant_events_error import ListParticipantEventsErrorBody, list_participant_events_error_mapper
from ..errors.list_participant_replicas_error import (
    ListParticipantReplicasErrorBody,
    list_participant_replicas_error_mapper,
)
from ..errors.list_participants_error import ListParticipantsErrorBody, list_participants_error_mapper
from ..errors.list_playback_restriction_policies_error import (
    ListPlaybackRestrictionPoliciesErrorBody,
    list_playback_restriction_policies_error_mapper,
)
from ..errors.list_public_keys_error import ListPublicKeysErrorBody, list_public_keys_error_mapper
from ..errors.list_rooms_error import ListRoomsErrorBody, list_rooms_error_mapper
from ..errors.list_stage_sessions_error import ListStageSessionsErrorBody, list_stage_sessions_error_mapper
from ..errors.list_stages_error import ListStagesErrorBody, list_stages_error_mapper
from ..errors.list_storage_configurations_error import (
    ListStorageConfigurationsErrorBody,
    list_storage_configurations_error_mapper,
)
from ..errors.revoke_connection_token_error import RevokeConnectionTokenErrorBody, revoke_connection_token_error_mapper
from ..errors.send_event_error import SendEventErrorBody, send_event_error_mapper
from ..errors.start_composition_error import StartCompositionErrorBody, start_composition_error_mapper
from ..errors.start_participant_replication_error import (
    StartParticipantReplicationErrorBody,
    start_participant_replication_error_mapper,
)
from ..errors.stop_composition_error import StopCompositionErrorBody, stop_composition_error_mapper
from ..errors.stop_participant_replication_error import (
    StopParticipantReplicationErrorBody,
    stop_participant_replication_error_mapper,
)
from ..errors.update_ad_configuration_error import UpdateAdConfigurationErrorBody, update_ad_configuration_error_mapper
from ..errors.update_failover_slate_configuration_error import (
    UpdateFailoverSlateConfigurationErrorBody,
    update_failover_slate_configuration_error_mapper,
)
from ..errors.update_ingest_configuration_error import (
    UpdateIngestConfigurationErrorBody,
    update_ingest_configuration_error_mapper,
)
from ..errors.update_logging_configuration_error import (
    UpdateLoggingConfigurationErrorBody,
    update_logging_configuration_error_mapper,
)
from ..errors.update_playback_restriction_policy_error import (
    UpdatePlaybackRestrictionPolicyErrorBody,
    update_playback_restriction_policy_error_mapper,
)
from ..errors.update_room_error import UpdateRoomErrorBody, update_room_error_mapper
from ..errors.update_stage_error import UpdateStageErrorBody, update_stage_error_mapper
from ..models.create_ad_configuration_request import CreateAdConfigurationRequest, CreateAdConfigurationRequestDict
from ..models.create_ad_configuration_response import CreateAdConfigurationResponse
from ..models.create_chat_token_request import CreateChatTokenRequest, CreateChatTokenRequestDict
from ..models.create_chat_token_response import CreateChatTokenResponse
from ..models.create_encoder_configuration_request import (
    CreateEncoderConfigurationRequest,
    CreateEncoderConfigurationRequestDict,
)
from ..models.create_encoder_configuration_response import CreateEncoderConfigurationResponse
from ..models.create_failover_slate_configuration_request import (
    CreateFailoverSlateConfigurationRequest,
    CreateFailoverSlateConfigurationRequestDict,
)
from ..models.create_failover_slate_configuration_response import CreateFailoverSlateConfigurationResponse
from ..models.create_ingest_configuration_request import (
    CreateIngestConfigurationRequest,
    CreateIngestConfigurationRequestDict,
)
from ..models.create_ingest_configuration_response import CreateIngestConfigurationResponse
from ..models.create_logging_configuration_request import (
    CreateLoggingConfigurationRequest,
    CreateLoggingConfigurationRequestDict,
)
from ..models.create_logging_configuration_response import CreateLoggingConfigurationResponse
from ..models.create_participant_token_request import CreateParticipantTokenRequest, CreateParticipantTokenRequestDict
from ..models.create_participant_token_response import CreateParticipantTokenResponse
from ..models.create_playback_restriction_policy_request import (
    CreatePlaybackRestrictionPolicyRequest,
    CreatePlaybackRestrictionPolicyRequestDict,
)
from ..models.create_playback_restriction_policy_response import CreatePlaybackRestrictionPolicyResponse
from ..models.create_room_request import CreateRoomRequest, CreateRoomRequestDict
from ..models.create_room_response import CreateRoomResponse
from ..models.create_stage_request import CreateStageRequest, CreateStageRequestDict
from ..models.create_stage_response import CreateStageResponse
from ..models.create_storage_configuration_request import (
    CreateStorageConfigurationRequest,
    CreateStorageConfigurationRequestDict,
)
from ..models.create_storage_configuration_response import CreateStorageConfigurationResponse
from ..models.delete_ad_configuration_request import DeleteAdConfigurationRequest, DeleteAdConfigurationRequestDict
from ..models.delete_encoder_configuration_request import (
    DeleteEncoderConfigurationRequest,
    DeleteEncoderConfigurationRequestDict,
)
from ..models.delete_failover_slate_configuration_request import (
    DeleteFailoverSlateConfigurationRequest,
    DeleteFailoverSlateConfigurationRequestDict,
)
from ..models.delete_ingest_configuration_request import (
    DeleteIngestConfigurationRequest,
    DeleteIngestConfigurationRequestDict,
)
from ..models.delete_logging_configuration_request import (
    DeleteLoggingConfigurationRequest,
    DeleteLoggingConfigurationRequestDict,
)
from ..models.delete_message_request import DeleteMessageRequest, DeleteMessageRequestDict
from ..models.delete_message_response import DeleteMessageResponse
from ..models.delete_playback_restriction_policy_request import (
    DeletePlaybackRestrictionPolicyRequest,
    DeletePlaybackRestrictionPolicyRequestDict,
)
from ..models.delete_public_key_request import DeletePublicKeyRequest, DeletePublicKeyRequestDict
from ..models.delete_room_request import DeleteRoomRequest, DeleteRoomRequestDict
from ..models.delete_stage_request import DeleteStageRequest, DeleteStageRequestDict
from ..models.delete_storage_configuration_request import (
    DeleteStorageConfigurationRequest,
    DeleteStorageConfigurationRequestDict,
)
from ..models.disconnect_participant_request import DisconnectParticipantRequest, DisconnectParticipantRequestDict
from ..models.disconnect_user_request import DisconnectUserRequest, DisconnectUserRequestDict
from ..models.get_ad_configuration_request import GetAdConfigurationRequest, GetAdConfigurationRequestDict
from ..models.get_ad_configuration_response import GetAdConfigurationResponse
from ..models.get_composition_request import GetCompositionRequest, GetCompositionRequestDict
from ..models.get_composition_response import GetCompositionResponse
from ..models.get_encoder_configuration_request import (
    GetEncoderConfigurationRequest,
    GetEncoderConfigurationRequestDict,
)
from ..models.get_encoder_configuration_response import GetEncoderConfigurationResponse
from ..models.get_failover_slate_configuration_request import (
    GetFailoverSlateConfigurationRequest,
    GetFailoverSlateConfigurationRequestDict,
)
from ..models.get_failover_slate_configuration_response import GetFailoverSlateConfigurationResponse
from ..models.get_ingest_configuration_request import GetIngestConfigurationRequest, GetIngestConfigurationRequestDict
from ..models.get_ingest_configuration_response import GetIngestConfigurationResponse
from ..models.get_logging_configuration_request import (
    GetLoggingConfigurationRequest,
    GetLoggingConfigurationRequestDict,
)
from ..models.get_logging_configuration_response import GetLoggingConfigurationResponse
from ..models.get_participant_request import GetParticipantRequest, GetParticipantRequestDict
from ..models.get_participant_response import GetParticipantResponse
from ..models.get_playback_restriction_policy_request import (
    GetPlaybackRestrictionPolicyRequest,
    GetPlaybackRestrictionPolicyRequestDict,
)
from ..models.get_playback_restriction_policy_response import GetPlaybackRestrictionPolicyResponse
from ..models.get_public_key_request import GetPublicKeyRequest, GetPublicKeyRequestDict
from ..models.get_public_key_response import GetPublicKeyResponse
from ..models.get_room_request import GetRoomRequest, GetRoomRequestDict
from ..models.get_room_response import GetRoomResponse
from ..models.get_stage_request import GetStageRequest, GetStageRequestDict
from ..models.get_stage_response import GetStageResponse
from ..models.get_stage_session_request import GetStageSessionRequest, GetStageSessionRequestDict
from ..models.get_stage_session_response import GetStageSessionResponse
from ..models.get_storage_configuration_request import (
    GetStorageConfigurationRequest,
    GetStorageConfigurationRequestDict,
)
from ..models.get_storage_configuration_response import GetStorageConfigurationResponse
from ..models.import_public_key_request import ImportPublicKeyRequest, ImportPublicKeyRequestDict
from ..models.import_public_key_response import ImportPublicKeyResponse
from ..models.insert_ad_break_request import InsertAdBreakRequest, InsertAdBreakRequestDict
from ..models.insert_ad_break_response import InsertAdBreakResponse
from ..models.list_ad_configurations_request import ListAdConfigurationsRequest, ListAdConfigurationsRequestDict
from ..models.list_ad_configurations_response import ListAdConfigurationsResponse
from ..models.list_compositions_request import ListCompositionsRequest, ListCompositionsRequestDict
from ..models.list_compositions_response import ListCompositionsResponse
from ..models.list_encoder_configurations_request import (
    ListEncoderConfigurationsRequest,
    ListEncoderConfigurationsRequestDict,
)
from ..models.list_encoder_configurations_response import ListEncoderConfigurationsResponse
from ..models.list_failover_slate_configurations_request import (
    ListFailoverSlateConfigurationsRequest,
    ListFailoverSlateConfigurationsRequestDict,
)
from ..models.list_failover_slate_configurations_response import ListFailoverSlateConfigurationsResponse
from ..models.list_ingest_configurations_request import (
    ListIngestConfigurationsRequest,
    ListIngestConfigurationsRequestDict,
)
from ..models.list_ingest_configurations_response import ListIngestConfigurationsResponse
from ..models.list_logging_configurations_request import (
    ListLoggingConfigurationsRequest,
    ListLoggingConfigurationsRequestDict,
)
from ..models.list_logging_configurations_response import ListLoggingConfigurationsResponse
from ..models.list_participant_events_request import ListParticipantEventsRequest, ListParticipantEventsRequestDict
from ..models.list_participant_events_response import ListParticipantEventsResponse
from ..models.list_participant_replicas_request import (
    ListParticipantReplicasRequest,
    ListParticipantReplicasRequestDict,
)
from ..models.list_participant_replicas_response import ListParticipantReplicasResponse
from ..models.list_participants_request import ListParticipantsRequest, ListParticipantsRequestDict
from ..models.list_participants_response import ListParticipantsResponse
from ..models.list_playback_restriction_policies_request import (
    ListPlaybackRestrictionPoliciesRequest,
    ListPlaybackRestrictionPoliciesRequestDict,
)
from ..models.list_playback_restriction_policies_response import ListPlaybackRestrictionPoliciesResponse
from ..models.list_public_keys_request import ListPublicKeysRequest, ListPublicKeysRequestDict
from ..models.list_public_keys_response import ListPublicKeysResponse
from ..models.list_rooms_request import ListRoomsRequest, ListRoomsRequestDict
from ..models.list_rooms_response import ListRoomsResponse
from ..models.list_stage_sessions_request import ListStageSessionsRequest, ListStageSessionsRequestDict
from ..models.list_stage_sessions_response import ListStageSessionsResponse
from ..models.list_stages_request import ListStagesRequest, ListStagesRequestDict
from ..models.list_stages_response import ListStagesResponse
from ..models.list_storage_configurations_request import (
    ListStorageConfigurationsRequest,
    ListStorageConfigurationsRequestDict,
)
from ..models.list_storage_configurations_response import ListStorageConfigurationsResponse
from ..models.revoke_connection_token_request import RevokeConnectionTokenRequest, RevokeConnectionTokenRequestDict
from ..models.send_event_request import SendEventRequest, SendEventRequestDict
from ..models.send_event_response import SendEventResponse
from ..models.start_composition_request import StartCompositionRequest, StartCompositionRequestDict
from ..models.start_composition_response import StartCompositionResponse
from ..models.start_participant_replication_request import (
    StartParticipantReplicationRequest,
    StartParticipantReplicationRequestDict,
)
from ..models.start_participant_replication_response import StartParticipantReplicationResponse
from ..models.stop_composition_request import StopCompositionRequest, StopCompositionRequestDict
from ..models.stop_participant_replication_request import (
    StopParticipantReplicationRequest,
    StopParticipantReplicationRequestDict,
)
from ..models.stop_participant_replication_response import StopParticipantReplicationResponse
from ..models.update_ad_configuration_request import UpdateAdConfigurationRequest, UpdateAdConfigurationRequestDict
from ..models.update_ad_configuration_response import UpdateAdConfigurationResponse
from ..models.update_failover_slate_configuration_request import (
    UpdateFailoverSlateConfigurationRequest,
    UpdateFailoverSlateConfigurationRequestDict,
)
from ..models.update_failover_slate_configuration_response import UpdateFailoverSlateConfigurationResponse
from ..models.update_ingest_configuration_request import (
    UpdateIngestConfigurationRequest,
    UpdateIngestConfigurationRequestDict,
)
from ..models.update_ingest_configuration_response import UpdateIngestConfigurationResponse
from ..models.update_logging_configuration_request import (
    UpdateLoggingConfigurationRequest,
    UpdateLoggingConfigurationRequestDict,
)
from ..models.update_logging_configuration_response import UpdateLoggingConfigurationResponse
from ..models.update_playback_restriction_policy_request import (
    UpdatePlaybackRestrictionPolicyRequest,
    UpdatePlaybackRestrictionPolicyRequestDict,
)
from ..models.update_playback_restriction_policy_response import UpdatePlaybackRestrictionPolicyResponse
from ..models.update_room_request import UpdateRoomRequest, UpdateRoomRequestDict
from ..models.update_room_response import UpdateRoomResponse
from ..models.update_stage_request import UpdateStageRequest, UpdateStageRequestDict
from ..models.update_stage_response import UpdateStageResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_ad_configuration(
        self,
        *,
        body: CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAdConfigurationResponse:
        """Creates a new ad configuration to be used for server-side ad insertion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_ad_configuration(body=body, request_options=request_options))

    def create_chat_token(
        self,
        *,
        body: CreateChatTokenRequest | CreateChatTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateChatTokenResponse:
        """Creates an encrypted token that is used by a chat participant to establish an individual WebSocket chat
        connection to a room. When the token is used to connect to chat, the connection is valid for the session
        duration specified in the request. The token becomes invalid at the token-expiration timestamp included in the
        response. Use the capabilities field to permit an end user to send messages or moderate a room. The attributes
        field securely attaches structured data to the chat session; the data is included within each message sent by
        the end user and received by other participants in the room. Common use cases for attributes include passing
        end-user profile data like an icon, display name, colors, badges, and other display features. Encryption keys
        are owned by Amazon IVS Chat and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(self._with_raw_response.create_chat_token(body=body, request_options=request_options))

    def create_encoder_configuration(
        self,
        *,
        body: CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEncoderConfigurationResponse:
        """Creates an EncoderConfiguration object.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_encoder_configuration(body=body, request_options=request_options))

    def create_failover_slate_configuration(
        self,
        *,
        body: CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFailoverSlateConfigurationResponse:
        """Creates a new failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_failover_slate_configuration(body=body, request_options=request_options)
        )

    def create_ingest_configuration(
        self,
        *,
        body: CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIngestConfigurationResponse:
        """Creates a new IngestConfiguration resource, used to specify the ingest protocol for a stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                RawError``."""
        return unwrap(self._with_raw_response.create_ingest_configuration(body=body, request_options=request_options))

    def create_logging_configuration(
        self,
        *,
        body: CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLoggingConfigurationResponse:
        """Creates a logging configuration that allows clients to store and record sent messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``IvschatValidationException |
                IvschatServiceQuotaExceededException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                IvschatConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_logging_configuration(body=body, request_options=request_options))

    def create_participant_token(
        self,
        *,
        body: CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateParticipantTokenResponse:
        """Creates an additional token for a specified stage. This can be done after stage creation or when tokens
        expire. Tokens always are scoped to the stage for which they are created. Encryption keys are owned by Amazon
        IVS and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.create_participant_token(body=body, request_options=request_options))

    def create_playback_restriction_policy(
        self,
        *,
        body: CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePlaybackRestrictionPolicyResponse:
        """Creates a new playback restriction policy, for constraining playback by countries and/or origins.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | RawError``."""
        return unwrap(
            self._with_raw_response.create_playback_restriction_policy(body=body, request_options=request_options)
        )

    def create_room(
        self,
        *,
        body: CreateRoomRequest | CreateRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRoomResponse:
        """Creates a room that allows clients to connect and pass messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``IvschatValidationException |
                IvschatServiceQuotaExceededException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                IvschatConflictException | RawError``."""
        return unwrap(self._with_raw_response.create_room(body=body, request_options=request_options))

    def create_stage(
        self,
        *,
        body: CreateStageRequest | CreateStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStageResponse:
        """Creates a new stage (and optionally participant tokens).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                RawError``."""
        return unwrap(self._with_raw_response.create_stage(body=body, request_options=request_options))

    def create_storage_configuration(
        self,
        *,
        body: CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStorageConfigurationResponse:
        """Creates a new storage configuration, used to enable recording to Amazon S3. When a StorageConfiguration is
        created, IVS will modify the S3 bucketPolicy of the provided bucket. This will ensure that IVS has sufficient
        permissions to write content to the provided bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_storage_configuration(body=body, request_options=request_options))

    def delete_ad_configuration(
        self,
        *,
        body: DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_ad_configuration(body=body, request_options=request_options))

    def delete_encoder_configuration(
        self,
        *,
        body: DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an EncoderConfiguration resource. Ensures that no Compositions are using this template; otherwise,
        returns an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_encoder_configuration(body=body, request_options=request_options))

    def delete_failover_slate_configuration(
        self,
        *,
        body: DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_failover_slate_configuration(body=body, request_options=request_options)
        )

    def delete_ingest_configuration(
        self,
        *,
        body: DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specified IngestConfiguration, so it can no longer be used to broadcast. An IngestConfiguration
        cannot be deleted if the publisher is actively streaming to a stage, unless force is set to true.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_ingest_configuration(body=body, request_options=request_options))

    def delete_logging_configuration(
        self,
        *,
        body: DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_logging_configuration(body=body, request_options=request_options))

    def delete_message(
        self,
        *,
        body: DeleteMessageRequest | DeleteMessageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteMessageResponse:
        """Sends an event to a specific room which directs clients to delete a specific message; that is, unrender it
        from view and delete it from the client’s chat history. This event’s EventName is aws:DELETE_MESSAGE. This
        replicates the DeleteMessage WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.delete_message(body=body, request_options=request_options))

    def delete_playback_restriction_policy(
        self,
        *,
        body: DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_playback_restriction_policy(body=body, request_options=request_options)
        )

    def delete_public_key(
        self,
        *,
        body: DeletePublicKeyRequest | DeletePublicKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified public key used to sign stage participant tokens. This invalidates future participant
        tokens generated using the key pair’s private key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_public_key(body=body, request_options=request_options))

    def delete_room(
        self,
        *,
        body: DeleteRoomRequest | DeleteRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_room(body=body, request_options=request_options))

    def delete_stage(
        self,
        *,
        body: DeleteStageRequest | DeleteStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Shuts down and deletes the specified stage (disconnecting all participants). This operation also removes the
        stageArn from the associated IngestConfiguration, if there are participants using the IngestConfiguration to
        publish to the stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.delete_stage(body=body, request_options=request_options))

    def delete_storage_configuration(
        self,
        *,
        body: DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the storage configuration for the specified ARN. If you try to delete a storage configuration that is
        used by a Composition, you will get an error (409 ConflictException). To avoid this, for all Compositions that
        reference the storage configuration, first use StopComposition and wait for it to complete, then use
        DeleteStorageConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_storage_configuration(body=body, request_options=request_options))

    def disconnect_participant(
        self,
        *,
        body: DisconnectParticipantRequest | DisconnectParticipantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects a specified participant from a specified stage. If the participant is publishing using an
        IngestConfiguration, DisconnectParticipant also updates the stageArn in the IngestConfiguration to be an empty
        string.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.disconnect_participant(body=body, request_options=request_options))

    def disconnect_user(
        self,
        *,
        body: DisconnectUserRequest | DisconnectUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects all connections using a specified user ID from a room. This replicates the DisconnectUser
        WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.disconnect_user(body=body, request_options=request_options))

    def get_ad_configuration(
        self,
        *,
        body: GetAdConfigurationRequest | GetAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAdConfigurationResponse:
        """Gets the ad configuration represented by the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_ad_configuration(body=body, request_options=request_options))

    def get_composition(
        self,
        *,
        body: GetCompositionRequest | GetCompositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCompositionResponse:
        """Get information about the specified Composition resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_composition(body=body, request_options=request_options))

    def get_encoder_configuration(
        self,
        *,
        body: GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEncoderConfigurationResponse:
        """Gets information about the specified EncoderConfiguration resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_encoder_configuration(body=body, request_options=request_options))

    def get_failover_slate_configuration(
        self,
        *,
        body: GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFailoverSlateConfigurationResponse:
        """Gets the failover slate configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_failover_slate_configuration(body=body, request_options=request_options)
        )

    def get_ingest_configuration(
        self,
        *,
        body: GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIngestConfigurationResponse:
        """Gets information about the specified IngestConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_ingest_configuration(body=body, request_options=request_options))

    def get_logging_configuration(
        self,
        *,
        body: GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLoggingConfigurationResponse:
        """Gets the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(self._with_raw_response.get_logging_configuration(body=body, request_options=request_options))

    def get_participant(
        self,
        *,
        body: GetParticipantRequest | GetParticipantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetParticipantResponse:
        """Gets information about the specified participant token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_participant(body=body, request_options=request_options))

    def get_playback_restriction_policy(
        self,
        *,
        body: GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPlaybackRestrictionPolicyResponse:
        """Gets the specified playback restriction policy.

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
            self._with_raw_response.get_playback_restriction_policy(body=body, request_options=request_options)
        )

    def get_public_key(
        self,
        *,
        body: GetPublicKeyRequest | GetPublicKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPublicKeyResponse:
        """Gets information for the specified public key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_public_key(body=body, request_options=request_options))

    def get_room(
        self,
        *,
        body: GetRoomRequest | GetRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRoomResponse:
        """Gets the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(self._with_raw_response.get_room(body=body, request_options=request_options))

    def get_stage(
        self,
        *,
        body: GetStageRequest | GetStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStageResponse:
        """Gets information for the specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_stage(body=body, request_options=request_options))

    def get_stage_session(
        self,
        *,
        body: GetStageSessionRequest | GetStageSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStageSessionResponse:
        """Gets information for the specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(self._with_raw_response.get_stage_session(body=body, request_options=request_options))

    def get_storage_configuration(
        self,
        *,
        body: GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStorageConfigurationResponse:
        """Gets the storage configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_storage_configuration(body=body, request_options=request_options))

    def import_public_key(
        self,
        *,
        body: ImportPublicKeyRequest | ImportPublicKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportPublicKeyResponse:
        """Import a public key to be used for signing stage participant tokens.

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
        return unwrap(self._with_raw_response.import_public_key(body=body, request_options=request_options))

    def insert_ad_break(
        self,
        *,
        body: InsertAdBreakRequest | InsertAdBreakRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InsertAdBreakResponse:
        """Inserts an ad marker in the playlist for the specified channel and duration using the ad configuration
        associated with the channel. Note: AWS Elemental MediaTailor (EMT), the service that handles ad requests,
        provides CloudWatch metrics to help you monitor the success or failure of each InsertAdBreak operation. See
        Monitoring AWS Elemental MediaTailor with Amazon CloudWatch metrics in the AWS Elemental MediaTailor User Guide
        for details on available metrics.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException ConflictException
                InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ChannelNotBroadcasting | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.insert_ad_break(body=body, request_options=request_options))

    def list_ad_configurations(
        self,
        *,
        body: ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAdConfigurationsResponse:
        """Gets summary information about all ad configurations in your account, in the AWS region where the API request
        is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_ad_configurations(body=body, request_options=request_options))

    def list_compositions(
        self,
        *,
        body: ListCompositionsRequest | ListCompositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCompositionsResponse:
        """Gets summary information about all Compositions in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_compositions(body=body, request_options=request_options))

    def list_encoder_configurations(
        self,
        *,
        body: ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEncoderConfigurationsResponse:
        """Gets summary information about all EncoderConfigurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_encoder_configurations(body=body, request_options=request_options))

    def list_failover_slate_configurations(
        self,
        *,
        body: ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFailoverSlateConfigurationsResponse:
        """Gets summary information about all failover slate configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_failover_slate_configurations(body=body, request_options=request_options)
        )

    def list_ingest_configurations(
        self,
        *,
        body: ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIngestConfigurationsResponse:
        """Lists all IngestConfigurations in your account, in the AWS region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_ingest_configurations(body=body, request_options=request_options))

    def list_logging_configurations(
        self,
        *,
        body: ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLoggingConfigurationsResponse:
        """Gets summary information about all your logging configurations in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``IvschatValidationException |
                IvschatAccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_logging_configurations(body=body, request_options=request_options))

    def list_participant_events(
        self,
        *,
        body: ListParticipantEventsRequest | ListParticipantEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListParticipantEventsResponse:
        """Lists events for a specified participant that occurred during a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_participant_events(body=body, request_options=request_options))

    def list_participant_replicas(
        self,
        *,
        body: ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListParticipantReplicasResponse:
        """Lists all the replicas for a participant from a source stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_participant_replicas(body=body, request_options=request_options))

    def list_participants(
        self,
        *,
        body: ListParticipantsRequest | ListParticipantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListParticipantsResponse:
        """Lists all participants in a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_participants(body=body, request_options=request_options))

    def list_playback_restriction_policies(
        self,
        *,
        body: ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPlaybackRestrictionPoliciesResponse:
        """Gets summary information about playback restriction policies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.list_playback_restriction_policies(body=body, request_options=request_options)
        )

    def list_public_keys(
        self,
        *,
        body: ListPublicKeysRequest | ListPublicKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPublicKeysResponse:
        """Gets summary information about all public keys in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_public_keys(body=body, request_options=request_options))

    def list_rooms(
        self,
        *,
        body: ListRoomsRequest | ListRoomsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRoomsResponse:
        """Gets summary information about all your rooms in the AWS region where the API request is processed. Results
        are sorted in descending order of updateTime.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(self._with_raw_response.list_rooms(body=body, request_options=request_options))

    def list_stage_sessions(
        self,
        *,
        body: ListStageSessionsRequest | ListStageSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStageSessionsResponse:
        """Gets all sessions for a specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(self._with_raw_response.list_stage_sessions(body=body, request_options=request_options))

    def list_stages(
        self,
        *,
        body: ListStagesRequest | ListStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStagesResponse:
        """Gets summary information about all stages in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.list_stages(body=body, request_options=request_options))

    def list_storage_configurations(
        self,
        *,
        body: ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStorageConfigurationsResponse:
        """Gets summary information about all storage configurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_storage_configurations(body=body, request_options=request_options))

    def revoke_connection_token(
        self,
        *,
        body: RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Revokes the specified connection token so that it can no longer connect to a stage. This operation
        disconnects any participant currently connected with the revoked token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.revoke_connection_token(body=body, request_options=request_options))

    def send_event(
        self,
        *,
        body: SendEventRequest | SendEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendEventResponse:
        """Sends an event to a room. Use this within your application’s business logic to send events to clients of a
        room; e.g., to notify clients to change the way the chat UI is rendered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatThrottlingException | RawError``."""
        return unwrap(self._with_raw_response.send_event(body=body, request_options=request_options))

    def start_composition(
        self,
        *,
        body: StartCompositionRequest | StartCompositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartCompositionResponse:
        """Starts a Composition from a stage based on the configuration provided in the request. A Composition is an
        ephemeral resource that exists after this operation returns successfully. Composition stops and the resource is
        deleted: When StopComposition is called. After a 1-minute timeout, when all participants are disconnected from
        the stage. After a 1-minute timeout, if there are no participants in the stage when StartComposition is called.
        When broadcasting to the IVS channel fails and all retries are exhausted. When broadcasting is disconnected and
        all attempts to reconnect are exhausted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_composition(body=body, request_options=request_options))

    def start_participant_replication(
        self,
        *,
        body: StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartParticipantReplicationResponse:
        """Starts replicating a publishing participant from a source stage to a destination stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_participant_replication(body=body, request_options=request_options))

    def stop_composition(
        self,
        *,
        body: StopCompositionRequest | StopCompositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops and deletes a Composition resource. Any broadcast from the Composition resource is stopped.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_composition(body=body, request_options=request_options))

    def stop_participant_replication(
        self,
        *,
        body: StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopParticipantReplicationResponse:
        """Stops a replicated participant session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_participant_replication(body=body, request_options=request_options))

    def update_ad_configuration(
        self,
        *,
        body: UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAdConfigurationResponse:
        """Updates a specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.update_ad_configuration(body=body, request_options=request_options))

    def update_failover_slate_configuration(
        self,
        *,
        body: UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFailoverSlateConfigurationResponse:
        """Updates a specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_failover_slate_configuration(body=body, request_options=request_options)
        )

    def update_ingest_configuration(
        self,
        *,
        body: UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIngestConfigurationResponse:
        """Updates a specified IngestConfiguration. Only the stage ARN attached to the IngestConfiguration can be
        updated. An IngestConfiguration that is active cannot be updated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(self._with_raw_response.update_ingest_configuration(body=body, request_options=request_options))

    def update_logging_configuration(
        self,
        *,
        body: UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateLoggingConfigurationResponse:
        """Updates a specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatConflictException | RawError``."""
        return unwrap(self._with_raw_response.update_logging_configuration(body=body, request_options=request_options))

    def update_playback_restriction_policy(
        self,
        *,
        body: UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePlaybackRestrictionPolicyResponse:
        """Updates a specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            self._with_raw_response.update_playback_restriction_policy(body=body, request_options=request_options)
        )

    def update_room(
        self,
        *,
        body: UpdateRoomRequest | UpdateRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRoomResponse:
        """Updates a room’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(self._with_raw_response.update_room(body=body, request_options=request_options))

    def update_stage(
        self,
        *,
        body: UpdateStageRequest | UpdateStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateStageResponse:
        """Updates a stage’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(self._with_raw_response.update_stage(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_ad_configuration(
        self,
        *,
        body: CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAdConfigurationResponse:
        """Creates a new ad configuration to be used for server-side ad insertion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_ad_configuration(body=body, request_options=request_options))

    async def create_chat_token(
        self,
        *,
        body: CreateChatTokenRequest | CreateChatTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateChatTokenResponse:
        """Creates an encrypted token that is used by a chat participant to establish an individual WebSocket chat
        connection to a room. When the token is used to connect to chat, the connection is valid for the session
        duration specified in the request. The token becomes invalid at the token-expiration timestamp included in the
        response. Use the capabilities field to permit an end user to send messages or moderate a room. The attributes
        field securely attaches structured data to the chat session; the data is included within each message sent by
        the end user and received by other participants in the room. Common use cases for attributes include passing
        end-user profile data like an icon, display name, colors, badges, and other display features. Encryption keys
        are owned by Amazon IVS Chat and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_chat_token(body=body, request_options=request_options))

    async def create_encoder_configuration(
        self,
        *,
        body: CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEncoderConfigurationResponse:
        """Creates an EncoderConfiguration object.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_encoder_configuration(body=body, request_options=request_options)
        )

    async def create_failover_slate_configuration(
        self,
        *,
        body: CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFailoverSlateConfigurationResponse:
        """Creates a new failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_failover_slate_configuration(
                body=body, request_options=request_options
            ),
        )

    async def create_ingest_configuration(
        self,
        *,
        body: CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIngestConfigurationResponse:
        """Creates a new IngestConfiguration resource, used to specify the ingest protocol for a stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_ingest_configuration(body=body, request_options=request_options)
        )

    async def create_logging_configuration(
        self,
        *,
        body: CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLoggingConfigurationResponse:
        """Creates a logging configuration that allows clients to store and record sent messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``IvschatValidationException |
                IvschatServiceQuotaExceededException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                IvschatConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_logging_configuration(body=body, request_options=request_options)
        )

    async def create_participant_token(
        self,
        *,
        body: CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateParticipantTokenResponse:
        """Creates an additional token for a specified stage. This can be done after stage creation or when tokens
        expire. Tokens always are scoped to the stage for which they are created. Encryption keys are owned by Amazon
        IVS and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_participant_token(body=body, request_options=request_options)
        )

    async def create_playback_restriction_policy(
        self,
        *,
        body: CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePlaybackRestrictionPolicyResponse:
        """Creates a new playback restriction policy, for constraining playback by countries and/or origins.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_playback_restriction_policy(body=body, request_options=request_options)
        )

    async def create_room(
        self,
        *,
        body: CreateRoomRequest | CreateRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRoomResponse:
        """Creates a room that allows clients to connect and pass messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``IvschatValidationException |
                IvschatServiceQuotaExceededException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                IvschatConflictException | RawError``."""
        return unwrap(await self._with_raw_response.create_room(body=body, request_options=request_options))

    async def create_stage(
        self,
        *,
        body: CreateStageRequest | CreateStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStageResponse:
        """Creates a new stage (and optionally participant tokens).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ServiceQuotaExceededException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_stage(body=body, request_options=request_options))

    async def create_storage_configuration(
        self,
        *,
        body: CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStorageConfigurationResponse:
        """Creates a new storage configuration, used to enable recording to Amazon S3. When a StorageConfiguration is
        created, IVS will modify the S3 bucketPolicy of the provided bucket. This will ensure that IVS has sufficient
        permissions to write content to the provided bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_storage_configuration(body=body, request_options=request_options)
        )

    async def delete_ad_configuration(
        self,
        *,
        body: DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_ad_configuration(body=body, request_options=request_options))

    async def delete_encoder_configuration(
        self,
        *,
        body: DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an EncoderConfiguration resource. Ensures that no Compositions are using this template; otherwise,
        returns an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_encoder_configuration(body=body, request_options=request_options)
        )

    async def delete_failover_slate_configuration(
        self,
        *,
        body: DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_failover_slate_configuration(
                body=body, request_options=request_options
            ),
        )

    async def delete_ingest_configuration(
        self,
        *,
        body: DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a specified IngestConfiguration, so it can no longer be used to broadcast. An IngestConfiguration
        cannot be deleted if the publisher is actively streaming to a stage, unless force is set to true.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ingest_configuration(body=body, request_options=request_options)
        )

    async def delete_logging_configuration(
        self,
        *,
        body: DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_logging_configuration(body=body, request_options=request_options)
        )

    async def delete_message(
        self,
        *,
        body: DeleteMessageRequest | DeleteMessageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteMessageResponse:
        """Sends an event to a specific room which directs clients to delete a specific message; that is, unrender it
        from view and delete it from the client’s chat history. This event’s EventName is aws:DELETE_MESSAGE. This
        replicates the DeleteMessage WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.delete_message(body=body, request_options=request_options))

    async def delete_playback_restriction_policy(
        self,
        *,
        body: DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_playback_restriction_policy(body=body, request_options=request_options)
        )

    async def delete_public_key(
        self,
        *,
        body: DeletePublicKeyRequest | DeletePublicKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified public key used to sign stage participant tokens. This invalidates future participant
        tokens generated using the key pair’s private key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_public_key(body=body, request_options=request_options))

    async def delete_room(
        self,
        *,
        body: DeleteRoomRequest | DeleteRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_room(body=body, request_options=request_options))

    async def delete_stage(
        self,
        *,
        body: DeleteStageRequest | DeleteStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Shuts down and deletes the specified stage (disconnecting all participants). This operation also removes the
        stageArn from the associated IngestConfiguration, if there are participants using the IngestConfiguration to
        publish to the stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.delete_stage(body=body, request_options=request_options))

    async def delete_storage_configuration(
        self,
        *,
        body: DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the storage configuration for the specified ARN. If you try to delete a storage configuration that is
        used by a Composition, you will get an error (409 ConflictException). To avoid this, for all Compositions that
        reference the storage configuration, first use StopComposition and wait for it to complete, then use
        DeleteStorageConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_storage_configuration(body=body, request_options=request_options)
        )

    async def disconnect_participant(
        self,
        *,
        body: DisconnectParticipantRequest | DisconnectParticipantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects a specified participant from a specified stage. If the participant is publishing using an
        IngestConfiguration, DisconnectParticipant also updates the stageArn in the IngestConfiguration to be an empty
        string.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.disconnect_participant(body=body, request_options=request_options))

    async def disconnect_user(
        self,
        *,
        body: DisconnectUserRequest | DisconnectUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects all connections using a specified user ID from a room. This replicates the DisconnectUser
        WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.disconnect_user(body=body, request_options=request_options))

    async def get_ad_configuration(
        self,
        *,
        body: GetAdConfigurationRequest | GetAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAdConfigurationResponse:
        """Gets the ad configuration represented by the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_ad_configuration(body=body, request_options=request_options))

    async def get_composition(
        self,
        *,
        body: GetCompositionRequest | GetCompositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCompositionResponse:
        """Get information about the specified Composition resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_composition(body=body, request_options=request_options))

    async def get_encoder_configuration(
        self,
        *,
        body: GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEncoderConfigurationResponse:
        """Gets information about the specified EncoderConfiguration resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_encoder_configuration(body=body, request_options=request_options)
        )

    async def get_failover_slate_configuration(
        self,
        *,
        body: GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFailoverSlateConfigurationResponse:
        """Gets the failover slate configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_failover_slate_configuration(body=body, request_options=request_options)
        )

    async def get_ingest_configuration(
        self,
        *,
        body: GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIngestConfigurationResponse:
        """Gets information about the specified IngestConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ingest_configuration(body=body, request_options=request_options)
        )

    async def get_logging_configuration(
        self,
        *,
        body: GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLoggingConfigurationResponse:
        """Gets the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_logging_configuration(body=body, request_options=request_options)
        )

    async def get_participant(
        self,
        *,
        body: GetParticipantRequest | GetParticipantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetParticipantResponse:
        """Gets information about the specified participant token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_participant(body=body, request_options=request_options))

    async def get_playback_restriction_policy(
        self,
        *,
        body: GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPlaybackRestrictionPolicyResponse:
        """Gets the specified playback restriction policy.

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
            await self._with_raw_response.get_playback_restriction_policy(body=body, request_options=request_options)
        )

    async def get_public_key(
        self,
        *,
        body: GetPublicKeyRequest | GetPublicKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPublicKeyResponse:
        """Gets information for the specified public key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_public_key(body=body, request_options=request_options))

    async def get_room(
        self,
        *,
        body: GetRoomRequest | GetRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRoomResponse:
        """Gets the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_room(body=body, request_options=request_options))

    async def get_stage(
        self,
        *,
        body: GetStageRequest | GetStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStageResponse:
        """Gets information for the specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_stage(body=body, request_options=request_options))

    async def get_stage_session(
        self,
        *,
        body: GetStageSessionRequest | GetStageSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStageSessionResponse:
        """Gets information for the specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | RawError``."""
        return unwrap(await self._with_raw_response.get_stage_session(body=body, request_options=request_options))

    async def get_storage_configuration(
        self,
        *,
        body: GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStorageConfigurationResponse:
        """Gets the storage configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_storage_configuration(body=body, request_options=request_options)
        )

    async def import_public_key(
        self,
        *,
        body: ImportPublicKeyRequest | ImportPublicKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportPublicKeyResponse:
        """Import a public key to be used for signing stage participant tokens.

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
        return unwrap(await self._with_raw_response.import_public_key(body=body, request_options=request_options))

    async def insert_ad_break(
        self,
        *,
        body: InsertAdBreakRequest | InsertAdBreakRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InsertAdBreakResponse:
        """Inserts an ad marker in the playlist for the specified channel and duration using the ad configuration
        associated with the channel. Note: AWS Elemental MediaTailor (EMT), the service that handles ad requests,
        provides CloudWatch metrics to help you monitor the success or failure of each InsertAdBreak operation. See
        Monitoring AWS Elemental MediaTailor with Amazon CloudWatch metrics in the AWS Elemental MediaTailor User Guide
        for details on available metrics.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ChannelNotBroadcasting; ResourceNotFoundException ConflictException
                InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ChannelNotBroadcasting | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.insert_ad_break(body=body, request_options=request_options))

    async def list_ad_configurations(
        self,
        *,
        body: ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAdConfigurationsResponse:
        """Gets summary information about all ad configurations in your account, in the AWS region where the API request
        is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_ad_configurations(body=body, request_options=request_options))

    async def list_compositions(
        self,
        *,
        body: ListCompositionsRequest | ListCompositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCompositionsResponse:
        """Gets summary information about all Compositions in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_compositions(body=body, request_options=request_options))

    async def list_encoder_configurations(
        self,
        *,
        body: ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEncoderConfigurationsResponse:
        """Gets summary information about all EncoderConfigurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_encoder_configurations(body=body, request_options=request_options)
        )

    async def list_failover_slate_configurations(
        self,
        *,
        body: ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFailoverSlateConfigurationsResponse:
        """Gets summary information about all failover slate configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_failover_slate_configurations(body=body, request_options=request_options)
        )

    async def list_ingest_configurations(
        self,
        *,
        body: ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIngestConfigurationsResponse:
        """Lists all IngestConfigurations in your account, in the AWS region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ingest_configurations(body=body, request_options=request_options)
        )

    async def list_logging_configurations(
        self,
        *,
        body: ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLoggingConfigurationsResponse:
        """Gets summary information about all your logging configurations in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``IvschatValidationException |
                IvschatAccessDeniedException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_logging_configurations(body=body, request_options=request_options)
        )

    async def list_participant_events(
        self,
        *,
        body: ListParticipantEventsRequest | ListParticipantEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListParticipantEventsResponse:
        """Lists events for a specified participant that occurred during a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.list_participant_events(body=body, request_options=request_options))

    async def list_participant_replicas(
        self,
        *,
        body: ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListParticipantReplicasResponse:
        """Lists all the replicas for a participant from a source stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_participant_replicas(body=body, request_options=request_options)
        )

    async def list_participants(
        self,
        *,
        body: ListParticipantsRequest | ListParticipantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListParticipantsResponse:
        """Lists all participants in a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.list_participants(body=body, request_options=request_options))

    async def list_playback_restriction_policies(
        self,
        *,
        body: ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPlaybackRestrictionPoliciesResponse:
        """Gets summary information about playback restriction policies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_playback_restriction_policies(body=body, request_options=request_options)
        )

    async def list_public_keys(
        self,
        *,
        body: ListPublicKeysRequest | ListPublicKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPublicKeysResponse:
        """Gets summary information about all public keys in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.list_public_keys(body=body, request_options=request_options))

    async def list_rooms(
        self,
        *,
        body: ListRoomsRequest | ListRoomsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRoomsResponse:
        """Gets summary information about all your rooms in the AWS region where the API request is processed. Results
        are sorted in descending order of updateTime.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ValidationException ``error`` is
                ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(await self._with_raw_response.list_rooms(body=body, request_options=request_options))

    async def list_stage_sessions(
        self,
        *,
        body: ListStageSessionsRequest | ListStageSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStageSessionsResponse:
        """Gets all sessions for a specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | RawError``."""
        return unwrap(await self._with_raw_response.list_stage_sessions(body=body, request_options=request_options))

    async def list_stages(
        self,
        *,
        body: ListStagesRequest | ListStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStagesResponse:
        """Gets summary information about all stages in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ConflictException | RawError``."""
        return unwrap(await self._with_raw_response.list_stages(body=body, request_options=request_options))

    async def list_storage_configurations(
        self,
        *,
        body: ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStorageConfigurationsResponse:
        """Gets summary information about all storage configurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_storage_configurations(body=body, request_options=request_options)
        )

    async def revoke_connection_token(
        self,
        *,
        body: RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Revokes the specified connection token so that it can no longer connect to a stage. This operation
        disconnects any participant currently connected with the revoked token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.revoke_connection_token(body=body, request_options=request_options))

    async def send_event(
        self,
        *,
        body: SendEventRequest | SendEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendEventResponse:
        """Sends an event to a room. Use this within your application’s business logic to send events to clients of a
        room; e.g., to notify clients to change the way the chat UI is rendered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatThrottlingException | RawError``."""
        return unwrap(await self._with_raw_response.send_event(body=body, request_options=request_options))

    async def start_composition(
        self,
        *,
        body: StartCompositionRequest | StartCompositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartCompositionResponse:
        """Starts a Composition from a stage based on the configuration provided in the request. A Composition is an
        ephemeral resource that exists after this operation returns successfully. Composition stops and the resource is
        deleted: When StopComposition is called. After a 1-minute timeout, when all participants are disconnected from
        the stage. After a 1-minute timeout, if there are no participants in the stage when StartComposition is called.
        When broadcasting to the IVS channel fails and all retries are exhausted. When broadcasting is disconnected and
        all attempts to reconnect are exhausted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_composition(body=body, request_options=request_options))

    async def start_participant_replication(
        self,
        *,
        body: StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartParticipantReplicationResponse:
        """Starts replicating a publishing participant from a source stage to a destination stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ValidationException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_participant_replication(body=body, request_options=request_options)
        )

    async def stop_composition(
        self,
        *,
        body: StopCompositionRequest | StopCompositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops and deletes a Composition resource. Any broadcast from the Composition resource is stopped.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.stop_composition(body=body, request_options=request_options))

    async def stop_participant_replication(
        self,
        *,
        body: StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopParticipantReplicationResponse:
        """Stops a replicated participant session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_participant_replication(body=body, request_options=request_options)
        )

    async def update_ad_configuration(
        self,
        *,
        body: UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAdConfigurationResponse:
        """Updates a specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_ad_configuration(body=body, request_options=request_options))

    async def update_failover_slate_configuration(
        self,
        *,
        body: UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFailoverSlateConfigurationResponse:
        """Updates a specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_failover_slate_configuration(
                body=body, request_options=request_options
            ),
        )

    async def update_ingest_configuration(
        self,
        *,
        body: UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIngestConfigurationResponse:
        """Updates a specified IngestConfiguration. Only the stage ARN attached to the IngestConfiguration can be
        updated. An IngestConfiguration that is active cannot be updated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_ingest_configuration(body=body, request_options=request_options)
        )

    async def update_logging_configuration(
        self,
        *,
        body: UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateLoggingConfigurationResponse:
        """Updates a specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``IvschatValidationException | IvschatAccessDeniedException |
                IvschatResourceNotFoundException | IvschatConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_logging_configuration(body=body, request_options=request_options)
        )

    async def update_playback_restriction_policy(
        self,
        *,
        body: UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePlaybackRestrictionPolicyResponse:
        """Updates a specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_playback_restriction_policy(body=body, request_options=request_options)
        )

    async def update_room(
        self,
        *,
        body: UpdateRoomRequest | UpdateRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRoomResponse:
        """Updates a room’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ResourceNotFoundException ValidationException ``error``
                is ``IvschatValidationException | IvschatAccessDeniedException | IvschatResourceNotFoundException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_room(body=body, request_options=request_options))

    async def update_stage(
        self,
        *,
        body: UpdateStageRequest | UpdateStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateStageResponse:
        """Updates a stage’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; PendingVerification ConflictException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_stage(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_ad_configuration(
        self,
        *,
        body: CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAdConfigurationResponse, CreateAdConfigurationErrorBody]:
        """Creates a new ad configuration to be used for server-side ad insertion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAdConfigurationResponse],
            error_mapper=create_ad_configuration_error_mapper,
            request_options=request_options,
        )

    def create_chat_token(
        self,
        *,
        body: CreateChatTokenRequest | CreateChatTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateChatTokenResponse, CreateChatTokenErrorBody]:
        """Creates an encrypted token that is used by a chat participant to establish an individual WebSocket chat
        connection to a room. When the token is used to connect to chat, the connection is valid for the session
        duration specified in the request. The token becomes invalid at the token-expiration timestamp included in the
        response. Use the capabilities field to permit an end user to send messages or moderate a room. The attributes
        field securely attaches structured data to the chat session; the data is included within each message sent by
        the end user and received by other participants in the room. Common use cases for attributes include passing
        end-user profile data like an icon, display name, colors, badges, and other display features. Encryption keys
        are owned by Amazon IVS Chat and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateChatToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateChatTokenRequest | CreateChatTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateChatTokenResponse],
            error_mapper=create_chat_token_error_mapper,
            request_options=request_options,
        )

    def create_encoder_configuration(
        self,
        *,
        body: CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEncoderConfigurationResponse, CreateEncoderConfigurationErrorBody]:
        """Creates an EncoderConfiguration object.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateEncoderConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEncoderConfigurationResponse],
            error_mapper=create_encoder_configuration_error_mapper,
            request_options=request_options,
        )

    def create_failover_slate_configuration(
        self,
        *,
        body: CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFailoverSlateConfigurationResponse, CreateFailoverSlateConfigurationErrorBody]:
        """Creates a new failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFailoverSlateConfigurationResponse],
            error_mapper=create_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    def create_ingest_configuration(
        self,
        *,
        body: CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIngestConfigurationResponse, CreateIngestConfigurationErrorBody]:
        """Creates a new IngestConfiguration resource, used to specify the ingest protocol for a stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIngestConfigurationResponse],
            error_mapper=create_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    def create_logging_configuration(
        self,
        *,
        body: CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLoggingConfigurationResponse, CreateLoggingConfigurationErrorBody]:
        """Creates a logging configuration that allows clients to store and record sent messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLoggingConfigurationResponse],
            error_mapper=create_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def create_participant_token(
        self,
        *,
        body: CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateParticipantTokenResponse, CreateParticipantTokenErrorBody]:
        """Creates an additional token for a specified stage. This can be done after stage creation or when tokens
        expire. Tokens always are scoped to the stage for which they are created. Encryption keys are owned by Amazon
        IVS and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateParticipantToken"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateParticipantTokenResponse],
            error_mapper=create_participant_token_error_mapper,
            request_options=request_options,
        )

    def create_playback_restriction_policy(
        self,
        *,
        body: CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePlaybackRestrictionPolicyResponse, CreatePlaybackRestrictionPolicyErrorBody]:
        """Creates a new playback restriction policy, for constraining playback by countries and/or origins.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreatePlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePlaybackRestrictionPolicyResponse],
            error_mapper=create_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    def create_room(
        self,
        *,
        body: CreateRoomRequest | CreateRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoomResponse, CreateRoomErrorBody]:
        """Creates a room that allows clients to connect and pass messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateRoomRequest | CreateRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRoomResponse],
            error_mapper=create_room_error_mapper,
            request_options=request_options,
        )

    def create_stage(
        self,
        *,
        body: CreateStageRequest | CreateStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStageResponse, CreateStageErrorBody]:
        """Creates a new stage (and optionally participant tokens).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/CreateStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStageRequest | CreateStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStageResponse],
            error_mapper=create_stage_error_mapper,
            request_options=request_options,
        )

    def create_storage_configuration(
        self,
        *,
        body: CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStorageConfigurationResponse, CreateStorageConfigurationErrorBody]:
        """Creates a new storage configuration, used to enable recording to Amazon S3. When a StorageConfiguration is
        created, IVS will modify the S3 bucketPolicy of the provided bucket. This will ensure that IVS has sufficient
        permissions to write content to the provided bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateStorageConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStorageConfigurationResponse],
            error_mapper=create_storage_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_ad_configuration(
        self,
        *,
        body: DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteAdConfigurationErrorBody]:
        """Deletes the specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_ad_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_encoder_configuration(
        self,
        *,
        body: DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteEncoderConfigurationErrorBody]:
        """Deletes an EncoderConfiguration resource. Ensures that no Compositions are using this template; otherwise,
        returns an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/DeleteEncoderConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_encoder_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_failover_slate_configuration(
        self,
        *,
        body: DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteFailoverSlateConfigurationErrorBody]:
        """Deletes the specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_ingest_configuration(
        self,
        *,
        body: DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIngestConfigurationErrorBody]:
        """Deletes a specified IngestConfiguration, so it can no longer be used to broadcast. An IngestConfiguration
        cannot be deleted if the publisher is actively streaming to a stage, unless force is set to true.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/DeleteIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_logging_configuration(
        self,
        *,
        body: DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteLoggingConfigurationErrorBody]:
        """Deletes the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_message(
        self,
        *,
        body: DeleteMessageRequest | DeleteMessageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMessageResponse, DeleteMessageErrorBody]:
        """Sends an event to a specific room which directs clients to delete a specific message; that is, unrender it
        from view and delete it from the client’s chat history. This event’s EventName is aws:DELETE_MESSAGE. This
        replicates the DeleteMessage WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteMessage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteMessageRequest | DeleteMessageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteMessageResponse],
            error_mapper=delete_message_error_mapper,
            request_options=request_options,
        )

    def delete_playback_restriction_policy(
        self,
        *,
        body: DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeletePlaybackRestrictionPolicyErrorBody]:
        """Deletes the specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeletePlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    def delete_public_key(
        self,
        *,
        body: DeletePublicKeyRequest | DeletePublicKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePublicKeyErrorBody]:
        """Deletes the specified public key used to sign stage participant tokens. This invalidates future participant
        tokens generated using the key pair’s private key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/DeletePublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePublicKeyRequest | DeletePublicKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_public_key_error_mapper,
            request_options=request_options,
        )

    def delete_room(
        self,
        *,
        body: DeleteRoomRequest | DeleteRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRoomErrorBody]:
        """Deletes the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteRoomRequest | DeleteRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_room_error_mapper,
            request_options=request_options,
        )

    def delete_stage(
        self,
        *,
        body: DeleteStageRequest | DeleteStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteStageErrorBody]:
        """Shuts down and deletes the specified stage (disconnecting all participants). This operation also removes the
        stageArn from the associated IngestConfiguration, if there are participants using the IngestConfiguration to
        publish to the stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/DeleteStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStageRequest | DeleteStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_stage_error_mapper,
            request_options=request_options,
        )

    def delete_storage_configuration(
        self,
        *,
        body: DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteStorageConfigurationErrorBody]:
        """Deletes the storage configuration for the specified ARN. If you try to delete a storage configuration that is
        used by a Composition, you will get an error (409 ConflictException). To avoid this, for all Compositions that
        reference the storage configuration, first use StopComposition and wait for it to complete, then use
        DeleteStorageConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/DeleteStorageConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_storage_configuration_error_mapper,
            request_options=request_options,
        )

    def disconnect_participant(
        self,
        *,
        body: DisconnectParticipantRequest | DisconnectParticipantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisconnectParticipantErrorBody]:
        """Disconnects a specified participant from a specified stage. If the participant is publishing using an
        IngestConfiguration, DisconnectParticipant also updates the stageArn in the IngestConfiguration to be an empty
        string.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/DisconnectParticipant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisconnectParticipantRequest | DisconnectParticipantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disconnect_participant_error_mapper,
            request_options=request_options,
        )

    def disconnect_user(
        self,
        *,
        body: DisconnectUserRequest | DisconnectUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisconnectUserErrorBody]:
        """Disconnects all connections using a specified user ID from a room. This replicates the DisconnectUser
        WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DisconnectUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisconnectUserRequest | DisconnectUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disconnect_user_error_mapper,
            request_options=request_options,
        )

    def get_ad_configuration(
        self,
        *,
        body: GetAdConfigurationRequest | GetAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAdConfigurationResponse, GetAdConfigurationErrorBody]:
        """Gets the ad configuration represented by the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetAdConfigurationRequest | GetAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAdConfigurationResponse],
            error_mapper=get_ad_configuration_error_mapper,
            request_options=request_options,
        )

    def get_composition(
        self,
        *,
        body: GetCompositionRequest | GetCompositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCompositionResponse, GetCompositionErrorBody]:
        """Get information about the specified Composition resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetComposition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetCompositionRequest | GetCompositionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCompositionResponse],
            error_mapper=get_composition_error_mapper,
            request_options=request_options,
        )

    def get_encoder_configuration(
        self,
        *,
        body: GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEncoderConfigurationResponse, GetEncoderConfigurationErrorBody]:
        """Gets information about the specified EncoderConfiguration resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/GetEncoderConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEncoderConfigurationResponse],
            error_mapper=get_encoder_configuration_error_mapper,
            request_options=request_options,
        )

    def get_failover_slate_configuration(
        self,
        *,
        body: GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFailoverSlateConfigurationResponse, GetFailoverSlateConfigurationErrorBody]:
        """Gets the failover slate configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFailoverSlateConfigurationResponse],
            error_mapper=get_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    def get_ingest_configuration(
        self,
        *,
        body: GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIngestConfigurationResponse, GetIngestConfigurationErrorBody]:
        """Gets information about the specified IngestConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/GetIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIngestConfigurationResponse],
            error_mapper=get_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    def get_logging_configuration(
        self,
        *,
        body: GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLoggingConfigurationResponse, GetLoggingConfigurationErrorBody]:
        """Gets the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLoggingConfigurationResponse],
            error_mapper=get_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def get_participant(
        self,
        *,
        body: GetParticipantRequest | GetParticipantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetParticipantResponse, GetParticipantErrorBody]:
        """Gets information about the specified participant token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetParticipant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetParticipantRequest | GetParticipantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetParticipantResponse],
            error_mapper=get_participant_error_mapper,
            request_options=request_options,
        )

    def get_playback_restriction_policy(
        self,
        *,
        body: GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPlaybackRestrictionPolicyResponse, GetPlaybackRestrictionPolicyErrorBody]:
        """Gets the specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetPlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPlaybackRestrictionPolicyResponse],
            error_mapper=get_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    def get_public_key(
        self,
        *,
        body: GetPublicKeyRequest | GetPublicKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPublicKeyResponse, GetPublicKeyErrorBody]:
        """Gets information for the specified public key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPublicKeyRequest | GetPublicKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPublicKeyResponse],
            error_mapper=get_public_key_error_mapper,
            request_options=request_options,
        )

    def get_room(
        self,
        *,
        body: GetRoomRequest | GetRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoomResponse, GetRoomErrorBody]:
        """Gets the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetRoomRequest | GetRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRoomResponse],
            error_mapper=get_room_error_mapper,
            request_options=request_options,
        )

    def get_stage(
        self,
        *,
        body: GetStageRequest | GetStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStageResponse, GetStageErrorBody]:
        """Gets information for the specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStageRequest | GetStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStageResponse],
            error_mapper=get_stage_error_mapper,
            request_options=request_options,
        )

    def get_stage_session(
        self,
        *,
        body: GetStageSessionRequest | GetStageSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStageSessionResponse, GetStageSessionErrorBody]:
        """Gets information for the specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetStageSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStageSessionRequest | GetStageSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStageSessionResponse],
            error_mapper=get_stage_session_error_mapper,
            request_options=request_options,
        )

    def get_storage_configuration(
        self,
        *,
        body: GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStorageConfigurationResponse, GetStorageConfigurationErrorBody]:
        """Gets the storage configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/GetStorageConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStorageConfigurationResponse],
            error_mapper=get_storage_configuration_error_mapper,
            request_options=request_options,
        )

    def import_public_key(
        self,
        *,
        body: ImportPublicKeyRequest | ImportPublicKeyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportPublicKeyResponse, ImportPublicKeyErrorBody]:
        """Import a public key to be used for signing stage participant tokens.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ImportPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportPublicKeyRequest | ImportPublicKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ImportPublicKeyResponse],
            error_mapper=import_public_key_error_mapper,
            request_options=request_options,
        )

    def insert_ad_break(
        self,
        *,
        body: InsertAdBreakRequest | InsertAdBreakRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InsertAdBreakResponse, InsertAdBreakErrorBody]:
        """Inserts an ad marker in the playlist for the specified channel and duration using the ad configuration
        associated with the channel. Note: AWS Elemental MediaTailor (EMT), the service that handles ad requests,
        provides CloudWatch metrics to help you monitor the success or failure of each InsertAdBreak operation. See
        Monitoring AWS Elemental MediaTailor with Amazon CloudWatch metrics in the AWS Elemental MediaTailor User Guide
        for details on available metrics.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/InsertAdBreak"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InsertAdBreakRequest | InsertAdBreakRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InsertAdBreakResponse],
            error_mapper=insert_ad_break_error_mapper,
            request_options=request_options,
        )

    def list_ad_configurations(
        self,
        *,
        body: ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAdConfigurationsResponse, ListAdConfigurationsErrorBody]:
        """Gets summary information about all ad configurations in your account, in the AWS region where the API request
        is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListAdConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAdConfigurationsResponse],
            error_mapper=list_ad_configurations_error_mapper,
            request_options=request_options,
        )

    def list_compositions(
        self,
        *,
        body: ListCompositionsRequest | ListCompositionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCompositionsResponse, ListCompositionsErrorBody]:
        """Gets summary information about all Compositions in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListCompositions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListCompositionsRequest | ListCompositionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCompositionsResponse],
            error_mapper=list_compositions_error_mapper,
            request_options=request_options,
        )

    def list_encoder_configurations(
        self,
        *,
        body: ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEncoderConfigurationsResponse, ListEncoderConfigurationsErrorBody]:
        """Gets summary information about all EncoderConfigurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListEncoderConfigurations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEncoderConfigurationsResponse],
            error_mapper=list_encoder_configurations_error_mapper,
            request_options=request_options,
        )

    def list_failover_slate_configurations(
        self,
        *,
        body: ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFailoverSlateConfigurationsResponse, ListFailoverSlateConfigurationsErrorBody]:
        """Gets summary information about all failover slate configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListFailoverSlateConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFailoverSlateConfigurationsResponse],
            error_mapper=list_failover_slate_configurations_error_mapper,
            request_options=request_options,
        )

    def list_ingest_configurations(
        self,
        *,
        body: ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIngestConfigurationsResponse, ListIngestConfigurationsErrorBody]:
        """Lists all IngestConfigurations in your account, in the AWS region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListIngestConfigurations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIngestConfigurationsResponse],
            error_mapper=list_ingest_configurations_error_mapper,
            request_options=request_options,
        )

    def list_logging_configurations(
        self,
        *,
        body: ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLoggingConfigurationsResponse, ListLoggingConfigurationsErrorBody]:
        """Gets summary information about all your logging configurations in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListLoggingConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLoggingConfigurationsResponse],
            error_mapper=list_logging_configurations_error_mapper,
            request_options=request_options,
        )

    def list_participant_events(
        self,
        *,
        body: ListParticipantEventsRequest | ListParticipantEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListParticipantEventsResponse, ListParticipantEventsErrorBody]:
        """Lists events for a specified participant that occurred during a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListParticipantEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListParticipantEventsRequest | ListParticipantEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListParticipantEventsResponse],
            error_mapper=list_participant_events_error_mapper,
            request_options=request_options,
        )

    def list_participant_replicas(
        self,
        *,
        body: ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListParticipantReplicasResponse, ListParticipantReplicasErrorBody]:
        """Lists all the replicas for a participant from a source stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListParticipantReplicas"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListParticipantReplicasResponse],
            error_mapper=list_participant_replicas_error_mapper,
            request_options=request_options,
        )

    def list_participants(
        self,
        *,
        body: ListParticipantsRequest | ListParticipantsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListParticipantsResponse, ListParticipantsErrorBody]:
        """Lists all participants in a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListParticipants"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListParticipantsRequest | ListParticipantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListParticipantsResponse],
            error_mapper=list_participants_error_mapper,
            request_options=request_options,
        )

    def list_playback_restriction_policies(
        self,
        *,
        body: ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPlaybackRestrictionPoliciesResponse, ListPlaybackRestrictionPoliciesErrorBody]:
        """Gets summary information about playback restriction policies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListPlaybackRestrictionPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPlaybackRestrictionPoliciesResponse],
            error_mapper=list_playback_restriction_policies_error_mapper,
            request_options=request_options,
        )

    def list_public_keys(
        self,
        *,
        body: ListPublicKeysRequest | ListPublicKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPublicKeysResponse, ListPublicKeysErrorBody]:
        """Gets summary information about all public keys in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListPublicKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPublicKeysRequest | ListPublicKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPublicKeysResponse],
            error_mapper=list_public_keys_error_mapper,
            request_options=request_options,
        )

    def list_rooms(
        self,
        *,
        body: ListRoomsRequest | ListRoomsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoomsResponse, ListRoomsErrorBody]:
        """Gets summary information about all your rooms in the AWS region where the API request is processed. Results
        are sorted in descending order of updateTime.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListRooms"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListRoomsRequest | ListRoomsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRoomsResponse],
            error_mapper=list_rooms_error_mapper,
            request_options=request_options,
        )

    def list_stage_sessions(
        self,
        *,
        body: ListStageSessionsRequest | ListStageSessionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStageSessionsResponse, ListStageSessionsErrorBody]:
        """Gets all sessions for a specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListStageSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStageSessionsRequest | ListStageSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStageSessionsResponse],
            error_mapper=list_stage_sessions_error_mapper,
            request_options=request_options,
        )

    def list_stages(
        self,
        *,
        body: ListStagesRequest | ListStagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStagesResponse, ListStagesErrorBody]:
        """Gets summary information about all stages in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListStages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStagesRequest | ListStagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStagesResponse],
            error_mapper=list_stages_error_mapper,
            request_options=request_options,
        )

    def list_storage_configurations(
        self,
        *,
        body: ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStorageConfigurationsResponse, ListStorageConfigurationsErrorBody]:
        """Gets summary information about all storage configurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListStorageConfigurations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStorageConfigurationsResponse],
            error_mapper=list_storage_configurations_error_mapper,
            request_options=request_options,
        )

    def revoke_connection_token(
        self,
        *,
        body: RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RevokeConnectionTokenErrorBody]:
        """Revokes the specified connection token so that it can no longer connect to a stage. This operation
        disconnects any participant currently connected with the revoked token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/RevokeConnectionToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=revoke_connection_token_error_mapper,
            request_options=request_options,
        )

    def send_event(
        self,
        *,
        body: SendEventRequest | SendEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendEventResponse, SendEventErrorBody]:
        """Sends an event to a room. Use this within your application’s business logic to send events to clients of a
        room; e.g., to notify clients to change the way the chat UI is rendered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/SendEvent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SendEventRequest | SendEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendEventResponse],
            error_mapper=send_event_error_mapper,
            request_options=request_options,
        )

    def start_composition(
        self,
        *,
        body: StartCompositionRequest | StartCompositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCompositionResponse, StartCompositionErrorBody]:
        """Starts a Composition from a stage based on the configuration provided in the request. A Composition is an
        ephemeral resource that exists after this operation returns successfully. Composition stops and the resource is
        deleted: When StopComposition is called. After a 1-minute timeout, when all participants are disconnected from
        the stage. After a 1-minute timeout, if there are no participants in the stage when StartComposition is called.
        When broadcasting to the IVS channel fails and all retries are exhausted. When broadcasting is disconnected and
        all attempts to reconnect are exhausted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/StartComposition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartCompositionRequest | StartCompositionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartCompositionResponse],
            error_mapper=start_composition_error_mapper,
            request_options=request_options,
        )

    def start_participant_replication(
        self,
        *,
        body: StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartParticipantReplicationResponse, StartParticipantReplicationErrorBody]:
        """Starts replicating a publishing participant from a source stage to a destination stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/StartParticipantReplication"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartParticipantReplicationResponse],
            error_mapper=start_participant_replication_error_mapper,
            request_options=request_options,
        )

    def stop_composition(
        self,
        *,
        body: StopCompositionRequest | StopCompositionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopCompositionErrorBody]:
        """Stops and deletes a Composition resource. Any broadcast from the Composition resource is stopped.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/StopComposition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopCompositionRequest | StopCompositionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_composition_error_mapper,
            request_options=request_options,
        )

    def stop_participant_replication(
        self,
        *,
        body: StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopParticipantReplicationResponse, StopParticipantReplicationErrorBody]:
        """Stops a replicated participant session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/StopParticipantReplication"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopParticipantReplicationResponse],
            error_mapper=stop_participant_replication_error_mapper,
            request_options=request_options,
        )

    def update_ad_configuration(
        self,
        *,
        body: UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAdConfigurationResponse, UpdateAdConfigurationErrorBody]:
        """Updates a specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAdConfigurationResponse],
            error_mapper=update_ad_configuration_error_mapper,
            request_options=request_options,
        )

    def update_failover_slate_configuration(
        self,
        *,
        body: UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFailoverSlateConfigurationResponse, UpdateFailoverSlateConfigurationErrorBody]:
        """Updates a specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFailoverSlateConfigurationResponse],
            error_mapper=update_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    def update_ingest_configuration(
        self,
        *,
        body: UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIngestConfigurationResponse, UpdateIngestConfigurationErrorBody]:
        """Updates a specified IngestConfiguration. Only the stage ARN attached to the IngestConfiguration can be
        updated. An IngestConfiguration that is active cannot be updated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/UpdateIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIngestConfigurationResponse],
            error_mapper=update_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    def update_logging_configuration(
        self,
        *,
        body: UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLoggingConfigurationResponse, UpdateLoggingConfigurationErrorBody]:
        """Updates a specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/UpdateLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateLoggingConfigurationResponse],
            error_mapper=update_logging_configuration_error_mapper,
            request_options=request_options,
        )

    def update_playback_restriction_policy(
        self,
        *,
        body: UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePlaybackRestrictionPolicyResponse, UpdatePlaybackRestrictionPolicyErrorBody]:
        """Updates a specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdatePlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePlaybackRestrictionPolicyResponse],
            error_mapper=update_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    def update_room(
        self,
        *,
        body: UpdateRoomRequest | UpdateRoomRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRoomResponse, UpdateRoomErrorBody]:
        """Updates a room’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/UpdateRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateRoomRequest | UpdateRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRoomResponse],
            error_mapper=update_room_error_mapper,
            request_options=request_options,
        )

    def update_stage(
        self,
        *,
        body: UpdateStageRequest | UpdateStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStageResponse, UpdateStageErrorBody]:
        """Updates a stage’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/UpdateStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateStageRequest | UpdateStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateStageResponse],
            error_mapper=update_stage_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_ad_configuration(
        self,
        *,
        body: CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAdConfigurationResponse, CreateAdConfigurationErrorBody]:
        """Creates a new ad configuration to be used for server-side ad insertion.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAdConfigurationResponse],
            error_mapper=create_ad_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_chat_token(
        self,
        *,
        body: CreateChatTokenRequest | CreateChatTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateChatTokenResponse, CreateChatTokenErrorBody]:
        """Creates an encrypted token that is used by a chat participant to establish an individual WebSocket chat
        connection to a room. When the token is used to connect to chat, the connection is valid for the session
        duration specified in the request. The token becomes invalid at the token-expiration timestamp included in the
        response. Use the capabilities field to permit an end user to send messages or moderate a room. The attributes
        field securely attaches structured data to the chat session; the data is included within each message sent by
        the end user and received by other participants in the room. Common use cases for attributes include passing
        end-user profile data like an icon, display name, colors, badges, and other display features. Encryption keys
        are owned by Amazon IVS Chat and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateChatToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateChatTokenRequest | CreateChatTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateChatTokenResponse],
            error_mapper=create_chat_token_error_mapper,
            request_options=request_options,
        )

    async def create_encoder_configuration(
        self,
        *,
        body: CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEncoderConfigurationResponse, CreateEncoderConfigurationErrorBody]:
        """Creates an EncoderConfiguration object.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateEncoderConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEncoderConfigurationResponse],
            error_mapper=create_encoder_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_failover_slate_configuration(
        self,
        *,
        body: CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFailoverSlateConfigurationResponse, CreateFailoverSlateConfigurationErrorBody]:
        """Creates a new failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreateFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFailoverSlateConfigurationResponse],
            error_mapper=create_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_ingest_configuration(
        self,
        *,
        body: CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIngestConfigurationResponse, CreateIngestConfigurationErrorBody]:
        """Creates a new IngestConfiguration resource, used to specify the ingest protocol for a stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIngestConfigurationResponse],
            error_mapper=create_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_logging_configuration(
        self,
        *,
        body: CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLoggingConfigurationResponse, CreateLoggingConfigurationErrorBody]:
        """Creates a logging configuration that allows clients to store and record sent messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLoggingConfigurationResponse],
            error_mapper=create_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_participant_token(
        self,
        *,
        body: CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateParticipantTokenResponse, CreateParticipantTokenErrorBody]:
        """Creates an additional token for a specified stage. This can be done after stage creation or when tokens
        expire. Tokens always are scoped to the stage for which they are created. Encryption keys are owned by Amazon
        IVS and never used directly by your application.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateParticipantToken"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateParticipantTokenResponse],
            error_mapper=create_participant_token_error_mapper,
            request_options=request_options,
        )

    async def create_playback_restriction_policy(
        self,
        *,
        body: CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePlaybackRestrictionPolicyResponse, CreatePlaybackRestrictionPolicyErrorBody]:
        """Creates a new playback restriction policy, for constraining playback by countries and/or origins.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/CreatePlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePlaybackRestrictionPolicyResponse],
            error_mapper=create_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    async def create_room(
        self,
        *,
        body: CreateRoomRequest | CreateRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoomResponse, CreateRoomErrorBody]:
        """Creates a room that allows clients to connect and pass messages.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/CreateRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateRoomRequest | CreateRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRoomResponse],
            error_mapper=create_room_error_mapper,
            request_options=request_options,
        )

    async def create_stage(
        self,
        *,
        body: CreateStageRequest | CreateStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStageResponse, CreateStageErrorBody]:
        """Creates a new stage (and optionally participant tokens).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/CreateStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStageRequest | CreateStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStageResponse],
            error_mapper=create_stage_error_mapper,
            request_options=request_options,
        )

    async def create_storage_configuration(
        self,
        *,
        body: CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStorageConfigurationResponse, CreateStorageConfigurationErrorBody]:
        """Creates a new storage configuration, used to enable recording to Amazon S3. When a StorageConfiguration is
        created, IVS will modify the S3 bucketPolicy of the provided bucket. This will ensure that IVS has sufficient
        permissions to write content to the provided bucket.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/CreateStorageConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStorageConfigurationResponse],
            error_mapper=create_storage_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_ad_configuration(
        self,
        *,
        body: DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteAdConfigurationErrorBody]:
        """Deletes the specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_ad_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_encoder_configuration(
        self,
        *,
        body: DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteEncoderConfigurationErrorBody]:
        """Deletes an EncoderConfiguration resource. Ensures that no Compositions are using this template; otherwise,
        returns an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/DeleteEncoderConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_encoder_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_failover_slate_configuration(
        self,
        *,
        body: DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteFailoverSlateConfigurationErrorBody]:
        """Deletes the specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeleteFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_ingest_configuration(
        self,
        *,
        body: DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIngestConfigurationErrorBody]:
        """Deletes a specified IngestConfiguration, so it can no longer be used to broadcast. An IngestConfiguration
        cannot be deleted if the publisher is actively streaming to a stage, unless force is set to true.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/DeleteIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_logging_configuration(
        self,
        *,
        body: DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteLoggingConfigurationErrorBody]:
        """Deletes the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_message(
        self,
        *,
        body: DeleteMessageRequest | DeleteMessageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMessageResponse, DeleteMessageErrorBody]:
        """Sends an event to a specific room which directs clients to delete a specific message; that is, unrender it
        from view and delete it from the client’s chat history. This event’s EventName is aws:DELETE_MESSAGE. This
        replicates the DeleteMessage WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteMessage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteMessageRequest | DeleteMessageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteMessageResponse],
            error_mapper=delete_message_error_mapper,
            request_options=request_options,
        )

    async def delete_playback_restriction_policy(
        self,
        *,
        body: DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeletePlaybackRestrictionPolicyErrorBody]:
        """Deletes the specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/DeletePlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_public_key(
        self,
        *,
        body: DeletePublicKeyRequest | DeletePublicKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeletePublicKeyErrorBody]:
        """Deletes the specified public key used to sign stage participant tokens. This invalidates future participant
        tokens generated using the key pair’s private key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/DeletePublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePublicKeyRequest | DeletePublicKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_public_key_error_mapper,
            request_options=request_options,
        )

    async def delete_room(
        self,
        *,
        body: DeleteRoomRequest | DeleteRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteRoomErrorBody]:
        """Deletes the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DeleteRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteRoomRequest | DeleteRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_room_error_mapper,
            request_options=request_options,
        )

    async def delete_stage(
        self,
        *,
        body: DeleteStageRequest | DeleteStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteStageErrorBody]:
        """Shuts down and deletes the specified stage (disconnecting all participants). This operation also removes the
        stageArn from the associated IngestConfiguration, if there are participants using the IngestConfiguration to
        publish to the stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/DeleteStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStageRequest | DeleteStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_stage_error_mapper,
            request_options=request_options,
        )

    async def delete_storage_configuration(
        self,
        *,
        body: DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteStorageConfigurationErrorBody]:
        """Deletes the storage configuration for the specified ARN. If you try to delete a storage configuration that is
        used by a Composition, you will get an error (409 ConflictException). To avoid this, for all Compositions that
        reference the storage configuration, first use StopComposition and wait for it to complete, then use
        DeleteStorageConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/DeleteStorageConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_storage_configuration_error_mapper,
            request_options=request_options,
        )

    async def disconnect_participant(
        self,
        *,
        body: DisconnectParticipantRequest | DisconnectParticipantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisconnectParticipantErrorBody]:
        """Disconnects a specified participant from a specified stage. If the participant is publishing using an
        IngestConfiguration, DisconnectParticipant also updates the stageArn in the IngestConfiguration to be an empty
        string.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/DisconnectParticipant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisconnectParticipantRequest | DisconnectParticipantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disconnect_participant_error_mapper,
            request_options=request_options,
        )

    async def disconnect_user(
        self,
        *,
        body: DisconnectUserRequest | DisconnectUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisconnectUserErrorBody]:
        """Disconnects all connections using a specified user ID from a room. This replicates the DisconnectUser
        WebSocket operation in the Amazon IVS Chat Messaging API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/DisconnectUser"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisconnectUserRequest | DisconnectUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disconnect_user_error_mapper,
            request_options=request_options,
        )

    async def get_ad_configuration(
        self,
        *,
        body: GetAdConfigurationRequest | GetAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAdConfigurationResponse, GetAdConfigurationErrorBody]:
        """Gets the ad configuration represented by the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetAdConfigurationRequest | GetAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAdConfigurationResponse],
            error_mapper=get_ad_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_composition(
        self,
        *,
        body: GetCompositionRequest | GetCompositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCompositionResponse, GetCompositionErrorBody]:
        """Get information about the specified Composition resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetComposition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetCompositionRequest | GetCompositionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCompositionResponse],
            error_mapper=get_composition_error_mapper,
            request_options=request_options,
        )

    async def get_encoder_configuration(
        self,
        *,
        body: GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEncoderConfigurationResponse, GetEncoderConfigurationErrorBody]:
        """Gets information about the specified EncoderConfiguration resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/GetEncoderConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEncoderConfigurationResponse],
            error_mapper=get_encoder_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_failover_slate_configuration(
        self,
        *,
        body: GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFailoverSlateConfigurationResponse, GetFailoverSlateConfigurationErrorBody]:
        """Gets the failover slate configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFailoverSlateConfigurationResponse],
            error_mapper=get_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_ingest_configuration(
        self,
        *,
        body: GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIngestConfigurationResponse, GetIngestConfigurationErrorBody]:
        """Gets information about the specified IngestConfiguration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/GetIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIngestConfigurationResponse],
            error_mapper=get_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_logging_configuration(
        self,
        *,
        body: GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLoggingConfigurationResponse, GetLoggingConfigurationErrorBody]:
        """Gets the specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLoggingConfigurationResponse],
            error_mapper=get_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_participant(
        self,
        *,
        body: GetParticipantRequest | GetParticipantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetParticipantResponse, GetParticipantErrorBody]:
        """Gets information about the specified participant token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetParticipant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetParticipantRequest | GetParticipantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetParticipantResponse],
            error_mapper=get_participant_error_mapper,
            request_options=request_options,
        )

    async def get_playback_restriction_policy(
        self,
        *,
        body: GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPlaybackRestrictionPolicyResponse, GetPlaybackRestrictionPolicyErrorBody]:
        """Gets the specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/GetPlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPlaybackRestrictionPolicyResponse],
            error_mapper=get_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    async def get_public_key(
        self,
        *,
        body: GetPublicKeyRequest | GetPublicKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPublicKeyResponse, GetPublicKeyErrorBody]:
        """Gets information for the specified public key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetPublicKeyRequest | GetPublicKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPublicKeyResponse],
            error_mapper=get_public_key_error_mapper,
            request_options=request_options,
        )

    async def get_room(
        self,
        *,
        body: GetRoomRequest | GetRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoomResponse, GetRoomErrorBody]:
        """Gets the specified room.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/GetRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetRoomRequest | GetRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRoomResponse],
            error_mapper=get_room_error_mapper,
            request_options=request_options,
        )

    async def get_stage(
        self,
        *,
        body: GetStageRequest | GetStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStageResponse, GetStageErrorBody]:
        """Gets information for the specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStageRequest | GetStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStageResponse],
            error_mapper=get_stage_error_mapper,
            request_options=request_options,
        )

    async def get_stage_session(
        self,
        *,
        body: GetStageSessionRequest | GetStageSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStageSessionResponse, GetStageSessionErrorBody]:
        """Gets information for the specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/GetStageSession"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStageSessionRequest | GetStageSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStageSessionResponse],
            error_mapper=get_stage_session_error_mapper,
            request_options=request_options,
        )

    async def get_storage_configuration(
        self,
        *,
        body: GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStorageConfigurationResponse, GetStorageConfigurationErrorBody]:
        """Gets the storage configuration for the specified ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/GetStorageConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStorageConfigurationResponse],
            error_mapper=get_storage_configuration_error_mapper,
            request_options=request_options,
        )

    async def import_public_key(
        self,
        *,
        body: ImportPublicKeyRequest | ImportPublicKeyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportPublicKeyResponse, ImportPublicKeyErrorBody]:
        """Import a public key to be used for signing stage participant tokens.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ImportPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportPublicKeyRequest | ImportPublicKeyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ImportPublicKeyResponse],
            error_mapper=import_public_key_error_mapper,
            request_options=request_options,
        )

    async def insert_ad_break(
        self,
        *,
        body: InsertAdBreakRequest | InsertAdBreakRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InsertAdBreakResponse, InsertAdBreakErrorBody]:
        """Inserts an ad marker in the playlist for the specified channel and duration using the ad configuration
        associated with the channel. Note: AWS Elemental MediaTailor (EMT), the service that handles ad requests,
        provides CloudWatch metrics to help you monitor the success or failure of each InsertAdBreak operation. See
        Monitoring AWS Elemental MediaTailor with Amazon CloudWatch metrics in the AWS Elemental MediaTailor User Guide
        for details on available metrics.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/InsertAdBreak"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InsertAdBreakRequest | InsertAdBreakRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InsertAdBreakResponse],
            error_mapper=insert_ad_break_error_mapper,
            request_options=request_options,
        )

    async def list_ad_configurations(
        self,
        *,
        body: ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAdConfigurationsResponse, ListAdConfigurationsErrorBody]:
        """Gets summary information about all ad configurations in your account, in the AWS region where the API request
        is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListAdConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAdConfigurationsResponse],
            error_mapper=list_ad_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_compositions(
        self,
        *,
        body: ListCompositionsRequest | ListCompositionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCompositionsResponse, ListCompositionsErrorBody]:
        """Gets summary information about all Compositions in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListCompositions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListCompositionsRequest | ListCompositionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCompositionsResponse],
            error_mapper=list_compositions_error_mapper,
            request_options=request_options,
        )

    async def list_encoder_configurations(
        self,
        *,
        body: ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEncoderConfigurationsResponse, ListEncoderConfigurationsErrorBody]:
        """Gets summary information about all EncoderConfigurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListEncoderConfigurations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEncoderConfigurationsResponse],
            error_mapper=list_encoder_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_failover_slate_configurations(
        self,
        *,
        body: ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFailoverSlateConfigurationsResponse, ListFailoverSlateConfigurationsErrorBody]:
        """Gets summary information about all failover slate configurations in your account, in the Amazon Web Services
        region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListFailoverSlateConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFailoverSlateConfigurationsResponse],
            error_mapper=list_failover_slate_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_ingest_configurations(
        self,
        *,
        body: ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIngestConfigurationsResponse, ListIngestConfigurationsErrorBody]:
        """Lists all IngestConfigurations in your account, in the AWS region where the API request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListIngestConfigurations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIngestConfigurationsResponse],
            error_mapper=list_ingest_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_logging_configurations(
        self,
        *,
        body: ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLoggingConfigurationsResponse, ListLoggingConfigurationsErrorBody]:
        """Gets summary information about all your logging configurations in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListLoggingConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLoggingConfigurationsResponse],
            error_mapper=list_logging_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_participant_events(
        self,
        *,
        body: ListParticipantEventsRequest | ListParticipantEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListParticipantEventsResponse, ListParticipantEventsErrorBody]:
        """Lists events for a specified participant that occurred during a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListParticipantEvents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListParticipantEventsRequest | ListParticipantEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListParticipantEventsResponse],
            error_mapper=list_participant_events_error_mapper,
            request_options=request_options,
        )

    async def list_participant_replicas(
        self,
        *,
        body: ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListParticipantReplicasResponse, ListParticipantReplicasErrorBody]:
        """Lists all the replicas for a participant from a source stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListParticipantReplicas"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListParticipantReplicasResponse],
            error_mapper=list_participant_replicas_error_mapper,
            request_options=request_options,
        )

    async def list_participants(
        self,
        *,
        body: ListParticipantsRequest | ListParticipantsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListParticipantsResponse, ListParticipantsErrorBody]:
        """Lists all participants in a specified stage session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListParticipants"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListParticipantsRequest | ListParticipantsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListParticipantsResponse],
            error_mapper=list_participants_error_mapper,
            request_options=request_options,
        )

    async def list_playback_restriction_policies(
        self,
        *,
        body: ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPlaybackRestrictionPoliciesResponse, ListPlaybackRestrictionPoliciesErrorBody]:
        """Gets summary information about playback restriction policies.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListPlaybackRestrictionPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPlaybackRestrictionPoliciesResponse],
            error_mapper=list_playback_restriction_policies_error_mapper,
            request_options=request_options,
        )

    async def list_public_keys(
        self,
        *,
        body: ListPublicKeysRequest | ListPublicKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPublicKeysResponse, ListPublicKeysErrorBody]:
        """Gets summary information about all public keys in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListPublicKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPublicKeysRequest | ListPublicKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPublicKeysResponse],
            error_mapper=list_public_keys_error_mapper,
            request_options=request_options,
        )

    async def list_rooms(
        self,
        *,
        body: ListRoomsRequest | ListRoomsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoomsResponse, ListRoomsErrorBody]:
        """Gets summary information about all your rooms in the AWS region where the API request is processed. Results
        are sorted in descending order of updateTime.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/ListRooms"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListRoomsRequest | ListRoomsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRoomsResponse],
            error_mapper=list_rooms_error_mapper,
            request_options=request_options,
        )

    async def list_stage_sessions(
        self,
        *,
        body: ListStageSessionsRequest | ListStageSessionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStageSessionsResponse, ListStageSessionsErrorBody]:
        """Gets all sessions for a specified stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListStageSessions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStageSessionsRequest | ListStageSessionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStageSessionsResponse],
            error_mapper=list_stage_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_stages(
        self,
        *,
        body: ListStagesRequest | ListStagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStagesResponse, ListStagesErrorBody]:
        """Gets summary information about all stages in your account, in the AWS region where the API request is
        processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/ListStages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStagesRequest | ListStagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStagesResponse],
            error_mapper=list_stages_error_mapper,
            request_options=request_options,
        )

    async def list_storage_configurations(
        self,
        *,
        body: ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStorageConfigurationsResponse, ListStorageConfigurationsErrorBody]:
        """Gets summary information about all storage configurations in your account, in the AWS region where the API
        request is processed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/ListStorageConfigurations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStorageConfigurationsResponse],
            error_mapper=list_storage_configurations_error_mapper,
            request_options=request_options,
        )

    async def revoke_connection_token(
        self,
        *,
        body: RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RevokeConnectionTokenErrorBody]:
        """Revokes the specified connection token so that it can no longer connect to a stage. This operation
        disconnects any participant currently connected with the revoked token.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/RevokeConnectionToken"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=revoke_connection_token_error_mapper,
            request_options=request_options,
        )

    async def send_event(
        self,
        *,
        body: SendEventRequest | SendEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendEventResponse, SendEventErrorBody]:
        """Sends an event to a room. Use this within your application’s business logic to send events to clients of a
        room; e.g., to notify clients to change the way the chat UI is rendered.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/SendEvent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SendEventRequest | SendEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendEventResponse],
            error_mapper=send_event_error_mapper,
            request_options=request_options,
        )

    async def start_composition(
        self,
        *,
        body: StartCompositionRequest | StartCompositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCompositionResponse, StartCompositionErrorBody]:
        """Starts a Composition from a stage based on the configuration provided in the request. A Composition is an
        ephemeral resource that exists after this operation returns successfully. Composition stops and the resource is
        deleted: When StopComposition is called. After a 1-minute timeout, when all participants are disconnected from
        the stage. After a 1-minute timeout, if there are no participants in the stage when StartComposition is called.
        When broadcasting to the IVS channel fails and all retries are exhausted. When broadcasting is disconnected and
        all attempts to reconnect are exhausted.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/StartComposition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartCompositionRequest | StartCompositionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartCompositionResponse],
            error_mapper=start_composition_error_mapper,
            request_options=request_options,
        )

    async def start_participant_replication(
        self,
        *,
        body: StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartParticipantReplicationResponse, StartParticipantReplicationErrorBody]:
        """Starts replicating a publishing participant from a source stage to a destination stage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/StartParticipantReplication"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartParticipantReplicationResponse],
            error_mapper=start_participant_replication_error_mapper,
            request_options=request_options,
        )

    async def stop_composition(
        self,
        *,
        body: StopCompositionRequest | StopCompositionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopCompositionErrorBody]:
        """Stops and deletes a Composition resource. Any broadcast from the Composition resource is stopped.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/StopComposition"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopCompositionRequest | StopCompositionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_composition_error_mapper,
            request_options=request_options,
        )

    async def stop_participant_replication(
        self,
        *,
        body: StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopParticipantReplicationResponse, StopParticipantReplicationErrorBody]:
        """Stops a replicated participant session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/StopParticipantReplication"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopParticipantReplicationResponse],
            error_mapper=stop_participant_replication_error_mapper,
            request_options=request_options,
        )

    async def update_ad_configuration(
        self,
        *,
        body: UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateAdConfigurationResponse, UpdateAdConfigurationErrorBody]:
        """Updates a specified ad configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateAdConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAdConfigurationResponse],
            error_mapper=update_ad_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_failover_slate_configuration(
        self,
        *,
        body: UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFailoverSlateConfigurationResponse, UpdateFailoverSlateConfigurationErrorBody]:
        """Updates a specified failover slate configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdateFailoverSlateConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFailoverSlateConfigurationResponse],
            error_mapper=update_failover_slate_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_ingest_configuration(
        self,
        *,
        body: UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIngestConfigurationResponse, UpdateIngestConfigurationErrorBody]:
        """Updates a specified IngestConfiguration. Only the stage ARN attached to the IngestConfiguration can be
        updated. An IngestConfiguration that is active cannot be updated.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api(
                "/UpdateIngestConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIngestConfigurationResponse],
            error_mapper=update_ingest_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_logging_configuration(
        self,
        *,
        body: UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateLoggingConfigurationResponse, UpdateLoggingConfigurationErrorBody]:
        """Updates a specified logging configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/UpdateLoggingConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateLoggingConfigurationResponse],
            error_mapper=update_logging_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_playback_restriction_policy(
        self,
        *,
        body: UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePlaybackRestrictionPolicyResponse, UpdatePlaybackRestrictionPolicyErrorBody]:
        """Updates a specified playback restriction policy.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/UpdatePlaybackRestrictionPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePlaybackRestrictionPolicyResponse],
            error_mapper=update_playback_restriction_policy_error_mapper,
            request_options=request_options,
        )

    async def update_room(
        self,
        *,
        body: UpdateRoomRequest | UpdateRoomRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRoomResponse, UpdateRoomErrorBody]:
        """Updates a room’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/UpdateRoom"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateRoomRequest | UpdateRoomRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRoomResponse],
            error_mapper=update_room_error_mapper,
            request_options=request_options,
        )

    async def update_stage(
        self,
        *,
        body: UpdateStageRequest | UpdateStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStageResponse, UpdateStageErrorBody]:
        """Updates a stage’s configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_interactive_video_service_operations_api("/UpdateStage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateStageRequest | UpdateStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateStageResponse],
            error_mapper=update_stage_error_mapper,
            request_options=request_options,
        )
