<!-- Generated file — do not edit; regenerated with the SDK. -->

# Startviewersessionrevocation — operations

Accessor: `client.startviewersessionrevocation` · Source: `amazon_interactive_video_service/apis/startviewersessionrevocation.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.startviewersessionrevocation.start_viewer_session_revocation

- **Route**: `POST /StartViewerSessionRevocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_viewer_session_revocation(*, body: StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartViewerSessionRevocationErrorBody]`
- **Error**: `StartViewerSessionRevocationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartViewerSessionRevocationRequest` | `amazon_interactive_video_service/models/start_viewer_session_revocation_request.py` |
| `StartViewerSessionRevocationRequestDict` | `amazon_interactive_video_service/models/start_viewer_session_revocation_request.py` |
| `StartViewerSessionRevocationErrorBody` | `amazon_interactive_video_service/errors/start_viewer_session_revocation_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_interactive_video_service/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |
| `InternalServerException` | `amazon_interactive_video_service/models/internal_server_exception.py` |

