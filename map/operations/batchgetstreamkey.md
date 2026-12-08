<!-- Generated file — do not edit; regenerated with the SDK. -->

# Batchgetstreamkey — operations

Accessor: `client.batchgetstreamkey` · Source: `amazon_interactive_video_service/apis/batchgetstreamkey.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.batchgetstreamkey.batch_get_stream_key

- **Route**: `POST /BatchGetStreamKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_stream_key(*, body: BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetStreamKeyResponse`
- **Returns (raw)**: `ApiResult[BatchGetStreamKeyResponse, BatchGetStreamKeyErrorBody]`
- **Error**: `BatchGetStreamKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailable` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetStreamKeyRequest` | `amazon_interactive_video_service/models/batch_get_stream_key_request.py` |
| `BatchGetStreamKeyRequestDict` | `amazon_interactive_video_service/models/batch_get_stream_key_request.py` |
| `BatchGetStreamKeyResponse` | `amazon_interactive_video_service/models/batch_get_stream_key_response.py` |
| `BatchGetStreamKeyErrorBody` | `amazon_interactive_video_service/errors/batch_get_stream_key_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ServiceUnavailable` | `amazon_interactive_video_service/models/service_unavailable.py` |

