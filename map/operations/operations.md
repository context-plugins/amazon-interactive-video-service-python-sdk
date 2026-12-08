<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_interactive_video_service/apis/operations.py` · 67 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_ad_configuration

- **Route**: `POST /CreateAdConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ad_configuration(*, body: CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAdConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateAdConfigurationResponse, CreateAdConfigurationErrorBody]`
- **Error**: `CreateAdConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateAdConfigurationRequest` | `amazon_interactive_video_service/models/create_ad_configuration_request.py` |
| `CreateAdConfigurationRequestDict` | `amazon_interactive_video_service/models/create_ad_configuration_request.py` |
| `CreateAdConfigurationResponse` | `amazon_interactive_video_service/models/create_ad_configuration_response.py` |
| `CreateAdConfigurationErrorBody` | `amazon_interactive_video_service/errors/create_ad_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.create_chat_token

- **Route**: `POST /CreateChatToken`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_chat_token(*, body: CreateChatTokenRequest | CreateChatTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateChatTokenResponse`
- **Returns (raw)**: `ApiResult[CreateChatTokenResponse, CreateChatTokenErrorBody]`
- **Error**: `CreateChatTokenErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateChatTokenRequest` | `amazon_interactive_video_service/models/create_chat_token_request.py` |
| `CreateChatTokenRequestDict` | `amazon_interactive_video_service/models/create_chat_token_request.py` |
| `CreateChatTokenResponse` | `amazon_interactive_video_service/models/create_chat_token_response.py` |
| `CreateChatTokenErrorBody` | `amazon_interactive_video_service/errors/create_chat_token_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |

### client.operations.create_encoder_configuration

- **Route**: `POST /CreateEncoderConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def create_encoder_configuration(*, body: CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateEncoderConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateEncoderConfigurationResponse, CreateEncoderConfigurationErrorBody]`
- **Error**: `CreateEncoderConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateEncoderConfigurationRequest` | `amazon_interactive_video_service/models/create_encoder_configuration_request.py` |
| `CreateEncoderConfigurationRequestDict` | `amazon_interactive_video_service/models/create_encoder_configuration_request.py` |
| `CreateEncoderConfigurationResponse` | `amazon_interactive_video_service/models/create_encoder_configuration_response.py` |
| `CreateEncoderConfigurationErrorBody` | `amazon_interactive_video_service/errors/create_encoder_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.create_failover_slate_configuration

- **Route**: `POST /CreateFailoverSlateConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_failover_slate_configuration(*, body: CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFailoverSlateConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateFailoverSlateConfigurationResponse, CreateFailoverSlateConfigurationErrorBody]`
- **Error**: `CreateFailoverSlateConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateFailoverSlateConfigurationRequest` | `amazon_interactive_video_service/models/create_failover_slate_configuration_request.py` |
| `CreateFailoverSlateConfigurationRequestDict` | `amazon_interactive_video_service/models/create_failover_slate_configuration_request.py` |
| `CreateFailoverSlateConfigurationResponse` | `amazon_interactive_video_service/models/create_failover_slate_configuration_response.py` |
| `CreateFailoverSlateConfigurationErrorBody` | `amazon_interactive_video_service/errors/create_failover_slate_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.create_ingest_configuration

- **Route**: `POST /CreateIngestConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def create_ingest_configuration(*, body: CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateIngestConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateIngestConfigurationResponse, CreateIngestConfigurationErrorBody]`
- **Error**: `CreateIngestConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateIngestConfigurationRequest` | `amazon_interactive_video_service/models/create_ingest_configuration_request.py` |
| `CreateIngestConfigurationRequestDict` | `amazon_interactive_video_service/models/create_ingest_configuration_request.py` |
| `CreateIngestConfigurationResponse` | `amazon_interactive_video_service/models/create_ingest_configuration_response.py` |
| `CreateIngestConfigurationErrorBody` | `amazon_interactive_video_service/errors/create_ingest_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.create_logging_configuration

- **Route**: `POST /CreateLoggingConfiguration`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_logging_configuration(*, body: CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateLoggingConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateLoggingConfigurationResponse, CreateLoggingConfigurationErrorBody]`
- **Error**: `CreateLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatServiceQuotaExceededException` [402] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `IvschatConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateLoggingConfigurationRequest` | `amazon_interactive_video_service/models/create_logging_configuration_request.py` |
| `CreateLoggingConfigurationRequestDict` | `amazon_interactive_video_service/models/create_logging_configuration_request.py` |
| `CreateLoggingConfigurationResponse` | `amazon_interactive_video_service/models/create_logging_configuration_response.py` |
| `CreateLoggingConfigurationErrorBody` | `amazon_interactive_video_service/errors/create_logging_configuration_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatServiceQuotaExceededException` | `amazon_interactive_video_service/models/ivschat_service_quota_exceeded_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |
| `IvschatConflictException` | `amazon_interactive_video_service/models/ivschat_conflict_exception.py` |

### client.operations.create_participant_token

- **Route**: `POST /CreateParticipantToken`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def create_participant_token(*, body: CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateParticipantTokenResponse`
- **Returns (raw)**: `ApiResult[CreateParticipantTokenResponse, CreateParticipantTokenErrorBody]`
- **Error**: `CreateParticipantTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateParticipantTokenRequest` | `amazon_interactive_video_service/models/create_participant_token_request.py` |
| `CreateParticipantTokenRequestDict` | `amazon_interactive_video_service/models/create_participant_token_request.py` |
| `CreateParticipantTokenResponse` | `amazon_interactive_video_service/models/create_participant_token_response.py` |
| `CreateParticipantTokenErrorBody` | `amazon_interactive_video_service/errors/create_participant_token_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.create_playback_restriction_policy

- **Route**: `POST /CreatePlaybackRestrictionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_playback_restriction_policy(*, body: CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePlaybackRestrictionPolicyResponse`
- **Returns (raw)**: `ApiResult[CreatePlaybackRestrictionPolicyResponse, CreatePlaybackRestrictionPolicyErrorBody]`
- **Error**: `CreatePlaybackRestrictionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreatePlaybackRestrictionPolicyRequest` | `amazon_interactive_video_service/models/create_playback_restriction_policy_request.py` |
| `CreatePlaybackRestrictionPolicyRequestDict` | `amazon_interactive_video_service/models/create_playback_restriction_policy_request.py` |
| `CreatePlaybackRestrictionPolicyResponse` | `amazon_interactive_video_service/models/create_playback_restriction_policy_response.py` |
| `CreatePlaybackRestrictionPolicyErrorBody` | `amazon_interactive_video_service/errors/create_playback_restriction_policy_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |

### client.operations.create_room

- **Route**: `POST /CreateRoom`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_room(*, body: CreateRoomRequest | CreateRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRoomResponse`
- **Returns (raw)**: `ApiResult[CreateRoomResponse, CreateRoomErrorBody]`
- **Error**: `CreateRoomErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatServiceQuotaExceededException` [402] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `IvschatConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateRoomRequest` | `amazon_interactive_video_service/models/create_room_request.py` |
| `CreateRoomRequestDict` | `amazon_interactive_video_service/models/create_room_request.py` |
| `CreateRoomResponse` | `amazon_interactive_video_service/models/create_room_response.py` |
| `CreateRoomErrorBody` | `amazon_interactive_video_service/errors/create_room_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatServiceQuotaExceededException` | `amazon_interactive_video_service/models/ivschat_service_quota_exceeded_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |
| `IvschatConflictException` | `amazon_interactive_video_service/models/ivschat_conflict_exception.py` |

### client.operations.create_stage

- **Route**: `POST /CreateStage`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def create_stage(*, body: CreateStageRequest | CreateStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateStageResponse`
- **Returns (raw)**: `ApiResult[CreateStageResponse, CreateStageErrorBody]`
- **Error**: `CreateStageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateStageRequest` | `amazon_interactive_video_service/models/create_stage_request.py` |
| `CreateStageRequestDict` | `amazon_interactive_video_service/models/create_stage_request.py` |
| `CreateStageResponse` | `amazon_interactive_video_service/models/create_stage_response.py` |
| `CreateStageErrorBody` | `amazon_interactive_video_service/errors/create_stage_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.create_storage_configuration

- **Route**: `POST /CreateStorageConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def create_storage_configuration(*, body: CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateStorageConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateStorageConfigurationResponse, CreateStorageConfigurationErrorBody]`
- **Error**: `CreateStorageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateStorageConfigurationRequest` | `amazon_interactive_video_service/models/create_storage_configuration_request.py` |
| `CreateStorageConfigurationRequestDict` | `amazon_interactive_video_service/models/create_storage_configuration_request.py` |
| `CreateStorageConfigurationResponse` | `amazon_interactive_video_service/models/create_storage_configuration_response.py` |
| `CreateStorageConfigurationErrorBody` | `amazon_interactive_video_service/errors/create_storage_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.delete_ad_configuration

- **Route**: `POST /DeleteAdConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ad_configuration(*, body: DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAdConfigurationErrorBody]`
- **Error**: `DeleteAdConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAdConfigurationRequest` | `amazon_interactive_video_service/models/delete_ad_configuration_request.py` |
| `DeleteAdConfigurationRequestDict` | `amazon_interactive_video_service/models/delete_ad_configuration_request.py` |
| `DeleteAdConfigurationErrorBody` | `amazon_interactive_video_service/errors/delete_ad_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.delete_encoder_configuration

- **Route**: `POST /DeleteEncoderConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def delete_encoder_configuration(*, body: DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEncoderConfigurationErrorBody]`
- **Error**: `DeleteEncoderConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEncoderConfigurationRequest` | `amazon_interactive_video_service/models/delete_encoder_configuration_request.py` |
| `DeleteEncoderConfigurationRequestDict` | `amazon_interactive_video_service/models/delete_encoder_configuration_request.py` |
| `DeleteEncoderConfigurationErrorBody` | `amazon_interactive_video_service/errors/delete_encoder_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.delete_failover_slate_configuration

- **Route**: `POST /DeleteFailoverSlateConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_failover_slate_configuration(*, body: DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteFailoverSlateConfigurationErrorBody]`
- **Error**: `DeleteFailoverSlateConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFailoverSlateConfigurationRequest` | `amazon_interactive_video_service/models/delete_failover_slate_configuration_request.py` |
| `DeleteFailoverSlateConfigurationRequestDict` | `amazon_interactive_video_service/models/delete_failover_slate_configuration_request.py` |
| `DeleteFailoverSlateConfigurationErrorBody` | `amazon_interactive_video_service/errors/delete_failover_slate_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.delete_ingest_configuration

- **Route**: `POST /DeleteIngestConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def delete_ingest_configuration(*, body: DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIngestConfigurationErrorBody]`
- **Error**: `DeleteIngestConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIngestConfigurationRequest` | `amazon_interactive_video_service/models/delete_ingest_configuration_request.py` |
| `DeleteIngestConfigurationRequestDict` | `amazon_interactive_video_service/models/delete_ingest_configuration_request.py` |
| `DeleteIngestConfigurationErrorBody` | `amazon_interactive_video_service/errors/delete_ingest_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.delete_logging_configuration

- **Route**: `POST /DeleteLoggingConfiguration`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_logging_configuration(*, body: DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteLoggingConfigurationErrorBody]`
- **Error**: `DeleteLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `IvschatConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLoggingConfigurationRequest` | `amazon_interactive_video_service/models/delete_logging_configuration_request.py` |
| `DeleteLoggingConfigurationRequestDict` | `amazon_interactive_video_service/models/delete_logging_configuration_request.py` |
| `DeleteLoggingConfigurationErrorBody` | `amazon_interactive_video_service/errors/delete_logging_configuration_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |
| `IvschatConflictException` | `amazon_interactive_video_service/models/ivschat_conflict_exception.py` |

### client.operations.delete_message

- **Route**: `POST /DeleteMessage`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_message(*, body: DeleteMessageRequest | DeleteMessageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteMessageResponse`
- **Returns (raw)**: `ApiResult[DeleteMessageResponse, DeleteMessageErrorBody]`
- **Error**: `DeleteMessageErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `IvschatThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMessageRequest` | `amazon_interactive_video_service/models/delete_message_request.py` |
| `DeleteMessageRequestDict` | `amazon_interactive_video_service/models/delete_message_request.py` |
| `DeleteMessageResponse` | `amazon_interactive_video_service/models/delete_message_response.py` |
| `DeleteMessageErrorBody` | `amazon_interactive_video_service/errors/delete_message_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |
| `IvschatThrottlingException` | `amazon_interactive_video_service/models/ivschat_throttling_exception.py` |

### client.operations.delete_playback_restriction_policy

- **Route**: `POST /DeletePlaybackRestrictionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_playback_restriction_policy(*, body: DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePlaybackRestrictionPolicyErrorBody]`
- **Error**: `DeletePlaybackRestrictionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePlaybackRestrictionPolicyRequest` | `amazon_interactive_video_service/models/delete_playback_restriction_policy_request.py` |
| `DeletePlaybackRestrictionPolicyRequestDict` | `amazon_interactive_video_service/models/delete_playback_restriction_policy_request.py` |
| `DeletePlaybackRestrictionPolicyErrorBody` | `amazon_interactive_video_service/errors/delete_playback_restriction_policy_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.delete_public_key

- **Route**: `POST /DeletePublicKey`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def delete_public_key(*, body: DeletePublicKeyRequest | DeletePublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePublicKeyErrorBody]`
- **Error**: `DeletePublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePublicKeyRequest` | `amazon_interactive_video_service/models/delete_public_key_request.py` |
| `DeletePublicKeyRequestDict` | `amazon_interactive_video_service/models/delete_public_key_request.py` |
| `DeletePublicKeyErrorBody` | `amazon_interactive_video_service/errors/delete_public_key_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.delete_room

- **Route**: `POST /DeleteRoom`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_room(*, body: DeleteRoomRequest | DeleteRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRoomErrorBody]`
- **Error**: `DeleteRoomErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRoomRequest` | `amazon_interactive_video_service/models/delete_room_request.py` |
| `DeleteRoomRequestDict` | `amazon_interactive_video_service/models/delete_room_request.py` |
| `DeleteRoomErrorBody` | `amazon_interactive_video_service/errors/delete_room_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |

### client.operations.delete_stage

- **Route**: `POST /DeleteStage`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def delete_stage(*, body: DeleteStageRequest | DeleteStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteStageErrorBody]`
- **Error**: `DeleteStageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStageRequest` | `amazon_interactive_video_service/models/delete_stage_request.py` |
| `DeleteStageRequestDict` | `amazon_interactive_video_service/models/delete_stage_request.py` |
| `DeleteStageErrorBody` | `amazon_interactive_video_service/errors/delete_stage_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.delete_storage_configuration

- **Route**: `POST /DeleteStorageConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def delete_storage_configuration(*, body: DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteStorageConfigurationErrorBody]`
- **Error**: `DeleteStorageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStorageConfigurationRequest` | `amazon_interactive_video_service/models/delete_storage_configuration_request.py` |
| `DeleteStorageConfigurationRequestDict` | `amazon_interactive_video_service/models/delete_storage_configuration_request.py` |
| `DeleteStorageConfigurationErrorBody` | `amazon_interactive_video_service/errors/delete_storage_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.disconnect_participant

- **Route**: `POST /DisconnectParticipant`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def disconnect_participant(*, body: DisconnectParticipantRequest | DisconnectParticipantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisconnectParticipantErrorBody]`
- **Error**: `DisconnectParticipantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisconnectParticipantRequest` | `amazon_interactive_video_service/models/disconnect_participant_request.py` |
| `DisconnectParticipantRequestDict` | `amazon_interactive_video_service/models/disconnect_participant_request.py` |
| `DisconnectParticipantErrorBody` | `amazon_interactive_video_service/errors/disconnect_participant_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.disconnect_user

- **Route**: `POST /DisconnectUser`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def disconnect_user(*, body: DisconnectUserRequest | DisconnectUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisconnectUserErrorBody]`
- **Error**: `DisconnectUserErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `IvschatThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisconnectUserRequest` | `amazon_interactive_video_service/models/disconnect_user_request.py` |
| `DisconnectUserRequestDict` | `amazon_interactive_video_service/models/disconnect_user_request.py` |
| `DisconnectUserErrorBody` | `amazon_interactive_video_service/errors/disconnect_user_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |
| `IvschatThrottlingException` | `amazon_interactive_video_service/models/ivschat_throttling_exception.py` |

### client.operations.get_ad_configuration

- **Route**: `POST /GetAdConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ad_configuration(*, body: GetAdConfigurationRequest | GetAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetAdConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetAdConfigurationResponse, GetAdConfigurationErrorBody]`
- **Error**: `GetAdConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAdConfigurationRequest` | `amazon_interactive_video_service/models/get_ad_configuration_request.py` |
| `GetAdConfigurationRequestDict` | `amazon_interactive_video_service/models/get_ad_configuration_request.py` |
| `GetAdConfigurationResponse` | `amazon_interactive_video_service/models/get_ad_configuration_response.py` |
| `GetAdConfigurationErrorBody` | `amazon_interactive_video_service/errors/get_ad_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.get_composition

- **Route**: `POST /GetComposition`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_composition(*, body: GetCompositionRequest | GetCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCompositionResponse`
- **Returns (raw)**: `ApiResult[GetCompositionResponse, GetCompositionErrorBody]`
- **Error**: `GetCompositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCompositionRequest` | `amazon_interactive_video_service/models/get_composition_request.py` |
| `GetCompositionRequestDict` | `amazon_interactive_video_service/models/get_composition_request.py` |
| `GetCompositionResponse` | `amazon_interactive_video_service/models/get_composition_response.py` |
| `GetCompositionErrorBody` | `amazon_interactive_video_service/errors/get_composition_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.get_encoder_configuration

- **Route**: `POST /GetEncoderConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_encoder_configuration(*, body: GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetEncoderConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetEncoderConfigurationResponse, GetEncoderConfigurationErrorBody]`
- **Error**: `GetEncoderConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEncoderConfigurationRequest` | `amazon_interactive_video_service/models/get_encoder_configuration_request.py` |
| `GetEncoderConfigurationRequestDict` | `amazon_interactive_video_service/models/get_encoder_configuration_request.py` |
| `GetEncoderConfigurationResponse` | `amazon_interactive_video_service/models/get_encoder_configuration_response.py` |
| `GetEncoderConfigurationErrorBody` | `amazon_interactive_video_service/errors/get_encoder_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.get_failover_slate_configuration

- **Route**: `POST /GetFailoverSlateConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_failover_slate_configuration(*, body: GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetFailoverSlateConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetFailoverSlateConfigurationResponse, GetFailoverSlateConfigurationErrorBody]`
- **Error**: `GetFailoverSlateConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFailoverSlateConfigurationRequest` | `amazon_interactive_video_service/models/get_failover_slate_configuration_request.py` |
| `GetFailoverSlateConfigurationRequestDict` | `amazon_interactive_video_service/models/get_failover_slate_configuration_request.py` |
| `GetFailoverSlateConfigurationResponse` | `amazon_interactive_video_service/models/get_failover_slate_configuration_response.py` |
| `GetFailoverSlateConfigurationErrorBody` | `amazon_interactive_video_service/errors/get_failover_slate_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.get_ingest_configuration

- **Route**: `POST /GetIngestConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_ingest_configuration(*, body: GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetIngestConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetIngestConfigurationResponse, GetIngestConfigurationErrorBody]`
- **Error**: `GetIngestConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIngestConfigurationRequest` | `amazon_interactive_video_service/models/get_ingest_configuration_request.py` |
| `GetIngestConfigurationRequestDict` | `amazon_interactive_video_service/models/get_ingest_configuration_request.py` |
| `GetIngestConfigurationResponse` | `amazon_interactive_video_service/models/get_ingest_configuration_response.py` |
| `GetIngestConfigurationErrorBody` | `amazon_interactive_video_service/errors/get_ingest_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.get_logging_configuration

- **Route**: `POST /GetLoggingConfiguration`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_logging_configuration(*, body: GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetLoggingConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetLoggingConfigurationResponse, GetLoggingConfigurationErrorBody]`
- **Error**: `GetLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLoggingConfigurationRequest` | `amazon_interactive_video_service/models/get_logging_configuration_request.py` |
| `GetLoggingConfigurationRequestDict` | `amazon_interactive_video_service/models/get_logging_configuration_request.py` |
| `GetLoggingConfigurationResponse` | `amazon_interactive_video_service/models/get_logging_configuration_response.py` |
| `GetLoggingConfigurationErrorBody` | `amazon_interactive_video_service/errors/get_logging_configuration_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |

### client.operations.get_participant

- **Route**: `POST /GetParticipant`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_participant(*, body: GetParticipantRequest | GetParticipantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetParticipantResponse`
- **Returns (raw)**: `ApiResult[GetParticipantResponse, GetParticipantErrorBody]`
- **Error**: `GetParticipantErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetParticipantRequest` | `amazon_interactive_video_service/models/get_participant_request.py` |
| `GetParticipantRequestDict` | `amazon_interactive_video_service/models/get_participant_request.py` |
| `GetParticipantResponse` | `amazon_interactive_video_service/models/get_participant_response.py` |
| `GetParticipantErrorBody` | `amazon_interactive_video_service/errors/get_participant_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.get_playback_restriction_policy

- **Route**: `POST /GetPlaybackRestrictionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_playback_restriction_policy(*, body: GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetPlaybackRestrictionPolicyResponse`
- **Returns (raw)**: `ApiResult[GetPlaybackRestrictionPolicyResponse, GetPlaybackRestrictionPolicyErrorBody]`
- **Error**: `GetPlaybackRestrictionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPlaybackRestrictionPolicyRequest` | `amazon_interactive_video_service/models/get_playback_restriction_policy_request.py` |
| `GetPlaybackRestrictionPolicyRequestDict` | `amazon_interactive_video_service/models/get_playback_restriction_policy_request.py` |
| `GetPlaybackRestrictionPolicyResponse` | `amazon_interactive_video_service/models/get_playback_restriction_policy_response.py` |
| `GetPlaybackRestrictionPolicyErrorBody` | `amazon_interactive_video_service/errors/get_playback_restriction_policy_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.get_public_key

- **Route**: `POST /GetPublicKey`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_public_key(*, body: GetPublicKeyRequest | GetPublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetPublicKeyResponse`
- **Returns (raw)**: `ApiResult[GetPublicKeyResponse, GetPublicKeyErrorBody]`
- **Error**: `GetPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPublicKeyRequest` | `amazon_interactive_video_service/models/get_public_key_request.py` |
| `GetPublicKeyRequestDict` | `amazon_interactive_video_service/models/get_public_key_request.py` |
| `GetPublicKeyResponse` | `amazon_interactive_video_service/models/get_public_key_response.py` |
| `GetPublicKeyErrorBody` | `amazon_interactive_video_service/errors/get_public_key_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.get_room

- **Route**: `POST /GetRoom`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_room(*, body: GetRoomRequest | GetRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetRoomResponse`
- **Returns (raw)**: `ApiResult[GetRoomResponse, GetRoomErrorBody]`
- **Error**: `GetRoomErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRoomRequest` | `amazon_interactive_video_service/models/get_room_request.py` |
| `GetRoomRequestDict` | `amazon_interactive_video_service/models/get_room_request.py` |
| `GetRoomResponse` | `amazon_interactive_video_service/models/get_room_response.py` |
| `GetRoomErrorBody` | `amazon_interactive_video_service/errors/get_room_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |

### client.operations.get_stage

- **Route**: `POST /GetStage`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_stage(*, body: GetStageRequest | GetStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetStageResponse`
- **Returns (raw)**: `ApiResult[GetStageResponse, GetStageErrorBody]`
- **Error**: `GetStageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStageRequest` | `amazon_interactive_video_service/models/get_stage_request.py` |
| `GetStageRequestDict` | `amazon_interactive_video_service/models/get_stage_request.py` |
| `GetStageResponse` | `amazon_interactive_video_service/models/get_stage_response.py` |
| `GetStageErrorBody` | `amazon_interactive_video_service/errors/get_stage_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.get_stage_session

- **Route**: `POST /GetStageSession`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_stage_session(*, body: GetStageSessionRequest | GetStageSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetStageSessionResponse`
- **Returns (raw)**: `ApiResult[GetStageSessionResponse, GetStageSessionErrorBody]`
- **Error**: `GetStageSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStageSessionRequest` | `amazon_interactive_video_service/models/get_stage_session_request.py` |
| `GetStageSessionRequestDict` | `amazon_interactive_video_service/models/get_stage_session_request.py` |
| `GetStageSessionResponse` | `amazon_interactive_video_service/models/get_stage_session_response.py` |
| `GetStageSessionErrorBody` | `amazon_interactive_video_service/errors/get_stage_session_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

### client.operations.get_storage_configuration

- **Route**: `POST /GetStorageConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def get_storage_configuration(*, body: GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetStorageConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetStorageConfigurationResponse, GetStorageConfigurationErrorBody]`
- **Error**: `GetStorageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStorageConfigurationRequest` | `amazon_interactive_video_service/models/get_storage_configuration_request.py` |
| `GetStorageConfigurationRequestDict` | `amazon_interactive_video_service/models/get_storage_configuration_request.py` |
| `GetStorageConfigurationResponse` | `amazon_interactive_video_service/models/get_storage_configuration_response.py` |
| `GetStorageConfigurationErrorBody` | `amazon_interactive_video_service/errors/get_storage_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.import_public_key

- **Route**: `POST /ImportPublicKey`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def import_public_key(*, body: ImportPublicKeyRequest | ImportPublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ImportPublicKeyResponse`
- **Returns (raw)**: `ApiResult[ImportPublicKeyResponse, ImportPublicKeyErrorBody]`
- **Error**: `ImportPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportPublicKeyRequest` | `amazon_interactive_video_service/models/import_public_key_request.py` |
| `ImportPublicKeyRequestDict` | `amazon_interactive_video_service/models/import_public_key_request.py` |
| `ImportPublicKeyResponse` | `amazon_interactive_video_service/models/import_public_key_response.py` |
| `ImportPublicKeyErrorBody` | `amazon_interactive_video_service/errors/import_public_key_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.insert_ad_break

- **Route**: `POST /InsertAdBreak`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def insert_ad_break(*, body: InsertAdBreakRequest | InsertAdBreakRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `InsertAdBreakResponse`
- **Returns (raw)**: `ApiResult[InsertAdBreakResponse, InsertAdBreakErrorBody]`
- **Error**: `InsertAdBreakErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ChannelNotBroadcasting` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InsertAdBreakRequest` | `amazon_interactive_video_service/models/insert_ad_break_request.py` |
| `InsertAdBreakRequestDict` | `amazon_interactive_video_service/models/insert_ad_break_request.py` |
| `InsertAdBreakResponse` | `amazon_interactive_video_service/models/insert_ad_break_response.py` |
| `InsertAdBreakErrorBody` | `amazon_interactive_video_service/errors/insert_ad_break_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ChannelNotBroadcasting` | `amazon_interactive_video_service/models/channel_not_broadcasting.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.list_ad_configurations

- **Route**: `POST /ListAdConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ad_configurations(*, body: ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAdConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListAdConfigurationsResponse, ListAdConfigurationsErrorBody]`
- **Error**: `ListAdConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAdConfigurationsRequest` | `amazon_interactive_video_service/models/list_ad_configurations_request.py` |
| `ListAdConfigurationsRequestDict` | `amazon_interactive_video_service/models/list_ad_configurations_request.py` |
| `ListAdConfigurationsResponse` | `amazon_interactive_video_service/models/list_ad_configurations_response.py` |
| `ListAdConfigurationsErrorBody` | `amazon_interactive_video_service/errors/list_ad_configurations_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.list_compositions

- **Route**: `POST /ListCompositions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_compositions(*, body: ListCompositionsRequest | ListCompositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCompositionsResponse`
- **Returns (raw)**: `ApiResult[ListCompositionsResponse, ListCompositionsErrorBody]`
- **Error**: `ListCompositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCompositionsRequest` | `amazon_interactive_video_service/models/list_compositions_request.py` |
| `ListCompositionsRequestDict` | `amazon_interactive_video_service/models/list_compositions_request.py` |
| `ListCompositionsResponse` | `amazon_interactive_video_service/models/list_compositions_response.py` |
| `ListCompositionsErrorBody` | `amazon_interactive_video_service/errors/list_compositions_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.list_encoder_configurations

- **Route**: `POST /ListEncoderConfigurations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_encoder_configurations(*, body: ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListEncoderConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListEncoderConfigurationsResponse, ListEncoderConfigurationsErrorBody]`
- **Error**: `ListEncoderConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEncoderConfigurationsRequest` | `amazon_interactive_video_service/models/list_encoder_configurations_request.py` |
| `ListEncoderConfigurationsRequestDict` | `amazon_interactive_video_service/models/list_encoder_configurations_request.py` |
| `ListEncoderConfigurationsResponse` | `amazon_interactive_video_service/models/list_encoder_configurations_response.py` |
| `ListEncoderConfigurationsErrorBody` | `amazon_interactive_video_service/errors/list_encoder_configurations_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.list_failover_slate_configurations

- **Route**: `POST /ListFailoverSlateConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_failover_slate_configurations(*, body: ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFailoverSlateConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListFailoverSlateConfigurationsResponse, ListFailoverSlateConfigurationsErrorBody]`
- **Error**: `ListFailoverSlateConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFailoverSlateConfigurationsRequest` | `amazon_interactive_video_service/models/list_failover_slate_configurations_request.py` |
| `ListFailoverSlateConfigurationsRequestDict` | `amazon_interactive_video_service/models/list_failover_slate_configurations_request.py` |
| `ListFailoverSlateConfigurationsResponse` | `amazon_interactive_video_service/models/list_failover_slate_configurations_response.py` |
| `ListFailoverSlateConfigurationsErrorBody` | `amazon_interactive_video_service/errors/list_failover_slate_configurations_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.list_ingest_configurations

- **Route**: `POST /ListIngestConfigurations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_ingest_configurations(*, body: ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListIngestConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListIngestConfigurationsResponse, ListIngestConfigurationsErrorBody]`
- **Error**: `ListIngestConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIngestConfigurationsRequest` | `amazon_interactive_video_service/models/list_ingest_configurations_request.py` |
| `ListIngestConfigurationsRequestDict` | `amazon_interactive_video_service/models/list_ingest_configurations_request.py` |
| `ListIngestConfigurationsResponse` | `amazon_interactive_video_service/models/list_ingest_configurations_response.py` |
| `ListIngestConfigurationsErrorBody` | `amazon_interactive_video_service/errors/list_ingest_configurations_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.list_logging_configurations

- **Route**: `POST /ListLoggingConfigurations`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_logging_configurations(*, body: ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListLoggingConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListLoggingConfigurationsResponse, ListLoggingConfigurationsErrorBody]`
- **Error**: `ListLoggingConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLoggingConfigurationsRequest` | `amazon_interactive_video_service/models/list_logging_configurations_request.py` |
| `ListLoggingConfigurationsRequestDict` | `amazon_interactive_video_service/models/list_logging_configurations_request.py` |
| `ListLoggingConfigurationsResponse` | `amazon_interactive_video_service/models/list_logging_configurations_response.py` |
| `ListLoggingConfigurationsErrorBody` | `amazon_interactive_video_service/errors/list_logging_configurations_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |

### client.operations.list_participant_events

- **Route**: `POST /ListParticipantEvents`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_participant_events(*, body: ListParticipantEventsRequest | ListParticipantEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListParticipantEventsResponse`
- **Returns (raw)**: `ApiResult[ListParticipantEventsResponse, ListParticipantEventsErrorBody]`
- **Error**: `ListParticipantEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListParticipantEventsRequest` | `amazon_interactive_video_service/models/list_participant_events_request.py` |
| `ListParticipantEventsRequestDict` | `amazon_interactive_video_service/models/list_participant_events_request.py` |
| `ListParticipantEventsResponse` | `amazon_interactive_video_service/models/list_participant_events_response.py` |
| `ListParticipantEventsErrorBody` | `amazon_interactive_video_service/errors/list_participant_events_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.list_participant_replicas

- **Route**: `POST /ListParticipantReplicas`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_participant_replicas(*, body: ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListParticipantReplicasResponse`
- **Returns (raw)**: `ApiResult[ListParticipantReplicasResponse, ListParticipantReplicasErrorBody]`
- **Error**: `ListParticipantReplicasErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListParticipantReplicasRequest` | `amazon_interactive_video_service/models/list_participant_replicas_request.py` |
| `ListParticipantReplicasRequestDict` | `amazon_interactive_video_service/models/list_participant_replicas_request.py` |
| `ListParticipantReplicasResponse` | `amazon_interactive_video_service/models/list_participant_replicas_response.py` |
| `ListParticipantReplicasErrorBody` | `amazon_interactive_video_service/errors/list_participant_replicas_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.list_participants

- **Route**: `POST /ListParticipants`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_participants(*, body: ListParticipantsRequest | ListParticipantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListParticipantsResponse`
- **Returns (raw)**: `ApiResult[ListParticipantsResponse, ListParticipantsErrorBody]`
- **Error**: `ListParticipantsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListParticipantsRequest` | `amazon_interactive_video_service/models/list_participants_request.py` |
| `ListParticipantsRequestDict` | `amazon_interactive_video_service/models/list_participants_request.py` |
| `ListParticipantsResponse` | `amazon_interactive_video_service/models/list_participants_response.py` |
| `ListParticipantsErrorBody` | `amazon_interactive_video_service/errors/list_participants_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.list_playback_restriction_policies

- **Route**: `POST /ListPlaybackRestrictionPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_playback_restriction_policies(*, body: ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPlaybackRestrictionPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListPlaybackRestrictionPoliciesResponse, ListPlaybackRestrictionPoliciesErrorBody]`
- **Error**: `ListPlaybackRestrictionPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPlaybackRestrictionPoliciesRequest` | `amazon_interactive_video_service/models/list_playback_restriction_policies_request.py` |
| `ListPlaybackRestrictionPoliciesRequestDict` | `amazon_interactive_video_service/models/list_playback_restriction_policies_request.py` |
| `ListPlaybackRestrictionPoliciesResponse` | `amazon_interactive_video_service/models/list_playback_restriction_policies_response.py` |
| `ListPlaybackRestrictionPoliciesErrorBody` | `amazon_interactive_video_service/errors/list_playback_restriction_policies_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.list_public_keys

- **Route**: `POST /ListPublicKeys`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_public_keys(*, body: ListPublicKeysRequest | ListPublicKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPublicKeysResponse`
- **Returns (raw)**: `ApiResult[ListPublicKeysResponse, ListPublicKeysErrorBody]`
- **Error**: `ListPublicKeysErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPublicKeysRequest` | `amazon_interactive_video_service/models/list_public_keys_request.py` |
| `ListPublicKeysRequestDict` | `amazon_interactive_video_service/models/list_public_keys_request.py` |
| `ListPublicKeysResponse` | `amazon_interactive_video_service/models/list_public_keys_response.py` |
| `ListPublicKeysErrorBody` | `amazon_interactive_video_service/errors/list_public_keys_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.list_rooms

- **Route**: `POST /ListRooms`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_rooms(*, body: ListRoomsRequest | ListRoomsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListRoomsResponse`
- **Returns (raw)**: `ApiResult[ListRoomsResponse, ListRoomsErrorBody]`
- **Error**: `ListRoomsErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoomsRequest` | `amazon_interactive_video_service/models/list_rooms_request.py` |
| `ListRoomsRequestDict` | `amazon_interactive_video_service/models/list_rooms_request.py` |
| `ListRoomsResponse` | `amazon_interactive_video_service/models/list_rooms_response.py` |
| `ListRoomsErrorBody` | `amazon_interactive_video_service/errors/list_rooms_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |

### client.operations.list_stage_sessions

- **Route**: `POST /ListStageSessions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_stage_sessions(*, body: ListStageSessionsRequest | ListStageSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListStageSessionsResponse`
- **Returns (raw)**: `ApiResult[ListStageSessionsResponse, ListStageSessionsErrorBody]`
- **Error**: `ListStageSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStageSessionsRequest` | `amazon_interactive_video_service/models/list_stage_sessions_request.py` |
| `ListStageSessionsRequestDict` | `amazon_interactive_video_service/models/list_stage_sessions_request.py` |
| `ListStageSessionsResponse` | `amazon_interactive_video_service/models/list_stage_sessions_response.py` |
| `ListStageSessionsErrorBody` | `amazon_interactive_video_service/errors/list_stage_sessions_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

### client.operations.list_stages

- **Route**: `POST /ListStages`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_stages(*, body: ListStagesRequest | ListStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListStagesResponse`
- **Returns (raw)**: `ApiResult[ListStagesResponse, ListStagesErrorBody]`
- **Error**: `ListStagesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStagesRequest` | `amazon_interactive_video_service/models/list_stages_request.py` |
| `ListStagesRequestDict` | `amazon_interactive_video_service/models/list_stages_request.py` |
| `ListStagesResponse` | `amazon_interactive_video_service/models/list_stages_response.py` |
| `ListStagesErrorBody` | `amazon_interactive_video_service/errors/list_stages_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.list_storage_configurations

- **Route**: `POST /ListStorageConfigurations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def list_storage_configurations(*, body: ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListStorageConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListStorageConfigurationsResponse, ListStorageConfigurationsErrorBody]`
- **Error**: `ListStorageConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStorageConfigurationsRequest` | `amazon_interactive_video_service/models/list_storage_configurations_request.py` |
| `ListStorageConfigurationsRequestDict` | `amazon_interactive_video_service/models/list_storage_configurations_request.py` |
| `ListStorageConfigurationsResponse` | `amazon_interactive_video_service/models/list_storage_configurations_response.py` |
| `ListStorageConfigurationsErrorBody` | `amazon_interactive_video_service/errors/list_storage_configurations_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.revoke_connection_token

- **Route**: `POST /RevokeConnectionToken`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def revoke_connection_token(*, body: RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RevokeConnectionTokenErrorBody]`
- **Error**: `RevokeConnectionTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RevokeConnectionTokenRequest` | `amazon_interactive_video_service/models/revoke_connection_token_request.py` |
| `RevokeConnectionTokenRequestDict` | `amazon_interactive_video_service/models/revoke_connection_token_request.py` |
| `RevokeConnectionTokenErrorBody` | `amazon_interactive_video_service/errors/revoke_connection_token_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.send_event

- **Route**: `POST /SendEvent`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def send_event(*, body: SendEventRequest | SendEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SendEventResponse`
- **Returns (raw)**: `ApiResult[SendEventResponse, SendEventErrorBody]`
- **Error**: `SendEventErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `IvschatThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SendEventRequest` | `amazon_interactive_video_service/models/send_event_request.py` |
| `SendEventRequestDict` | `amazon_interactive_video_service/models/send_event_request.py` |
| `SendEventResponse` | `amazon_interactive_video_service/models/send_event_response.py` |
| `SendEventErrorBody` | `amazon_interactive_video_service/errors/send_event_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |
| `IvschatThrottlingException` | `amazon_interactive_video_service/models/ivschat_throttling_exception.py` |

### client.operations.start_composition

- **Route**: `POST /StartComposition`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def start_composition(*, body: StartCompositionRequest | StartCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartCompositionResponse`
- **Returns (raw)**: `ApiResult[StartCompositionResponse, StartCompositionErrorBody]`
- **Error**: `StartCompositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartCompositionRequest` | `amazon_interactive_video_service/models/start_composition_request.py` |
| `StartCompositionRequestDict` | `amazon_interactive_video_service/models/start_composition_request.py` |
| `StartCompositionResponse` | `amazon_interactive_video_service/models/start_composition_response.py` |
| `StartCompositionErrorBody` | `amazon_interactive_video_service/errors/start_composition_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.start_participant_replication

- **Route**: `POST /StartParticipantReplication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def start_participant_replication(*, body: StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartParticipantReplicationResponse`
- **Returns (raw)**: `ApiResult[StartParticipantReplicationResponse, StartParticipantReplicationErrorBody]`
- **Error**: `StartParticipantReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartParticipantReplicationRequest` | `amazon_interactive_video_service/models/start_participant_replication_request.py` |
| `StartParticipantReplicationRequestDict` | `amazon_interactive_video_service/models/start_participant_replication_request.py` |
| `StartParticipantReplicationResponse` | `amazon_interactive_video_service/models/start_participant_replication_response.py` |
| `StartParticipantReplicationErrorBody` | `amazon_interactive_video_service/errors/start_participant_replication_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.stop_composition

- **Route**: `POST /StopComposition`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def stop_composition(*, body: StopCompositionRequest | StopCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopCompositionErrorBody]`
- **Error**: `StopCompositionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopCompositionRequest` | `amazon_interactive_video_service/models/stop_composition_request.py` |
| `StopCompositionRequestDict` | `amazon_interactive_video_service/models/stop_composition_request.py` |
| `StopCompositionErrorBody` | `amazon_interactive_video_service/errors/stop_composition_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.stop_participant_replication

- **Route**: `POST /StopParticipantReplication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def stop_participant_replication(*, body: StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StopParticipantReplicationResponse`
- **Returns (raw)**: `ApiResult[StopParticipantReplicationResponse, StopParticipantReplicationErrorBody]`
- **Error**: `StopParticipantReplicationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopParticipantReplicationRequest` | `amazon_interactive_video_service/models/stop_participant_replication_request.py` |
| `StopParticipantReplicationRequestDict` | `amazon_interactive_video_service/models/stop_participant_replication_request.py` |
| `StopParticipantReplicationResponse` | `amazon_interactive_video_service/models/stop_participant_replication_response.py` |
| `StopParticipantReplicationErrorBody` | `amazon_interactive_video_service/errors/stop_participant_replication_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.update_ad_configuration

- **Route**: `POST /UpdateAdConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_ad_configuration(*, body: UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateAdConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateAdConfigurationResponse, UpdateAdConfigurationErrorBody]`
- **Error**: `UpdateAdConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateAdConfigurationRequest` | `amazon_interactive_video_service/models/update_ad_configuration_request.py` |
| `UpdateAdConfigurationRequestDict` | `amazon_interactive_video_service/models/update_ad_configuration_request.py` |
| `UpdateAdConfigurationResponse` | `amazon_interactive_video_service/models/update_ad_configuration_response.py` |
| `UpdateAdConfigurationErrorBody` | `amazon_interactive_video_service/errors/update_ad_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.update_failover_slate_configuration

- **Route**: `POST /UpdateFailoverSlateConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_failover_slate_configuration(*, body: UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateFailoverSlateConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateFailoverSlateConfigurationResponse, UpdateFailoverSlateConfigurationErrorBody]`
- **Error**: `UpdateFailoverSlateConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateFailoverSlateConfigurationRequest` | `amazon_interactive_video_service/models/update_failover_slate_configuration_request.py` |
| `UpdateFailoverSlateConfigurationRequestDict` | `amazon_interactive_video_service/models/update_failover_slate_configuration_request.py` |
| `UpdateFailoverSlateConfigurationResponse` | `amazon_interactive_video_service/models/update_failover_slate_configuration_response.py` |
| `UpdateFailoverSlateConfigurationErrorBody` | `amazon_interactive_video_service/errors/update_failover_slate_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

### client.operations.update_ingest_configuration

- **Route**: `POST /UpdateIngestConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def update_ingest_configuration(*, body: UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateIngestConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateIngestConfigurationResponse, UpdateIngestConfigurationErrorBody]`
- **Error**: `UpdateIngestConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateIngestConfigurationRequest` | `amazon_interactive_video_service/models/update_ingest_configuration_request.py` |
| `UpdateIngestConfigurationRequestDict` | `amazon_interactive_video_service/models/update_ingest_configuration_request.py` |
| `UpdateIngestConfigurationResponse` | `amazon_interactive_video_service/models/update_ingest_configuration_response.py` |
| `UpdateIngestConfigurationErrorBody` | `amazon_interactive_video_service/errors/update_ingest_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.update_logging_configuration

- **Route**: `POST /UpdateLoggingConfiguration`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def update_logging_configuration(*, body: UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateLoggingConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateLoggingConfigurationResponse, UpdateLoggingConfigurationErrorBody]`
- **Error**: `UpdateLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `IvschatConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateLoggingConfigurationRequest` | `amazon_interactive_video_service/models/update_logging_configuration_request.py` |
| `UpdateLoggingConfigurationRequestDict` | `amazon_interactive_video_service/models/update_logging_configuration_request.py` |
| `UpdateLoggingConfigurationResponse` | `amazon_interactive_video_service/models/update_logging_configuration_response.py` |
| `UpdateLoggingConfigurationErrorBody` | `amazon_interactive_video_service/errors/update_logging_configuration_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |
| `IvschatConflictException` | `amazon_interactive_video_service/models/ivschat_conflict_exception.py` |

### client.operations.update_playback_restriction_policy

- **Route**: `POST /UpdatePlaybackRestrictionPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_playback_restriction_policy(*, body: UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdatePlaybackRestrictionPolicyResponse`
- **Returns (raw)**: `ApiResult[UpdatePlaybackRestrictionPolicyResponse, UpdatePlaybackRestrictionPolicyErrorBody]`
- **Error**: `UpdatePlaybackRestrictionPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdatePlaybackRestrictionPolicyRequest` | `amazon_interactive_video_service/models/update_playback_restriction_policy_request.py` |
| `UpdatePlaybackRestrictionPolicyRequestDict` | `amazon_interactive_video_service/models/update_playback_restriction_policy_request.py` |
| `UpdatePlaybackRestrictionPolicyResponse` | `amazon_interactive_video_service/models/update_playback_restriction_policy_response.py` |
| `UpdatePlaybackRestrictionPolicyErrorBody` | `amazon_interactive_video_service/errors/update_playback_restriction_policy_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

### client.operations.update_room

- **Route**: `POST /UpdateRoom`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def update_room(*, body: UpdateRoomRequest | UpdateRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateRoomResponse`
- **Returns (raw)**: `ApiResult[UpdateRoomResponse, UpdateRoomErrorBody]`
- **Error**: `UpdateRoomErrorBody` — **Case A (typed)**
- **Error arms**: `IvschatValidationException` [400] · `IvschatAccessDeniedException` [403] · `IvschatResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateRoomRequest` | `amazon_interactive_video_service/models/update_room_request.py` |
| `UpdateRoomRequestDict` | `amazon_interactive_video_service/models/update_room_request.py` |
| `UpdateRoomResponse` | `amazon_interactive_video_service/models/update_room_response.py` |
| `UpdateRoomErrorBody` | `amazon_interactive_video_service/errors/update_room_error.py` |
| `IvschatValidationException` | `amazon_interactive_video_service/models/ivschat_validation_exception.py` |
| `IvschatAccessDeniedException` | `amazon_interactive_video_service/models/ivschat_access_denied_exception.py` |
| `IvschatResourceNotFoundException` | `amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py` |

### client.operations.update_stage

- **Route**: `POST /UpdateStage`
- **Auth**: `sigv4`
- **Server**: `default_amazon_interactive_video_service_operations_api`
- **Signature**: `def update_stage(*, body: UpdateStageRequest | UpdateStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateStageResponse`
- **Returns (raw)**: `ApiResult[UpdateStageResponse, UpdateStageErrorBody]`
- **Error**: `UpdateStageErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateStageRequest` | `amazon_interactive_video_service/models/update_stage_request.py` |
| `UpdateStageRequestDict` | `amazon_interactive_video_service/models/update_stage_request.py` |
| `UpdateStageResponse` | `amazon_interactive_video_service/models/update_stage_response.py` |
| `UpdateStageErrorBody` | `amazon_interactive_video_service/errors/update_stage_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

