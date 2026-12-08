<!-- Generated file — do not edit; regenerated with the SDK. -->

# Createstreamkey — operations

Accessor: `client.createstreamkey` · Source: `amazon_interactive_video_service/apis/createstreamkey.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.createstreamkey.create_stream_key

- **Route**: `POST /CreateStreamKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_stream_key(*, body: CreateStreamKeyRequest | CreateStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateStreamKeyResponse`
- **Returns (raw)**: `ApiResult[CreateStreamKeyResponse, CreateStreamKeyErrorBody]`
- **Error**: `CreateStreamKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateStreamKeyRequest` | `amazon_interactive_video_service/models/create_stream_key_request.py` |
| `CreateStreamKeyRequestDict` | `amazon_interactive_video_service/models/create_stream_key_request.py` |
| `CreateStreamKeyResponse` | `amazon_interactive_video_service/models/create_stream_key_response.py` |
| `CreateStreamKeyErrorBody` | `amazon_interactive_video_service/errors/create_stream_key_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_interactive_video_service/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

