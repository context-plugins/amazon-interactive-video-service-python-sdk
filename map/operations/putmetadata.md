<!-- Generated file — do not edit; regenerated with the SDK. -->

# Putmetadata — operations

Accessor: `client.putmetadata` · Source: `amazon_interactive_video_service/apis/putmetadata.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.putmetadata.put_metadata

- **Route**: `POST /PutMetadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_metadata(*, body: PutMetadataRequest | PutMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PutMetadataErrorBody]`
- **Error**: `PutMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ChannelNotBroadcasting` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutMetadataRequest` | `amazon_interactive_video_service/models/put_metadata_request.py` |
| `PutMetadataRequestDict` | `amazon_interactive_video_service/models/put_metadata_request.py` |
| `PutMetadataErrorBody` | `amazon_interactive_video_service/errors/put_metadata_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ChannelNotBroadcasting` | `amazon_interactive_video_service/models/channel_not_broadcasting.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |

