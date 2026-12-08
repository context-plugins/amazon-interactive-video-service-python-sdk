<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getrecordingconfiguration — operations

Accessor: `client.getrecordingconfiguration` · Source: `amazon_interactive_video_service/apis/getrecordingconfiguration.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getrecordingconfiguration.get_recording_configuration

- **Route**: `POST /GetRecordingConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_recording_configuration(*, body: GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetRecordingConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetRecordingConfigurationResponse, GetRecordingConfigurationErrorBody]`
- **Error**: `GetRecordingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRecordingConfigurationRequest` | `amazon_interactive_video_service/models/get_recording_configuration_request.py` |
| `GetRecordingConfigurationRequestDict` | `amazon_interactive_video_service/models/get_recording_configuration_request.py` |
| `GetRecordingConfigurationResponse` | `amazon_interactive_video_service/models/get_recording_configuration_response.py` |
| `GetRecordingConfigurationErrorBody` | `amazon_interactive_video_service/errors/get_recording_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

