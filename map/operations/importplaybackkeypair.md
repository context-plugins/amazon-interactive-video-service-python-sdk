<!-- Generated file — do not edit; regenerated with the SDK. -->

# Importplaybackkeypair — operations

Accessor: `client.importplaybackkeypair` · Source: `amazon_interactive_video_service/apis/importplaybackkeypair.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.importplaybackkeypair.import_playback_key_pair

- **Route**: `POST /ImportPlaybackKeyPair`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_playback_key_pair(*, body: ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ImportPlaybackKeyPairResponse`
- **Returns (raw)**: `ApiResult[ImportPlaybackKeyPairResponse, ImportPlaybackKeyPairErrorBody]`
- **Error**: `ImportPlaybackKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImportPlaybackKeyPairRequest` | `amazon_interactive_video_service/models/import_playback_key_pair_request.py` |
| `ImportPlaybackKeyPairRequestDict` | `amazon_interactive_video_service/models/import_playback_key_pair_request.py` |
| `ImportPlaybackKeyPairResponse` | `amazon_interactive_video_service/models/import_playback_key_pair_response.py` |
| `ImportPlaybackKeyPairErrorBody` | `amazon_interactive_video_service/errors/import_playback_key_pair_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

