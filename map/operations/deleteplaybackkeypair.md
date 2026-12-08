<!-- Generated file — do not edit; regenerated with the SDK. -->

# Deleteplaybackkeypair — operations

Accessor: `client.deleteplaybackkeypair` · Source: `amazon_interactive_video_service/apis/deleteplaybackkeypair.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.deleteplaybackkeypair.delete_playback_key_pair

- **Route**: `POST /DeletePlaybackKeyPair`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_playback_key_pair(*, body: DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePlaybackKeyPairErrorBody]`
- **Error**: `DeletePlaybackKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePlaybackKeyPairRequest` | `amazon_interactive_video_service/models/delete_playback_key_pair_request.py` |
| `DeletePlaybackKeyPairRequestDict` | `amazon_interactive_video_service/models/delete_playback_key_pair_request.py` |
| `DeletePlaybackKeyPairErrorBody` | `amazon_interactive_video_service/errors/delete_playback_key_pair_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

