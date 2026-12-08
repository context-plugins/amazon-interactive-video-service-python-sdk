<!-- Generated file — do not edit; regenerated with the SDK. -->

# Deleterecordingconfiguration — operations

Accessor: `client.deleterecordingconfiguration` · Source: `amazon_interactive_video_service/apis/deleterecordingconfiguration.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.deleterecordingconfiguration.delete_recording_configuration

- **Route**: `POST /DeleteRecordingConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_recording_configuration(*, body: DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRecordingConfigurationErrorBody]`
- **Error**: `DeleteRecordingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecordingConfigurationRequest` | `amazon_interactive_video_service/models/delete_recording_configuration_request.py` |
| `DeleteRecordingConfigurationRequestDict` | `amazon_interactive_video_service/models/delete_recording_configuration_request.py` |
| `DeleteRecordingConfigurationErrorBody` | `amazon_interactive_video_service/errors/delete_recording_configuration_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

