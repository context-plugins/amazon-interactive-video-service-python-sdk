<!-- Generated file — do not edit; regenerated with the SDK. -->

# Liststreamsessions — operations

Accessor: `client.liststreamsessions` · Source: `amazon_interactive_video_service/apis/liststreamsessions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.liststreamsessions.list_stream_sessions

- **Route**: `POST /ListStreamSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_stream_sessions(*, body: ListStreamSessionsRequest | ListStreamSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListStreamSessionsResponse`
- **Returns (raw)**: `ApiResult[ListStreamSessionsResponse, ListStreamSessionsErrorBody]`
- **Error**: `ListStreamSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStreamSessionsRequest` | `amazon_interactive_video_service/models/list_stream_sessions_request.py` |
| `ListStreamSessionsRequestDict` | `amazon_interactive_video_service/models/list_stream_sessions_request.py` |
| `ListStreamSessionsResponse` | `amazon_interactive_video_service/models/list_stream_sessions_response.py` |
| `ListStreamSessionsErrorBody` | `amazon_interactive_video_service/errors/list_stream_sessions_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

