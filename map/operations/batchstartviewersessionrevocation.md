<!-- Generated file — do not edit; regenerated with the SDK. -->

# Batchstartviewersessionrevocation — operations

Accessor: `client.batchstartviewersessionrevocation` · Source: `amazon_interactive_video_service/apis/batchstartviewersessionrevocation.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.batchstartviewersessionrevocation.batch_start_viewer_session_revocation

- **Route**: `POST /BatchStartViewerSessionRevocation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_start_viewer_session_revocation(*, body: BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchStartViewerSessionRevocationResponse`
- **Returns (raw)**: `ApiResult[BatchStartViewerSessionRevocationResponse, BatchStartViewerSessionRevocationErrorBody]`
- **Error**: `BatchStartViewerSessionRevocationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchStartViewerSessionRevocationRequest` | `amazon_interactive_video_service/models/batch_start_viewer_session_revocation_request.py` |
| `BatchStartViewerSessionRevocationRequestDict` | `amazon_interactive_video_service/models/batch_start_viewer_session_revocation_request.py` |
| `BatchStartViewerSessionRevocationResponse` | `amazon_interactive_video_service/models/batch_start_viewer_session_revocation_response.py` |
| `BatchStartViewerSessionRevocationErrorBody` | `amazon_interactive_video_service/errors/batch_start_viewer_session_revocation_error.py` |
| `ValidationException` | `amazon_interactive_video_service/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_interactive_video_service/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_interactive_video_service/models/throttling_exception.py` |

