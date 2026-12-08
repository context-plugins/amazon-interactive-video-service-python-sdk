<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getstream — operations

Accessor: `client.getstream` · Source: `amazon_interactive_video_service/apis/getstream.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getstream.get_stream

- **Route**: `POST /GetStream`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_stream(*, body: GetStreamRequest | GetStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetStreamResponse`
- **Returns (raw)**: `ApiResult[GetStreamResponse, GetStreamErrorBody]`
- **Error**: `GetStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ChannelNotBroadcasting` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStreamRequest` | `amazon_interactive_video_service/models/get_stream_request.py` |
| `GetStreamRequestDict` | `amazon_interactive_video_service/models/get_stream_request.py` |
| `GetStreamResponse` | `amazon_interactive_video_service/models/get_stream_response.py` |
| `GetStreamErrorBody` | `amazon_interactive_video_service/errors/get_stream_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ChannelNotBroadcasting` | `amazon_interactive_video_service/models/channel_not_broadcasting.py` |

