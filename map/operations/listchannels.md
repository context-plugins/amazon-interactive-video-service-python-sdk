<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listchannels — operations

Accessor: `client.listchannels` · Source: `amazon_interactive_video_service/apis/listchannels.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listchannels.list_channels

- **Route**: `POST /ListChannels`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_channels(*, body: ListChannelsRequest | ListChannelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListChannelsResponse`
- **Returns (raw)**: `ApiResult[ListChannelsResponse, ListChannelsErrorBody]`
- **Error**: `ListChannelsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListChannelsRequest` | `amazon_interactive_video_service/models/list_channels_request.py` |
| `ListChannelsRequestDict` | `amazon_interactive_video_service/models/list_channels_request.py` |
| `ListChannelsResponse` | `amazon_interactive_video_service/models/list_channels_response.py` |
| `ListChannelsErrorBody` | `amazon_interactive_video_service/errors/list_channels_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |

