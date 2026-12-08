<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getstreamsession — operations

Accessor: `client.getstreamsession` · Source: `amazon_interactive_video_service/apis/getstreamsession.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getstreamsession.get_stream_session

- **Route**: `POST /GetStreamSession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_stream_session(*, body: GetStreamSessionRequest | GetStreamSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetStreamSessionResponse`
- **Returns (raw)**: `ApiResult[GetStreamSessionResponse, GetStreamSessionErrorBody]`
- **Error**: `GetStreamSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStreamSessionRequest` | `amazon_interactive_video_service/models/get_stream_session_request.py` |
| `GetStreamSessionRequestDict` | `amazon_interactive_video_service/models/get_stream_session_request.py` |
| `GetStreamSessionResponse` | `amazon_interactive_video_service/models/get_stream_session_response.py` |
| `GetStreamSessionErrorBody` | `amazon_interactive_video_service/errors/get_stream_session_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |

