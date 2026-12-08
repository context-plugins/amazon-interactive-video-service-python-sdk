<!-- Generated file — do not edit; regenerated with the SDK. -->

# Updatechannel — operations

Accessor: `client.updatechannel` · Source: `amazon_interactive_video_service/apis/updatechannel.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.updatechannel.update_channel

- **Route**: `POST /UpdateChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_channel(*, body: UpdateChannelRequest | UpdateChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateChannelResponse`
- **Returns (raw)**: `ApiResult[UpdateChannelResponse, UpdateChannelErrorBody]`
- **Error**: `UpdateChannelErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateChannelRequest` | `amazon_interactive_video_service/models/update_channel_request.py` |
| `UpdateChannelRequestDict` | `amazon_interactive_video_service/models/update_channel_request.py` |
| `UpdateChannelResponse` | `amazon_interactive_video_service/models/update_channel_response.py` |
| `UpdateChannelErrorBody` | `amazon_interactive_video_service/errors/update_channel_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_interactive_video_service/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |

