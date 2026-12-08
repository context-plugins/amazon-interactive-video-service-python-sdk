<!-- Generated file — do not edit; regenerated with the SDK. -->

# Createrecordingconfiguration — operations

Accessor: `client.createrecordingconfiguration` · Source: `amazon_interactive_video_service/apis/createrecordingconfiguration.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.createrecordingconfiguration.create_recording_configuration

- **Route**: `POST /CreateRecordingConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_recording_configuration(*, body: CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateRecordingConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateRecordingConfigurationResponse, CreateRecordingConfigurationErrorBody]`
- **Error**: `CreateRecordingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateRecordingConfigurationRequest` | `amazon_interactive_video_service/models/create_recording_configuration_request.py` |
| `CreateRecordingConfigurationRequestDict` | `amazon_interactive_video_service/models/create_recording_configuration_request.py` |
| `CreateRecordingConfigurationResponse` | `amazon_interactive_video_service/models/create_recording_configuration_response.py` |
| `CreateRecordingConfigurationErrorBody` | `amazon_interactive_video_service/errors/create_recording_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

