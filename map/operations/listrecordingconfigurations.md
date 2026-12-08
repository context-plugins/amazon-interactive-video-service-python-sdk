<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listrecordingconfigurations — operations

Accessor: `client.listrecordingconfigurations` · Source: `amazon_interactive_video_service/apis/listrecordingconfigurations.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listrecordingconfigurations.list_recording_configurations

- **Route**: `POST /ListRecordingConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_recording_configurations(*, body: ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListRecordingConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListRecordingConfigurationsResponse, ListRecordingConfigurationsErrorBody]`
- **Error**: `ListRecordingConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecordingConfigurationsRequest` | `amazon_interactive_video_service/models/list_recording_configurations_request.py` |
| `ListRecordingConfigurationsRequestDict` | `amazon_interactive_video_service/models/list_recording_configurations_request.py` |
| `ListRecordingConfigurationsResponse` | `amazon_interactive_video_service/models/list_recording_configurations_response.py` |
| `ListRecordingConfigurationsErrorBody` | `amazon_interactive_video_service/errors/list_recording_configurations_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

