<!-- Generated file — do not edit; regenerated with the SDK. -->

# Liststreamkeys — operations

Accessor: `client.liststreamkeys` · Source: `amazon_interactive_video_service/apis/liststreamkeys.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.liststreamkeys.list_stream_keys

- **Route**: `POST /ListStreamKeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_stream_keys(*, body: ListStreamKeysRequest | ListStreamKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListStreamKeysResponse`
- **Returns (raw)**: `ApiResult[ListStreamKeysResponse, ListStreamKeysErrorBody]`
- **Error**: `ListStreamKeysErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStreamKeysRequest` | `amazon_interactive_video_service/models/list_stream_keys_request.py` |
| `ListStreamKeysRequestDict` | `amazon_interactive_video_service/models/list_stream_keys_request.py` |
| `ListStreamKeysResponse` | `amazon_interactive_video_service/models/list_stream_keys_response.py` |
| `ListStreamKeysErrorBody` | `amazon_interactive_video_service/errors/list_stream_keys_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

