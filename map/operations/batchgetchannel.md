<!-- Generated file — do not edit; regenerated with the SDK. -->

# Batchgetchannel — operations

Accessor: `client.batchgetchannel` · Source: `amazon_interactive_video_service/apis/batchgetchannel.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.batchgetchannel.batch_get_channel

- **Route**: `POST /BatchGetChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_channel(*, body: BatchGetChannelRequest | BatchGetChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetChannelResponse`
- **Returns (raw)**: `ApiResult[BatchGetChannelResponse, BatchGetChannelErrorBody]`
- **Error**: `BatchGetChannelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailable` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetChannelRequest` | `amazon_interactive_video_service/models/batch_get_channel_request.py` |
| `BatchGetChannelRequestDict` | `amazon_interactive_video_service/models/batch_get_channel_request.py` |
| `BatchGetChannelResponse` | `amazon_interactive_video_service/models/batch_get_channel_response.py` |
| `BatchGetChannelErrorBody` | `amazon_interactive_video_service/errors/batch_get_channel_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ServiceUnavailable` | `amazon_interactive_video_service/models/service_unavailable.py` |

