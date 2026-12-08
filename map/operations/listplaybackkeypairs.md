<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listplaybackkeypairs — operations

Accessor: `client.listplaybackkeypairs` · Source: `amazon_interactive_video_service/apis/listplaybackkeypairs.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listplaybackkeypairs.list_playback_key_pairs

- **Route**: `POST /ListPlaybackKeyPairs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_playback_key_pairs(*, body: ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPlaybackKeyPairsResponse`
- **Returns (raw)**: `ApiResult[ListPlaybackKeyPairsResponse, ListPlaybackKeyPairsErrorBody]`
- **Error**: `ListPlaybackKeyPairsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPlaybackKeyPairsRequest` | `amazon_interactive_video_service/models/list_playback_key_pairs_request.py` |
| `ListPlaybackKeyPairsRequestDict` | `amazon_interactive_video_service/models/list_playback_key_pairs_request.py` |
| `ListPlaybackKeyPairsResponse` | `amazon_interactive_video_service/models/list_playback_key_pairs_response.py` |
| `ListPlaybackKeyPairsErrorBody` | `amazon_interactive_video_service/errors/list_playback_key_pairs_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |

