<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getplaybackkeypair — operations

Accessor: `client.getplaybackkeypair` · Source: `amazon_interactive_video_service/apis/getplaybackkeypair.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getplaybackkeypair.get_playback_key_pair

- **Route**: `POST /GetPlaybackKeyPair`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_playback_key_pair(*, body: GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetPlaybackKeyPairResponse`
- **Returns (raw)**: `ApiResult[GetPlaybackKeyPairResponse, GetPlaybackKeyPairErrorBody]`
- **Error**: `GetPlaybackKeyPairErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPlaybackKeyPairRequest` | `amazon_interactive_video_service/models/get_playback_key_pair_request.py` |
| `GetPlaybackKeyPairRequestDict` | `amazon_interactive_video_service/models/get_playback_key_pair_request.py` |
| `GetPlaybackKeyPairResponse` | `amazon_interactive_video_service/models/get_playback_key_pair_response.py` |
| `GetPlaybackKeyPairErrorBody` | `amazon_interactive_video_service/errors/get_playback_key_pair_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

