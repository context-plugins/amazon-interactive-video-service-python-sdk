<!-- Generated file — do not edit; regenerated with the SDK. -->

# Stopstream — operations

Accessor: `client.stopstream` · Source: `amazon_interactive_video_service/apis/stopstream.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stopstream.stop_stream

- **Route**: `POST /StopStream`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_stream(*, body: StopStreamRequest | StopStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopStreamErrorBody]`
- **Error**: `StopStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ChannelNotBroadcasting` [404] · `StreamUnavailable` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopStreamRequest` | `amazon_interactive_video_service/models/stop_stream_request.py` |
| `StopStreamRequestDict` | `amazon_interactive_video_service/models/stop_stream_request.py` |
| `StopStreamErrorBody` | `amazon_interactive_video_service/errors/stop_stream_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ChannelNotBroadcasting` | `amazon_interactive_video_service/models/channel_not_broadcasting.py` |
| `StreamUnavailable` | `amazon_interactive_video_service/models/stream_unavailable.py` |

