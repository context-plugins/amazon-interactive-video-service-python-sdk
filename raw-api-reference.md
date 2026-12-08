# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonInteractiveVideoServiceClient](amazon_interactive_video_service/client.py)

## Batchgetchannel

> Source: [Batchgetchannel](amazon_interactive_video_service/apis/batchgetchannel.py)

<details>
<summary><code>def batch_get_channel(*, body: BatchGetChannelRequest | BatchGetChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetChannelResponse, BatchGetChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs GetChannel on multiple ARNs simultaneously.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batchgetchannel.with_raw_response.batch_get_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetChannelErrorBody
```

**Async**

```python
result = await async_client.batchgetchannel.with_raw_response.batch_get_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetChannelRequest](amazon_interactive_video_service/models/batch_get_channel_request.py) \| [BatchGetChannelRequestDict](amazon_interactive_video_service/models/batch_get_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[BatchGetChannelResponse](amazon_interactive_video_service/models/batch_get_channel_response.py), [BatchGetChannelErrorBody](amazon_interactive_video_service/errors/batch_get_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetChannelResponse](amazon_interactive_video_service/models/batch_get_channel_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetChannelErrorBody](amazon_interactive_video_service/errors/batch_get_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailable](amazon_interactive_video_service/models/service_unavailable.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Batchgetstreamkey

> Source: [Batchgetstreamkey](amazon_interactive_video_service/apis/batchgetstreamkey.py)

<details>
<summary><code>def batch_get_stream_key(*, body: BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetStreamKeyResponse, BatchGetStreamKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs GetStreamKey on multiple ARNs simultaneously.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batchgetstreamkey.with_raw_response.batch_get_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetStreamKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetStreamKeyErrorBody
```

**Async**

```python
result = await async_client.batchgetstreamkey.with_raw_response.batch_get_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetStreamKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetStreamKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetStreamKeyRequest](amazon_interactive_video_service/models/batch_get_stream_key_request.py) \| [BatchGetStreamKeyRequestDict](amazon_interactive_video_service/models/batch_get_stream_key_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[BatchGetStreamKeyResponse](amazon_interactive_video_service/models/batch_get_stream_key_response.py), [BatchGetStreamKeyErrorBody](amazon_interactive_video_service/errors/batch_get_stream_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetStreamKeyResponse](amazon_interactive_video_service/models/batch_get_stream_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetStreamKeyErrorBody](amazon_interactive_video_service/errors/batch_get_stream_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 503 | <code>[ServiceUnavailable](amazon_interactive_video_service/models/service_unavailable.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Batchstartviewersessionrevocation

> Source: [Batchstartviewersessionrevocation](amazon_interactive_video_service/apis/batchstartviewersessionrevocation.py)

<details>
<summary><code>def batch_start_viewer_session_revocation(*, body: BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchStartViewerSessionRevocationResponse, BatchStartViewerSessionRevocationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs StartViewerSessionRevocation on multiple channel ARN and viewer ID pairs simultaneously.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batchstartviewersessionrevocation.with_raw_response.batch_start_viewer_session_revocation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchStartViewerSessionRevocationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchStartViewerSessionRevocationErrorBody
```

**Async**

```python
result = await async_client.batchstartviewersessionrevocation.with_raw_response.batch_start_viewer_session_revocation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchStartViewerSessionRevocationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchStartViewerSessionRevocationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchStartViewerSessionRevocationRequest](amazon_interactive_video_service/models/batch_start_viewer_session_revocation_request.py) \| [BatchStartViewerSessionRevocationRequestDict](amazon_interactive_video_service/models/batch_start_viewer_session_revocation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[BatchStartViewerSessionRevocationResponse](amazon_interactive_video_service/models/batch_start_viewer_session_revocation_response.py), [BatchStartViewerSessionRevocationErrorBody](amazon_interactive_video_service/errors/batch_start_viewer_session_revocation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchStartViewerSessionRevocationResponse](amazon_interactive_video_service/models/batch_start_viewer_session_revocation_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchStartViewerSessionRevocationErrorBody](amazon_interactive_video_service/errors/batch_start_viewer_session_revocation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createchannel

> Source: [Createchannel](amazon_interactive_video_service/apis/createchannel.py)

<details>
<summary><code>def create_channel(*, body: CreateChannelRequest | CreateChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateChannelResponse, CreateChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new channel and an associated stream key to start streaming.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.createchannel.with_raw_response.create_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChannelErrorBody
```

**Async**

```python
result = await async_client.createchannel.with_raw_response.create_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateChannelRequest](amazon_interactive_video_service/models/create_channel_request.py) \| [CreateChannelRequestDict](amazon_interactive_video_service/models/create_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateChannelResponse](amazon_interactive_video_service/models/create_channel_response.py), [CreateChannelErrorBody](amazon_interactive_video_service/errors/create_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateChannelResponse](amazon_interactive_video_service/models/create_channel_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateChannelErrorBody](amazon_interactive_video_service/errors/create_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createrecordingconfiguration

> Source: [Createrecordingconfiguration](amazon_interactive_video_service/apis/createrecordingconfiguration.py)

<details>
<summary><code>def create_recording_configuration(*, body: CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRecordingConfigurationResponse, CreateRecordingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new recording configuration, used to enable recording to Amazon S3. Known issue: In the us-east-1 region, if you use the Amazon Web Services CLI to create a recording configuration, it returns success even if the S3 bucket is in a different region. In this case, the state of the recording configuration is CREATE_FAILED (instead of ACTIVE). (In other regions, the CLI correctly returns failure if the bucket is in a different region.) Workaround: Ensure that your S3 bucket is in the same region as the recording configuration. If you create a recording configuration in a different region as your S3 bucket, delete that recording configuration and create a new one with an S3 bucket from the correct region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.createrecordingconfiguration.with_raw_response.create_recording_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRecordingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRecordingConfigurationErrorBody
```

**Async**

```python
result = await async_client.createrecordingconfiguration.with_raw_response.create_recording_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRecordingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRecordingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateRecordingConfigurationRequest](amazon_interactive_video_service/models/create_recording_configuration_request.py) \| [CreateRecordingConfigurationRequestDict](amazon_interactive_video_service/models/create_recording_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateRecordingConfigurationResponse](amazon_interactive_video_service/models/create_recording_configuration_response.py), [CreateRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/create_recording_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRecordingConfigurationResponse](amazon_interactive_video_service/models/create_recording_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/create_recording_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createstreamkey

> Source: [Createstreamkey](amazon_interactive_video_service/apis/createstreamkey.py)

<details>
<summary><code>def create_stream_key(*, body: CreateStreamKeyRequest | CreateStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStreamKeyResponse, CreateStreamKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a stream key, used to initiate a stream, for the specified channel ARN. Note that CreateChannel creates a stream key. If you subsequently use CreateStreamKey on the same channel, it will fail because a stream key already exists and there is a limit of 1 stream key per channel. To reset the stream key on a channel, use DeleteStreamKey and then CreateStreamKey.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.createstreamkey.with_raw_response.create_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamKeyErrorBody
```

**Async**

```python
result = await async_client.createstreamkey.with_raw_response.create_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStreamKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStreamKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateStreamKeyRequest](amazon_interactive_video_service/models/create_stream_key_request.py) \| [CreateStreamKeyRequestDict](amazon_interactive_video_service/models/create_stream_key_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateStreamKeyResponse](amazon_interactive_video_service/models/create_stream_key_response.py), [CreateStreamKeyErrorBody](amazon_interactive_video_service/errors/create_stream_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStreamKeyResponse](amazon_interactive_video_service/models/create_stream_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStreamKeyErrorBody](amazon_interactive_video_service/errors/create_stream_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletechannel

> Source: [Deletechannel](amazon_interactive_video_service/apis/deletechannel.py)

<details>
<summary><code>def delete_channel(*, body: DeleteChannelRequest | DeleteChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified channel and its associated stream keys. If you try to delete a live channel, you will get an error (409 ConflictException). To delete a channel that is live, call StopStream, wait for the Amazon EventBridge "Stream End" event (to verify that the stream's state is no longer Live), then call DeleteChannel. (See Using EventBridge with Amazon IVS.)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deletechannel.with_raw_response.delete_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteChannelErrorBody
```

**Async**

```python
result = await async_client.deletechannel.with_raw_response.delete_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteChannelRequest](amazon_interactive_video_service/models/delete_channel_request.py) \| [DeleteChannelRequestDict](amazon_interactive_video_service/models/delete_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeleteChannelErrorBody](amazon_interactive_video_service/errors/delete_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteChannelErrorBody](amazon_interactive_video_service/errors/delete_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deleteplaybackkeypair

> Source: [Deleteplaybackkeypair](amazon_interactive_video_service/apis/deleteplaybackkeypair.py)

<details>
<summary><code>def delete_playback_key_pair(*, body: DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePlaybackKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified authorization key pair. This invalidates future viewer tokens generated using the key pair’s privateKey. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deleteplaybackkeypair.with_raw_response.delete_playback_key_pair()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePlaybackKeyPairErrorBody
```

**Async**

```python
result = await async_client.deleteplaybackkeypair.with_raw_response.delete_playback_key_pair()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePlaybackKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeletePlaybackKeyPairRequest](amazon_interactive_video_service/models/delete_playback_key_pair_request.py) \| [DeletePlaybackKeyPairRequestDict](amazon_interactive_video_service/models/delete_playback_key_pair_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/delete_playback_key_pair_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/delete_playback_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deleterecordingconfiguration

> Source: [Deleterecordingconfiguration](amazon_interactive_video_service/apis/deleterecordingconfiguration.py)

<details>
<summary><code>def delete_recording_configuration(*, body: DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRecordingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the recording configuration for the specified ARN. If you try to delete a recording configuration that is associated with a channel, you will get an error (409 ConflictException). To avoid this, for all channels that reference the recording configuration, first use UpdateChannel to set the recordingConfigurationArn field to an empty string, then use DeleteRecordingConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deleterecordingconfiguration.with_raw_response.delete_recording_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRecordingConfigurationErrorBody
```

**Async**

```python
result = await async_client.deleterecordingconfiguration.with_raw_response.delete_recording_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRecordingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteRecordingConfigurationRequest](amazon_interactive_video_service/models/delete_recording_configuration_request.py) \| [DeleteRecordingConfigurationRequestDict](amazon_interactive_video_service/models/delete_recording_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeleteRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/delete_recording_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/delete_recording_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletestreamkey

> Source: [Deletestreamkey](amazon_interactive_video_service/apis/deletestreamkey.py)

<details>
<summary><code>def delete_stream_key(*, body: DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteStreamKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the stream key for the specified ARN, so it can no longer be used to stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.deletestreamkey.with_raw_response.delete_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamKeyErrorBody
```

**Async**

```python
result = await async_client.deletestreamkey.with_raw_response.delete_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStreamKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteStreamKeyRequest](amazon_interactive_video_service/models/delete_stream_key_request.py) \| [DeleteStreamKeyRequestDict](amazon_interactive_video_service/models/delete_stream_key_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeleteStreamKeyErrorBody](amazon_interactive_video_service/errors/delete_stream_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStreamKeyErrorBody](amazon_interactive_video_service/errors/delete_stream_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getchannel

> Source: [Getchannel](amazon_interactive_video_service/apis/getchannel.py)

<details>
<summary><code>def get_channel(*, body: GetChannelRequest | GetChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetChannelResponse, GetChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the channel configuration for the specified channel ARN. See also BatchGetChannel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.getchannel.with_raw_response.get_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetChannelErrorBody
```

**Async**

```python
result = await async_client.getchannel.with_raw_response.get_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetChannelRequest](amazon_interactive_video_service/models/get_channel_request.py) \| [GetChannelRequestDict](amazon_interactive_video_service/models/get_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetChannelResponse](amazon_interactive_video_service/models/get_channel_response.py), [GetChannelErrorBody](amazon_interactive_video_service/errors/get_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetChannelResponse](amazon_interactive_video_service/models/get_channel_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetChannelErrorBody](amazon_interactive_video_service/errors/get_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getplaybackkeypair

> Source: [Getplaybackkeypair](amazon_interactive_video_service/apis/getplaybackkeypair.py)

<details>
<summary><code>def get_playback_key_pair(*, body: GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPlaybackKeyPairResponse, GetPlaybackKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a specified playback authorization key pair and returns the arn and fingerprint. The privateKey held by the caller can be used to generate viewer authorization tokens, to grant viewers access to private channels. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.getplaybackkeypair.with_raw_response.get_playback_key_pair()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPlaybackKeyPairResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaybackKeyPairErrorBody
```

**Async**

```python
result = await async_client.getplaybackkeypair.with_raw_response.get_playback_key_pair()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPlaybackKeyPairResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaybackKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetPlaybackKeyPairRequest](amazon_interactive_video_service/models/get_playback_key_pair_request.py) \| [GetPlaybackKeyPairRequestDict](amazon_interactive_video_service/models/get_playback_key_pair_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetPlaybackKeyPairResponse](amazon_interactive_video_service/models/get_playback_key_pair_response.py), [GetPlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/get_playback_key_pair_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPlaybackKeyPairResponse](amazon_interactive_video_service/models/get_playback_key_pair_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/get_playback_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getrecordingconfiguration

> Source: [Getrecordingconfiguration](amazon_interactive_video_service/apis/getrecordingconfiguration.py)

<details>
<summary><code>def get_recording_configuration(*, body: GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRecordingConfigurationResponse, GetRecordingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the recording configuration for the specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.getrecordingconfiguration.with_raw_response.get_recording_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRecordingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordingConfigurationErrorBody
```

**Async**

```python
result = await async_client.getrecordingconfiguration.with_raw_response.get_recording_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRecordingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetRecordingConfigurationRequest](amazon_interactive_video_service/models/get_recording_configuration_request.py) \| [GetRecordingConfigurationRequestDict](amazon_interactive_video_service/models/get_recording_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetRecordingConfigurationResponse](amazon_interactive_video_service/models/get_recording_configuration_response.py), [GetRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/get_recording_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRecordingConfigurationResponse](amazon_interactive_video_service/models/get_recording_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/get_recording_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getstream

> Source: [Getstream](amazon_interactive_video_service/apis/getstream.py)

<details>
<summary><code>def get_stream(*, body: GetStreamRequest | GetStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStreamResponse, GetStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the active (live) stream on a specified channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.getstream.with_raw_response.get_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamErrorBody
```

**Async**

```python
result = await async_client.getstream.with_raw_response.get_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetStreamRequest](amazon_interactive_video_service/models/get_stream_request.py) \| [GetStreamRequestDict](amazon_interactive_video_service/models/get_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetStreamResponse](amazon_interactive_video_service/models/get_stream_response.py), [GetStreamErrorBody](amazon_interactive_video_service/errors/get_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStreamResponse](amazon_interactive_video_service/models/get_stream_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStreamErrorBody](amazon_interactive_video_service/errors/get_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ChannelNotBroadcasting](amazon_interactive_video_service/models/channel_not_broadcasting.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getstreamkey

> Source: [Getstreamkey](amazon_interactive_video_service/apis/getstreamkey.py)

<details>
<summary><code>def get_stream_key(*, body: GetStreamKeyRequest | GetStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStreamKeyResponse, GetStreamKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets stream-key information for a specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.getstreamkey.with_raw_response.get_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamKeyErrorBody
```

**Async**

```python
result = await async_client.getstreamkey.with_raw_response.get_stream_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetStreamKeyRequest](amazon_interactive_video_service/models/get_stream_key_request.py) \| [GetStreamKeyRequestDict](amazon_interactive_video_service/models/get_stream_key_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetStreamKeyResponse](amazon_interactive_video_service/models/get_stream_key_response.py), [GetStreamKeyErrorBody](amazon_interactive_video_service/errors/get_stream_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStreamKeyResponse](amazon_interactive_video_service/models/get_stream_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStreamKeyErrorBody](amazon_interactive_video_service/errors/get_stream_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getstreamsession

> Source: [Getstreamsession](amazon_interactive_video_service/apis/getstreamsession.py)

<details>
<summary><code>def get_stream_session(*, body: GetStreamSessionRequest | GetStreamSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStreamSessionResponse, GetStreamSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets metadata on a specified stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.getstreamsession.with_raw_response.get_stream_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamSessionErrorBody
```

**Async**

```python
result = await async_client.getstreamsession.with_raw_response.get_stream_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStreamSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetStreamSessionRequest](amazon_interactive_video_service/models/get_stream_session_request.py) \| [GetStreamSessionRequestDict](amazon_interactive_video_service/models/get_stream_session_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetStreamSessionResponse](amazon_interactive_video_service/models/get_stream_session_response.py), [GetStreamSessionErrorBody](amazon_interactive_video_service/errors/get_stream_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStreamSessionResponse](amazon_interactive_video_service/models/get_stream_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStreamSessionErrorBody](amazon_interactive_video_service/errors/get_stream_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Importplaybackkeypair

> Source: [Importplaybackkeypair](amazon_interactive_video_service/apis/importplaybackkeypair.py)

<details>
<summary><code>def import_playback_key_pair(*, body: ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ImportPlaybackKeyPairResponse, ImportPlaybackKeyPairErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Imports the public portion of a new key pair and returns its arn and fingerprint. The privateKey can then be used to generate viewer authorization tokens, to grant viewers access to private channels. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.importplaybackkeypair.with_raw_response.import_playback_key_pair()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportPlaybackKeyPairResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportPlaybackKeyPairErrorBody
```

**Async**

```python
result = await async_client.importplaybackkeypair.with_raw_response.import_playback_key_pair()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportPlaybackKeyPairResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportPlaybackKeyPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportPlaybackKeyPairRequest](amazon_interactive_video_service/models/import_playback_key_pair_request.py) \| [ImportPlaybackKeyPairRequestDict](amazon_interactive_video_service/models/import_playback_key_pair_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ImportPlaybackKeyPairResponse](amazon_interactive_video_service/models/import_playback_key_pair_response.py), [ImportPlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/import_playback_key_pair_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ImportPlaybackKeyPairResponse](amazon_interactive_video_service/models/import_playback_key_pair_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportPlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/import_playback_key_pair_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listchannels

> Source: [Listchannels](amazon_interactive_video_service/apis/listchannels.py)

<details>
<summary><code>def list_channels(*, body: ListChannelsRequest | ListChannelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListChannelsResponse, ListChannelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all channels in your account, in the Amazon Web Services region where the API request is processed. This list can be filtered to match a specified name or recording-configuration ARN. Filters are mutually exclusive and cannot be used together. If you try to use both filters, you will get an error (409 ConflictException).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listchannels.with_raw_response.list_channels()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListChannelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListChannelsErrorBody
```

**Async**

```python
result = await async_client.listchannels.with_raw_response.list_channels()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListChannelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListChannelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListChannelsRequest](amazon_interactive_video_service/models/list_channels_request.py) \| [ListChannelsRequestDict](amazon_interactive_video_service/models/list_channels_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListChannelsResponse](amazon_interactive_video_service/models/list_channels_response.py), [ListChannelsErrorBody](amazon_interactive_video_service/errors/list_channels_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListChannelsResponse](amazon_interactive_video_service/models/list_channels_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListChannelsErrorBody](amazon_interactive_video_service/errors/list_channels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listplaybackkeypairs

> Source: [Listplaybackkeypairs](amazon_interactive_video_service/apis/listplaybackkeypairs.py)

<details>
<summary><code>def list_playback_key_pairs(*, body: ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPlaybackKeyPairsResponse, ListPlaybackKeyPairsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about playback key pairs. For more information, see Setting Up Private Channels in the Amazon IVS User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listplaybackkeypairs.with_raw_response.list_playback_key_pairs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPlaybackKeyPairsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlaybackKeyPairsErrorBody
```

**Async**

```python
result = await async_client.listplaybackkeypairs.with_raw_response.list_playback_key_pairs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPlaybackKeyPairsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlaybackKeyPairsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListPlaybackKeyPairsRequest](amazon_interactive_video_service/models/list_playback_key_pairs_request.py) \| [ListPlaybackKeyPairsRequestDict](amazon_interactive_video_service/models/list_playback_key_pairs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListPlaybackKeyPairsResponse](amazon_interactive_video_service/models/list_playback_key_pairs_response.py), [ListPlaybackKeyPairsErrorBody](amazon_interactive_video_service/errors/list_playback_key_pairs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPlaybackKeyPairsResponse](amazon_interactive_video_service/models/list_playback_key_pairs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPlaybackKeyPairsErrorBody](amazon_interactive_video_service/errors/list_playback_key_pairs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listrecordingconfigurations

> Source: [Listrecordingconfigurations](amazon_interactive_video_service/apis/listrecordingconfigurations.py)

<details>
<summary><code>def list_recording_configurations(*, body: ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRecordingConfigurationsResponse, ListRecordingConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all recording configurations in your account, in the Amazon Web Services region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listrecordingconfigurations.with_raw_response.list_recording_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRecordingConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecordingConfigurationsErrorBody
```

**Async**

```python
result = await async_client.listrecordingconfigurations.with_raw_response.list_recording_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRecordingConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecordingConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListRecordingConfigurationsRequest](amazon_interactive_video_service/models/list_recording_configurations_request.py) \| [ListRecordingConfigurationsRequestDict](amazon_interactive_video_service/models/list_recording_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListRecordingConfigurationsResponse](amazon_interactive_video_service/models/list_recording_configurations_response.py), [ListRecordingConfigurationsErrorBody](amazon_interactive_video_service/errors/list_recording_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRecordingConfigurationsResponse](amazon_interactive_video_service/models/list_recording_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRecordingConfigurationsErrorBody](amazon_interactive_video_service/errors/list_recording_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Liststreamkeys

> Source: [Liststreamkeys](amazon_interactive_video_service/apis/liststreamkeys.py)

<details>
<summary><code>def list_stream_keys(*, body: ListStreamKeysRequest | ListStreamKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamKeysResponse, ListStreamKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about stream keys for the specified channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.liststreamkeys.with_raw_response.list_stream_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamKeysErrorBody
```

**Async**

```python
result = await async_client.liststreamkeys.with_raw_response.list_stream_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListStreamKeysRequest](amazon_interactive_video_service/models/list_stream_keys_request.py) \| [ListStreamKeysRequestDict](amazon_interactive_video_service/models/list_stream_keys_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListStreamKeysResponse](amazon_interactive_video_service/models/list_stream_keys_response.py), [ListStreamKeysErrorBody](amazon_interactive_video_service/errors/list_stream_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamKeysResponse](amazon_interactive_video_service/models/list_stream_keys_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamKeysErrorBody](amazon_interactive_video_service/errors/list_stream_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Liststreams

> Source: [Liststreams](amazon_interactive_video_service/apis/liststreams.py)

<details>
<summary><code>def list_streams(*, body: ListStreamsRequest | ListStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamsResponse, ListStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about live streams in your account, in the Amazon Web Services region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.liststreams.with_raw_response.list_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

**Async**

```python
result = await async_client.liststreams.with_raw_response.list_streams()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListStreamsRequest](amazon_interactive_video_service/models/list_streams_request.py) \| [ListStreamsRequestDict](amazon_interactive_video_service/models/list_streams_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListStreamsResponse](amazon_interactive_video_service/models/list_streams_response.py), [ListStreamsErrorBody](amazon_interactive_video_service/errors/list_streams_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamsResponse](amazon_interactive_video_service/models/list_streams_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamsErrorBody](amazon_interactive_video_service/errors/list_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Liststreamsessions

> Source: [Liststreamsessions](amazon_interactive_video_service/apis/liststreamsessions.py)

<details>
<summary><code>def list_stream_sessions(*, body: ListStreamSessionsRequest | ListStreamSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStreamSessionsResponse, ListStreamSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a summary of current and previous streams for a specified channel in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.liststreamsessions.with_raw_response.list_stream_sessions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamSessionsErrorBody
```

**Async**

```python
result = await async_client.liststreamsessions.with_raw_response.list_stream_sessions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStreamSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListStreamSessionsRequest](amazon_interactive_video_service/models/list_stream_sessions_request.py) \| [ListStreamSessionsRequestDict](amazon_interactive_video_service/models/list_stream_sessions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListStreamSessionsResponse](amazon_interactive_video_service/models/list_stream_sessions_response.py), [ListStreamSessionsErrorBody](amazon_interactive_video_service/errors/list_stream_sessions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStreamSessionsResponse](amazon_interactive_video_service/models/list_stream_sessions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStreamSessionsErrorBody](amazon_interactive_video_service/errors/list_stream_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_interactive_video_service/apis/operations.py)

<details>
<summary><code>def create_ad_configuration(*, body: CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAdConfigurationResponse, CreateAdConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new ad configuration to be used for server-side ad insertion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAdConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAdConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAdConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAdConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateAdConfigurationRequest](amazon_interactive_video_service/models/create_ad_configuration_request.py) \| [CreateAdConfigurationRequestDict](amazon_interactive_video_service/models/create_ad_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateAdConfigurationResponse](amazon_interactive_video_service/models/create_ad_configuration_response.py), [CreateAdConfigurationErrorBody](amazon_interactive_video_service/errors/create_ad_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAdConfigurationResponse](amazon_interactive_video_service/models/create_ad_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAdConfigurationErrorBody](amazon_interactive_video_service/errors/create_ad_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_chat_token(*, body: CreateChatTokenRequest | CreateChatTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateChatTokenResponse, CreateChatTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an encrypted token that is used by a chat participant to establish an individual WebSocket chat connection to a room. When the token is used to connect to chat, the connection is valid for the session duration specified in the request. The token becomes invalid at the token-expiration timestamp included in the response. Use the capabilities field to permit an end user to send messages or moderate a room. The attributes field securely attaches structured data to the chat session; the data is included within each message sent by the end user and received by other participants in the room. Common use cases for attributes include passing end-user profile data like an icon, display name, colors, badges, and other display features. Encryption keys are owned by Amazon IVS Chat and never used directly by your application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_chat_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateChatTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChatTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_chat_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateChatTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateChatTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateChatTokenRequest](amazon_interactive_video_service/models/create_chat_token_request.py) \| [CreateChatTokenRequestDict](amazon_interactive_video_service/models/create_chat_token_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateChatTokenResponse](amazon_interactive_video_service/models/create_chat_token_response.py), [CreateChatTokenErrorBody](amazon_interactive_video_service/errors/create_chat_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateChatTokenResponse](amazon_interactive_video_service/models/create_chat_token_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateChatTokenErrorBody](amazon_interactive_video_service/errors/create_chat_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_encoder_configuration(*, body: CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateEncoderConfigurationResponse, CreateEncoderConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an EncoderConfiguration object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_encoder_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEncoderConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEncoderConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_encoder_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEncoderConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEncoderConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateEncoderConfigurationRequest](amazon_interactive_video_service/models/create_encoder_configuration_request.py) \| [CreateEncoderConfigurationRequestDict](amazon_interactive_video_service/models/create_encoder_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateEncoderConfigurationResponse](amazon_interactive_video_service/models/create_encoder_configuration_response.py), [CreateEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/create_encoder_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateEncoderConfigurationResponse](amazon_interactive_video_service/models/create_encoder_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/create_encoder_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_failover_slate_configuration(*, body: CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFailoverSlateConfigurationResponse, CreateFailoverSlateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new failover slate configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFailoverSlateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFailoverSlateConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFailoverSlateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFailoverSlateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateFailoverSlateConfigurationRequest](amazon_interactive_video_service/models/create_failover_slate_configuration_request.py) \| [CreateFailoverSlateConfigurationRequestDict](amazon_interactive_video_service/models/create_failover_slate_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/create_failover_slate_configuration_response.py), [CreateFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/create_failover_slate_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/create_failover_slate_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/create_failover_slate_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_ingest_configuration(*, body: CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateIngestConfigurationResponse, CreateIngestConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new IngestConfiguration resource, used to specify the ingest protocol for a stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIngestConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIngestConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateIngestConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIngestConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateIngestConfigurationRequest](amazon_interactive_video_service/models/create_ingest_configuration_request.py) \| [CreateIngestConfigurationRequestDict](amazon_interactive_video_service/models/create_ingest_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateIngestConfigurationResponse](amazon_interactive_video_service/models/create_ingest_configuration_response.py), [CreateIngestConfigurationErrorBody](amazon_interactive_video_service/errors/create_ingest_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateIngestConfigurationResponse](amazon_interactive_video_service/models/create_ingest_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateIngestConfigurationErrorBody](amazon_interactive_video_service/errors/create_ingest_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_logging_configuration(*, body: CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLoggingConfigurationResponse, CreateLoggingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a logging configuration that allows clients to store and record sent messages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLoggingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoggingConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLoggingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoggingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateLoggingConfigurationRequest](amazon_interactive_video_service/models/create_logging_configuration_request.py) \| [CreateLoggingConfigurationRequestDict](amazon_interactive_video_service/models/create_logging_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateLoggingConfigurationResponse](amazon_interactive_video_service/models/create_logging_configuration_response.py), [CreateLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/create_logging_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLoggingConfigurationResponse](amazon_interactive_video_service/models/create_logging_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/create_logging_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 402 | <code>[IvschatServiceQuotaExceededException](amazon_interactive_video_service/models/ivschat_service_quota_exceeded_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| 409 | <code>[IvschatConflictException](amazon_interactive_video_service/models/ivschat_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_participant_token(*, body: CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateParticipantTokenResponse, CreateParticipantTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an additional token for a specified stage. This can be done after stage creation or when tokens expire. Tokens always are scoped to the stage for which they are created. Encryption keys are owned by Amazon IVS and never used directly by your application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_participant_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateParticipantTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateParticipantTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_participant_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateParticipantTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateParticipantTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateParticipantTokenRequest](amazon_interactive_video_service/models/create_participant_token_request.py) \| [CreateParticipantTokenRequestDict](amazon_interactive_video_service/models/create_participant_token_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateParticipantTokenResponse](amazon_interactive_video_service/models/create_participant_token_response.py), [CreateParticipantTokenErrorBody](amazon_interactive_video_service/errors/create_participant_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateParticipantTokenResponse](amazon_interactive_video_service/models/create_participant_token_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateParticipantTokenErrorBody](amazon_interactive_video_service/errors/create_participant_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_playback_restriction_policy(*, body: CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePlaybackRestrictionPolicyResponse, CreatePlaybackRestrictionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new playback restriction policy, for constraining playback by countries and/or origins.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePlaybackRestrictionPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlaybackRestrictionPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePlaybackRestrictionPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePlaybackRestrictionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreatePlaybackRestrictionPolicyRequest](amazon_interactive_video_service/models/create_playback_restriction_policy_request.py) \| [CreatePlaybackRestrictionPolicyRequestDict](amazon_interactive_video_service/models/create_playback_restriction_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreatePlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/create_playback_restriction_policy_response.py), [CreatePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/create_playback_restriction_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/create_playback_restriction_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/create_playback_restriction_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_room(*, body: CreateRoomRequest | CreateRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRoomResponse, CreateRoomErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a room that allows clients to connect and pass messages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRoomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoomErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRoomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRoomErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateRoomRequest](amazon_interactive_video_service/models/create_room_request.py) \| [CreateRoomRequestDict](amazon_interactive_video_service/models/create_room_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateRoomResponse](amazon_interactive_video_service/models/create_room_response.py), [CreateRoomErrorBody](amazon_interactive_video_service/errors/create_room_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRoomResponse](amazon_interactive_video_service/models/create_room_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRoomErrorBody](amazon_interactive_video_service/errors/create_room_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 402 | <code>[IvschatServiceQuotaExceededException](amazon_interactive_video_service/models/ivschat_service_quota_exceeded_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| 409 | <code>[IvschatConflictException](amazon_interactive_video_service/models/ivschat_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_stage(*, body: CreateStageRequest | CreateStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStageResponse, CreateStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new stage (and optionally participant tokens).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateStageRequest](amazon_interactive_video_service/models/create_stage_request.py) \| [CreateStageRequestDict](amazon_interactive_video_service/models/create_stage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateStageResponse](amazon_interactive_video_service/models/create_stage_response.py), [CreateStageErrorBody](amazon_interactive_video_service/errors/create_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStageResponse](amazon_interactive_video_service/models/create_stage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStageErrorBody](amazon_interactive_video_service/errors/create_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_storage_configuration(*, body: CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateStorageConfigurationResponse, CreateStorageConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new storage configuration, used to enable recording to Amazon S3. When a StorageConfiguration is created, IVS will modify the S3 bucketPolicy of the provided bucket. This will ensure that IVS has sufficient permissions to write content to the provided bucket.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStorageConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStorageConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateStorageConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStorageConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateStorageConfigurationRequest](amazon_interactive_video_service/models/create_storage_configuration_request.py) \| [CreateStorageConfigurationRequestDict](amazon_interactive_video_service/models/create_storage_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[CreateStorageConfigurationResponse](amazon_interactive_video_service/models/create_storage_configuration_response.py), [CreateStorageConfigurationErrorBody](amazon_interactive_video_service/errors/create_storage_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateStorageConfigurationResponse](amazon_interactive_video_service/models/create_storage_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateStorageConfigurationErrorBody](amazon_interactive_video_service/errors/create_storage_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ad_configuration(*, body: DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAdConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified ad configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAdConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAdConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteAdConfigurationRequest](amazon_interactive_video_service/models/delete_ad_configuration_request.py) \| [DeleteAdConfigurationRequestDict](amazon_interactive_video_service/models/delete_ad_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeleteAdConfigurationErrorBody](amazon_interactive_video_service/errors/delete_ad_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAdConfigurationErrorBody](amazon_interactive_video_service/errors/delete_ad_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_encoder_configuration(*, body: DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteEncoderConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an EncoderConfiguration resource. Ensures that no Compositions are using this template; otherwise, returns an error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_encoder_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEncoderConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_encoder_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEncoderConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteEncoderConfigurationRequest](amazon_interactive_video_service/models/delete_encoder_configuration_request.py) \| [DeleteEncoderConfigurationRequestDict](amazon_interactive_video_service/models/delete_encoder_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/delete_encoder_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/delete_encoder_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_failover_slate_configuration(*, body: DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteFailoverSlateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified failover slate configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFailoverSlateConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFailoverSlateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteFailoverSlateConfigurationRequest](amazon_interactive_video_service/models/delete_failover_slate_configuration_request.py) \| [DeleteFailoverSlateConfigurationRequestDict](amazon_interactive_video_service/models/delete_failover_slate_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeleteFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/delete_failover_slate_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/delete_failover_slate_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ingest_configuration(*, body: DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIngestConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified IngestConfiguration, so it can no longer be used to broadcast. An IngestConfiguration cannot be deleted if the publisher is actively streaming to a stage, unless force is set to true.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIngestConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIngestConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteIngestConfigurationRequest](amazon_interactive_video_service/models/delete_ingest_configuration_request.py) \| [DeleteIngestConfigurationRequestDict](amazon_interactive_video_service/models/delete_ingest_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIngestConfigurationErrorBody](amazon_interactive_video_service/errors/delete_ingest_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteIngestConfigurationErrorBody](amazon_interactive_video_service/errors/delete_ingest_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_logging_configuration(*, body: DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteLoggingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified logging configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoggingConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoggingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteLoggingConfigurationRequest](amazon_interactive_video_service/models/delete_logging_configuration_request.py) \| [DeleteLoggingConfigurationRequestDict](amazon_interactive_video_service/models/delete_logging_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeleteLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/delete_logging_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/delete_logging_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| 409 | <code>[IvschatConflictException](amazon_interactive_video_service/models/ivschat_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_message(*, body: DeleteMessageRequest | DeleteMessageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteMessageResponse, DeleteMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends an event to a specific room which directs clients to delete a specific message; that is, unrender it from view and delete it from the client’s chat history. This event’s EventName is aws:DELETE_MESSAGE. This replicates the DeleteMessage WebSocket operation in the Amazon IVS Chat Messaging API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_message()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMessageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_message()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteMessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteMessageRequest](amazon_interactive_video_service/models/delete_message_request.py) \| [DeleteMessageRequestDict](amazon_interactive_video_service/models/delete_message_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[DeleteMessageResponse](amazon_interactive_video_service/models/delete_message_response.py), [DeleteMessageErrorBody](amazon_interactive_video_service/errors/delete_message_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteMessageResponse](amazon_interactive_video_service/models/delete_message_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMessageErrorBody](amazon_interactive_video_service/errors/delete_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| 429 | <code>[IvschatThrottlingException](amazon_interactive_video_service/models/ivschat_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_playback_restriction_policy(*, body: DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeletePlaybackRestrictionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified playback restriction policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePlaybackRestrictionPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePlaybackRestrictionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeletePlaybackRestrictionPolicyRequest](amazon_interactive_video_service/models/delete_playback_restriction_policy_request.py) \| [DeletePlaybackRestrictionPolicyRequestDict](amazon_interactive_video_service/models/delete_playback_restriction_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeletePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/delete_playback_restriction_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeletePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/delete_playback_restriction_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_public_key(*, body: DeletePublicKeyRequest | DeletePublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeletePublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified public key used to sign stage participant tokens. This invalidates future participant tokens generated using the key pair’s private key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_public_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePublicKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_public_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeletePublicKeyRequest](amazon_interactive_video_service/models/delete_public_key_request.py) \| [DeletePublicKeyRequestDict](amazon_interactive_video_service/models/delete_public_key_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeletePublicKeyErrorBody](amazon_interactive_video_service/errors/delete_public_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeletePublicKeyErrorBody](amazon_interactive_video_service/errors/delete_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_room(*, body: DeleteRoomRequest | DeleteRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteRoomErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified room.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoomErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRoomErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteRoomRequest](amazon_interactive_video_service/models/delete_room_request.py) \| [DeleteRoomRequestDict](amazon_interactive_video_service/models/delete_room_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [DeleteRoomErrorBody](amazon_interactive_video_service/errors/delete_room_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRoomErrorBody](amazon_interactive_video_service/errors/delete_room_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stage(*, body: DeleteStageRequest | DeleteStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Shuts down and deletes the specified stage (disconnecting all participants). This operation also removes the stageArn from the associated IngestConfiguration, if there are participants using the IngestConfiguration to publish to the stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteStageRequest](amazon_interactive_video_service/models/delete_stage_request.py) \| [DeleteStageRequestDict](amazon_interactive_video_service/models/delete_stage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteStageErrorBody](amazon_interactive_video_service/errors/delete_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStageErrorBody](amazon_interactive_video_service/errors/delete_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_storage_configuration(*, body: DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteStorageConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the storage configuration for the specified ARN. If you try to delete a storage configuration that is used by a Composition, you will get an error (409 ConflictException). To avoid this, for all Compositions that reference the storage configuration, first use StopComposition and wait for it to complete, then use DeleteStorageConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStorageConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStorageConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteStorageConfigurationRequest](amazon_interactive_video_service/models/delete_storage_configuration_request.py) \| [DeleteStorageConfigurationRequestDict](amazon_interactive_video_service/models/delete_storage_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteStorageConfigurationErrorBody](amazon_interactive_video_service/errors/delete_storage_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteStorageConfigurationErrorBody](amazon_interactive_video_service/errors/delete_storage_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disconnect_participant(*, body: DisconnectParticipantRequest | DisconnectParticipantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisconnectParticipantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disconnects a specified participant from a specified stage. If the participant is publishing using an IngestConfiguration, DisconnectParticipant also updates the stageArn in the IngestConfiguration to be an empty string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disconnect_participant()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisconnectParticipantErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disconnect_participant()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisconnectParticipantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisconnectParticipantRequest](amazon_interactive_video_service/models/disconnect_participant_request.py) \| [DisconnectParticipantRequestDict](amazon_interactive_video_service/models/disconnect_participant_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DisconnectParticipantErrorBody](amazon_interactive_video_service/errors/disconnect_participant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisconnectParticipantErrorBody](amazon_interactive_video_service/errors/disconnect_participant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disconnect_user(*, body: DisconnectUserRequest | DisconnectUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisconnectUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disconnects all connections using a specified user ID from a room. This replicates the DisconnectUser WebSocket operation in the Amazon IVS Chat Messaging API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disconnect_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisconnectUserErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disconnect_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisconnectUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisconnectUserRequest](amazon_interactive_video_service/models/disconnect_user_request.py) \| [DisconnectUserRequestDict](amazon_interactive_video_service/models/disconnect_user_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [DisconnectUserErrorBody](amazon_interactive_video_service/errors/disconnect_user_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisconnectUserErrorBody](amazon_interactive_video_service/errors/disconnect_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| 429 | <code>[IvschatThrottlingException](amazon_interactive_video_service/models/ivschat_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ad_configuration(*, body: GetAdConfigurationRequest | GetAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAdConfigurationResponse, GetAdConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the ad configuration represented by the specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAdConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAdConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetAdConfigurationRequest](amazon_interactive_video_service/models/get_ad_configuration_request.py) \| [GetAdConfigurationRequestDict](amazon_interactive_video_service/models/get_ad_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetAdConfigurationResponse](amazon_interactive_video_service/models/get_ad_configuration_response.py), [GetAdConfigurationErrorBody](amazon_interactive_video_service/errors/get_ad_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAdConfigurationResponse](amazon_interactive_video_service/models/get_ad_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAdConfigurationErrorBody](amazon_interactive_video_service/errors/get_ad_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_composition(*, body: GetCompositionRequest | GetCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCompositionResponse, GetCompositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get information about the specified Composition resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_composition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCompositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompositionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_composition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCompositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCompositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetCompositionRequest](amazon_interactive_video_service/models/get_composition_request.py) \| [GetCompositionRequestDict](amazon_interactive_video_service/models/get_composition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetCompositionResponse](amazon_interactive_video_service/models/get_composition_response.py), [GetCompositionErrorBody](amazon_interactive_video_service/errors/get_composition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCompositionResponse](amazon_interactive_video_service/models/get_composition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCompositionErrorBody](amazon_interactive_video_service/errors/get_composition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_encoder_configuration(*, body: GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEncoderConfigurationResponse, GetEncoderConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified EncoderConfiguration resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_encoder_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEncoderConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEncoderConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_encoder_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEncoderConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEncoderConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetEncoderConfigurationRequest](amazon_interactive_video_service/models/get_encoder_configuration_request.py) \| [GetEncoderConfigurationRequestDict](amazon_interactive_video_service/models/get_encoder_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetEncoderConfigurationResponse](amazon_interactive_video_service/models/get_encoder_configuration_response.py), [GetEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/get_encoder_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEncoderConfigurationResponse](amazon_interactive_video_service/models/get_encoder_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/get_encoder_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_failover_slate_configuration(*, body: GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFailoverSlateConfigurationResponse, GetFailoverSlateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the failover slate configuration for the specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFailoverSlateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFailoverSlateConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFailoverSlateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFailoverSlateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetFailoverSlateConfigurationRequest](amazon_interactive_video_service/models/get_failover_slate_configuration_request.py) \| [GetFailoverSlateConfigurationRequestDict](amazon_interactive_video_service/models/get_failover_slate_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/get_failover_slate_configuration_response.py), [GetFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/get_failover_slate_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/get_failover_slate_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/get_failover_slate_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ingest_configuration(*, body: GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIngestConfigurationResponse, GetIngestConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified IngestConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIngestConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIngestConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIngestConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIngestConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetIngestConfigurationRequest](amazon_interactive_video_service/models/get_ingest_configuration_request.py) \| [GetIngestConfigurationRequestDict](amazon_interactive_video_service/models/get_ingest_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetIngestConfigurationResponse](amazon_interactive_video_service/models/get_ingest_configuration_response.py), [GetIngestConfigurationErrorBody](amazon_interactive_video_service/errors/get_ingest_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIngestConfigurationResponse](amazon_interactive_video_service/models/get_ingest_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIngestConfigurationErrorBody](amazon_interactive_video_service/errors/get_ingest_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_logging_configuration(*, body: GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLoggingConfigurationResponse, GetLoggingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the specified logging configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggingConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetLoggingConfigurationRequest](amazon_interactive_video_service/models/get_logging_configuration_request.py) \| [GetLoggingConfigurationRequestDict](amazon_interactive_video_service/models/get_logging_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetLoggingConfigurationResponse](amazon_interactive_video_service/models/get_logging_configuration_response.py), [GetLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/get_logging_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLoggingConfigurationResponse](amazon_interactive_video_service/models/get_logging_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/get_logging_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_participant(*, body: GetParticipantRequest | GetParticipantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetParticipantResponse, GetParticipantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the specified participant token.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_participant()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetParticipantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetParticipantErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_participant()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetParticipantResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetParticipantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetParticipantRequest](amazon_interactive_video_service/models/get_participant_request.py) \| [GetParticipantRequestDict](amazon_interactive_video_service/models/get_participant_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetParticipantResponse](amazon_interactive_video_service/models/get_participant_response.py), [GetParticipantErrorBody](amazon_interactive_video_service/errors/get_participant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetParticipantResponse](amazon_interactive_video_service/models/get_participant_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetParticipantErrorBody](amazon_interactive_video_service/errors/get_participant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_playback_restriction_policy(*, body: GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPlaybackRestrictionPolicyResponse, GetPlaybackRestrictionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the specified playback restriction policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPlaybackRestrictionPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaybackRestrictionPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPlaybackRestrictionPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlaybackRestrictionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetPlaybackRestrictionPolicyRequest](amazon_interactive_video_service/models/get_playback_restriction_policy_request.py) \| [GetPlaybackRestrictionPolicyRequestDict](amazon_interactive_video_service/models/get_playback_restriction_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetPlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/get_playback_restriction_policy_response.py), [GetPlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/get_playback_restriction_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/get_playback_restriction_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/get_playback_restriction_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_public_key(*, body: GetPublicKeyRequest | GetPublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPublicKeyResponse, GetPublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information for the specified public key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_public_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPublicKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPublicKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_public_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPublicKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetPublicKeyRequest](amazon_interactive_video_service/models/get_public_key_request.py) \| [GetPublicKeyRequestDict](amazon_interactive_video_service/models/get_public_key_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetPublicKeyResponse](amazon_interactive_video_service/models/get_public_key_response.py), [GetPublicKeyErrorBody](amazon_interactive_video_service/errors/get_public_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPublicKeyResponse](amazon_interactive_video_service/models/get_public_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPublicKeyErrorBody](amazon_interactive_video_service/errors/get_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_room(*, body: GetRoomRequest | GetRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRoomResponse, GetRoomErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the specified room.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRoomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoomErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRoomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRoomErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetRoomRequest](amazon_interactive_video_service/models/get_room_request.py) \| [GetRoomRequestDict](amazon_interactive_video_service/models/get_room_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetRoomResponse](amazon_interactive_video_service/models/get_room_response.py), [GetRoomErrorBody](amazon_interactive_video_service/errors/get_room_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRoomResponse](amazon_interactive_video_service/models/get_room_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRoomErrorBody](amazon_interactive_video_service/errors/get_room_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stage(*, body: GetStageRequest | GetStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStageResponse, GetStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information for the specified stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetStageRequest](amazon_interactive_video_service/models/get_stage_request.py) \| [GetStageRequestDict](amazon_interactive_video_service/models/get_stage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetStageResponse](amazon_interactive_video_service/models/get_stage_response.py), [GetStageErrorBody](amazon_interactive_video_service/errors/get_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStageResponse](amazon_interactive_video_service/models/get_stage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStageErrorBody](amazon_interactive_video_service/errors/get_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stage_session(*, body: GetStageSessionRequest | GetStageSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStageSessionResponse, GetStageSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information for the specified stage session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_stage_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStageSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageSessionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_stage_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStageSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStageSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetStageSessionRequest](amazon_interactive_video_service/models/get_stage_session_request.py) \| [GetStageSessionRequestDict](amazon_interactive_video_service/models/get_stage_session_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetStageSessionResponse](amazon_interactive_video_service/models/get_stage_session_response.py), [GetStageSessionErrorBody](amazon_interactive_video_service/errors/get_stage_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStageSessionResponse](amazon_interactive_video_service/models/get_stage_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStageSessionErrorBody](amazon_interactive_video_service/errors/get_stage_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_storage_configuration(*, body: GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStorageConfigurationResponse, GetStorageConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the storage configuration for the specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStorageConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStorageConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_storage_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStorageConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStorageConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetStorageConfigurationRequest](amazon_interactive_video_service/models/get_storage_configuration_request.py) \| [GetStorageConfigurationRequestDict](amazon_interactive_video_service/models/get_storage_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[GetStorageConfigurationResponse](amazon_interactive_video_service/models/get_storage_configuration_response.py), [GetStorageConfigurationErrorBody](amazon_interactive_video_service/errors/get_storage_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStorageConfigurationResponse](amazon_interactive_video_service/models/get_storage_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStorageConfigurationErrorBody](amazon_interactive_video_service/errors/get_storage_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_public_key(*, body: ImportPublicKeyRequest | ImportPublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ImportPublicKeyResponse, ImportPublicKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Import a public key to be used for signing stage participant tokens.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.import_public_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportPublicKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportPublicKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.import_public_key()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ImportPublicKeyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportPublicKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ImportPublicKeyRequest](amazon_interactive_video_service/models/import_public_key_request.py) \| [ImportPublicKeyRequestDict](amazon_interactive_video_service/models/import_public_key_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ImportPublicKeyResponse](amazon_interactive_video_service/models/import_public_key_response.py), [ImportPublicKeyErrorBody](amazon_interactive_video_service/errors/import_public_key_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ImportPublicKeyResponse](amazon_interactive_video_service/models/import_public_key_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ImportPublicKeyErrorBody](amazon_interactive_video_service/errors/import_public_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def insert_ad_break(*, body: InsertAdBreakRequest | InsertAdBreakRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InsertAdBreakResponse, InsertAdBreakErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inserts an ad marker in the playlist for the specified channel and duration using the ad configuration associated with the channel. Note: AWS Elemental MediaTailor (EMT), the service that handles ad requests, provides CloudWatch metrics to help you monitor the success or failure of each InsertAdBreak operation. See Monitoring AWS Elemental MediaTailor with Amazon CloudWatch metrics in the AWS Elemental MediaTailor User Guide for details on available metrics.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.insert_ad_break()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsertAdBreakResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InsertAdBreakErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.insert_ad_break()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InsertAdBreakResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InsertAdBreakErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InsertAdBreakRequest](amazon_interactive_video_service/models/insert_ad_break_request.py) \| [InsertAdBreakRequestDict](amazon_interactive_video_service/models/insert_ad_break_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[InsertAdBreakResponse](amazon_interactive_video_service/models/insert_ad_break_response.py), [InsertAdBreakErrorBody](amazon_interactive_video_service/errors/insert_ad_break_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InsertAdBreakResponse](amazon_interactive_video_service/models/insert_ad_break_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[InsertAdBreakErrorBody](amazon_interactive_video_service/errors/insert_ad_break_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ChannelNotBroadcasting](amazon_interactive_video_service/models/channel_not_broadcasting.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ad_configurations(*, body: ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAdConfigurationsResponse, ListAdConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all ad configurations in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_ad_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAdConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_ad_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAdConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAdConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListAdConfigurationsRequest](amazon_interactive_video_service/models/list_ad_configurations_request.py) \| [ListAdConfigurationsRequestDict](amazon_interactive_video_service/models/list_ad_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListAdConfigurationsResponse](amazon_interactive_video_service/models/list_ad_configurations_response.py), [ListAdConfigurationsErrorBody](amazon_interactive_video_service/errors/list_ad_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAdConfigurationsResponse](amazon_interactive_video_service/models/list_ad_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAdConfigurationsErrorBody](amazon_interactive_video_service/errors/list_ad_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_compositions(*, body: ListCompositionsRequest | ListCompositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCompositionsResponse, ListCompositionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all Compositions in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_compositions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCompositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCompositionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_compositions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCompositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCompositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListCompositionsRequest](amazon_interactive_video_service/models/list_compositions_request.py) \| [ListCompositionsRequestDict](amazon_interactive_video_service/models/list_compositions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListCompositionsResponse](amazon_interactive_video_service/models/list_compositions_response.py), [ListCompositionsErrorBody](amazon_interactive_video_service/errors/list_compositions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCompositionsResponse](amazon_interactive_video_service/models/list_compositions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCompositionsErrorBody](amazon_interactive_video_service/errors/list_compositions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_encoder_configurations(*, body: ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEncoderConfigurationsResponse, ListEncoderConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all EncoderConfigurations in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_encoder_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEncoderConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEncoderConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_encoder_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEncoderConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEncoderConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListEncoderConfigurationsRequest](amazon_interactive_video_service/models/list_encoder_configurations_request.py) \| [ListEncoderConfigurationsRequestDict](amazon_interactive_video_service/models/list_encoder_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListEncoderConfigurationsResponse](amazon_interactive_video_service/models/list_encoder_configurations_response.py), [ListEncoderConfigurationsErrorBody](amazon_interactive_video_service/errors/list_encoder_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEncoderConfigurationsResponse](amazon_interactive_video_service/models/list_encoder_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEncoderConfigurationsErrorBody](amazon_interactive_video_service/errors/list_encoder_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_failover_slate_configurations(*, body: ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFailoverSlateConfigurationsResponse, ListFailoverSlateConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all failover slate configurations in your account, in the Amazon Web Services region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_failover_slate_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFailoverSlateConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFailoverSlateConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_failover_slate_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFailoverSlateConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFailoverSlateConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListFailoverSlateConfigurationsRequest](amazon_interactive_video_service/models/list_failover_slate_configurations_request.py) \| [ListFailoverSlateConfigurationsRequestDict](amazon_interactive_video_service/models/list_failover_slate_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListFailoverSlateConfigurationsResponse](amazon_interactive_video_service/models/list_failover_slate_configurations_response.py), [ListFailoverSlateConfigurationsErrorBody](amazon_interactive_video_service/errors/list_failover_slate_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFailoverSlateConfigurationsResponse](amazon_interactive_video_service/models/list_failover_slate_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFailoverSlateConfigurationsErrorBody](amazon_interactive_video_service/errors/list_failover_slate_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_ingest_configurations(*, body: ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIngestConfigurationsResponse, ListIngestConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all IngestConfigurations in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_ingest_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIngestConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIngestConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_ingest_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIngestConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIngestConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListIngestConfigurationsRequest](amazon_interactive_video_service/models/list_ingest_configurations_request.py) \| [ListIngestConfigurationsRequestDict](amazon_interactive_video_service/models/list_ingest_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListIngestConfigurationsResponse](amazon_interactive_video_service/models/list_ingest_configurations_response.py), [ListIngestConfigurationsErrorBody](amazon_interactive_video_service/errors/list_ingest_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIngestConfigurationsResponse](amazon_interactive_video_service/models/list_ingest_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIngestConfigurationsErrorBody](amazon_interactive_video_service/errors/list_ingest_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_logging_configurations(*, body: ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLoggingConfigurationsResponse, ListLoggingConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all your logging configurations in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_logging_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLoggingConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLoggingConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_logging_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLoggingConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLoggingConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListLoggingConfigurationsRequest](amazon_interactive_video_service/models/list_logging_configurations_request.py) \| [ListLoggingConfigurationsRequestDict](amazon_interactive_video_service/models/list_logging_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListLoggingConfigurationsResponse](amazon_interactive_video_service/models/list_logging_configurations_response.py), [ListLoggingConfigurationsErrorBody](amazon_interactive_video_service/errors/list_logging_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLoggingConfigurationsResponse](amazon_interactive_video_service/models/list_logging_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLoggingConfigurationsErrorBody](amazon_interactive_video_service/errors/list_logging_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_participant_events(*, body: ListParticipantEventsRequest | ListParticipantEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListParticipantEventsResponse, ListParticipantEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists events for a specified participant that occurred during a specified stage session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_participant_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListParticipantEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListParticipantEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_participant_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListParticipantEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListParticipantEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListParticipantEventsRequest](amazon_interactive_video_service/models/list_participant_events_request.py) \| [ListParticipantEventsRequestDict](amazon_interactive_video_service/models/list_participant_events_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListParticipantEventsResponse](amazon_interactive_video_service/models/list_participant_events_response.py), [ListParticipantEventsErrorBody](amazon_interactive_video_service/errors/list_participant_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListParticipantEventsResponse](amazon_interactive_video_service/models/list_participant_events_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListParticipantEventsErrorBody](amazon_interactive_video_service/errors/list_participant_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_participant_replicas(*, body: ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListParticipantReplicasResponse, ListParticipantReplicasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the replicas for a participant from a source stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_participant_replicas()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListParticipantReplicasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListParticipantReplicasErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_participant_replicas()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListParticipantReplicasResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListParticipantReplicasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListParticipantReplicasRequest](amazon_interactive_video_service/models/list_participant_replicas_request.py) \| [ListParticipantReplicasRequestDict](amazon_interactive_video_service/models/list_participant_replicas_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListParticipantReplicasResponse](amazon_interactive_video_service/models/list_participant_replicas_response.py), [ListParticipantReplicasErrorBody](amazon_interactive_video_service/errors/list_participant_replicas_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListParticipantReplicasResponse](amazon_interactive_video_service/models/list_participant_replicas_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListParticipantReplicasErrorBody](amazon_interactive_video_service/errors/list_participant_replicas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_participants(*, body: ListParticipantsRequest | ListParticipantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListParticipantsResponse, ListParticipantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all participants in a specified stage session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_participants()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListParticipantsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListParticipantsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_participants()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListParticipantsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListParticipantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListParticipantsRequest](amazon_interactive_video_service/models/list_participants_request.py) \| [ListParticipantsRequestDict](amazon_interactive_video_service/models/list_participants_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListParticipantsResponse](amazon_interactive_video_service/models/list_participants_response.py), [ListParticipantsErrorBody](amazon_interactive_video_service/errors/list_participants_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListParticipantsResponse](amazon_interactive_video_service/models/list_participants_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListParticipantsErrorBody](amazon_interactive_video_service/errors/list_participants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_playback_restriction_policies(*, body: ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPlaybackRestrictionPoliciesResponse, ListPlaybackRestrictionPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about playback restriction policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_playback_restriction_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPlaybackRestrictionPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlaybackRestrictionPoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_playback_restriction_policies()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPlaybackRestrictionPoliciesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlaybackRestrictionPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListPlaybackRestrictionPoliciesRequest](amazon_interactive_video_service/models/list_playback_restriction_policies_request.py) \| [ListPlaybackRestrictionPoliciesRequestDict](amazon_interactive_video_service/models/list_playback_restriction_policies_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListPlaybackRestrictionPoliciesResponse](amazon_interactive_video_service/models/list_playback_restriction_policies_response.py), [ListPlaybackRestrictionPoliciesErrorBody](amazon_interactive_video_service/errors/list_playback_restriction_policies_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPlaybackRestrictionPoliciesResponse](amazon_interactive_video_service/models/list_playback_restriction_policies_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPlaybackRestrictionPoliciesErrorBody](amazon_interactive_video_service/errors/list_playback_restriction_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_public_keys(*, body: ListPublicKeysRequest | ListPublicKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPublicKeysResponse, ListPublicKeysErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all public keys in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_public_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPublicKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublicKeysErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_public_keys()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPublicKeysResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPublicKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListPublicKeysRequest](amazon_interactive_video_service/models/list_public_keys_request.py) \| [ListPublicKeysRequestDict](amazon_interactive_video_service/models/list_public_keys_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListPublicKeysResponse](amazon_interactive_video_service/models/list_public_keys_response.py), [ListPublicKeysErrorBody](amazon_interactive_video_service/errors/list_public_keys_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPublicKeysResponse](amazon_interactive_video_service/models/list_public_keys_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPublicKeysErrorBody](amazon_interactive_video_service/errors/list_public_keys_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rooms(*, body: ListRoomsRequest | ListRoomsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRoomsResponse, ListRoomsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all your rooms in the AWS region where the API request is processed. Results are sorted in descending order of updateTime.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_rooms()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRoomsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoomsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_rooms()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRoomsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRoomsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListRoomsRequest](amazon_interactive_video_service/models/list_rooms_request.py) \| [ListRoomsRequestDict](amazon_interactive_video_service/models/list_rooms_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListRoomsResponse](amazon_interactive_video_service/models/list_rooms_response.py), [ListRoomsErrorBody](amazon_interactive_video_service/errors/list_rooms_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRoomsResponse](amazon_interactive_video_service/models/list_rooms_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRoomsErrorBody](amazon_interactive_video_service/errors/list_rooms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stage_sessions(*, body: ListStageSessionsRequest | ListStageSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStageSessionsResponse, ListStageSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all sessions for a specified stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_stage_sessions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStageSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStageSessionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_stage_sessions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStageSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStageSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListStageSessionsRequest](amazon_interactive_video_service/models/list_stage_sessions_request.py) \| [ListStageSessionsRequestDict](amazon_interactive_video_service/models/list_stage_sessions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListStageSessionsResponse](amazon_interactive_video_service/models/list_stage_sessions_response.py), [ListStageSessionsErrorBody](amazon_interactive_video_service/errors/list_stage_sessions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStageSessionsResponse](amazon_interactive_video_service/models/list_stage_sessions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStageSessionsErrorBody](amazon_interactive_video_service/errors/list_stage_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stages(*, body: ListStagesRequest | ListStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStagesResponse, ListStagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all stages in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_stages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStagesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_stages()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStagesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListStagesRequest](amazon_interactive_video_service/models/list_stages_request.py) \| [ListStagesRequestDict](amazon_interactive_video_service/models/list_stages_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListStagesResponse](amazon_interactive_video_service/models/list_stages_response.py), [ListStagesErrorBody](amazon_interactive_video_service/errors/list_stages_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStagesResponse](amazon_interactive_video_service/models/list_stages_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStagesErrorBody](amazon_interactive_video_service/errors/list_stages_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_storage_configurations(*, body: ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListStorageConfigurationsResponse, ListStorageConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets summary information about all storage configurations in your account, in the AWS region where the API request is processed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_storage_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStorageConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStorageConfigurationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_storage_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListStorageConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStorageConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListStorageConfigurationsRequest](amazon_interactive_video_service/models/list_storage_configurations_request.py) \| [ListStorageConfigurationsRequestDict](amazon_interactive_video_service/models/list_storage_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListStorageConfigurationsResponse](amazon_interactive_video_service/models/list_storage_configurations_response.py), [ListStorageConfigurationsErrorBody](amazon_interactive_video_service/errors/list_storage_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListStorageConfigurationsResponse](amazon_interactive_video_service/models/list_storage_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListStorageConfigurationsErrorBody](amazon_interactive_video_service/errors/list_storage_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_connection_token(*, body: RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RevokeConnectionTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes the specified connection token so that it can no longer connect to a stage. This operation disconnects any participant currently connected with the revoked token.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.revoke_connection_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeConnectionTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.revoke_connection_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeConnectionTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RevokeConnectionTokenRequest](amazon_interactive_video_service/models/revoke_connection_token_request.py) \| [RevokeConnectionTokenRequestDict](amazon_interactive_video_service/models/revoke_connection_token_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [RevokeConnectionTokenErrorBody](amazon_interactive_video_service/errors/revoke_connection_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RevokeConnectionTokenErrorBody](amazon_interactive_video_service/errors/revoke_connection_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_event(*, body: SendEventRequest | SendEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SendEventResponse, SendEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends an event to a room. Use this within your application’s business logic to send events to clients of a room; e.g., to notify clients to change the way the chat UI is rendered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.send_event()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendEventResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendEventErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_event()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SendEventResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SendEventRequest](amazon_interactive_video_service/models/send_event_request.py) \| [SendEventRequestDict](amazon_interactive_video_service/models/send_event_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[SendEventResponse](amazon_interactive_video_service/models/send_event_response.py), [SendEventErrorBody](amazon_interactive_video_service/errors/send_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SendEventResponse](amazon_interactive_video_service/models/send_event_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SendEventErrorBody](amazon_interactive_video_service/errors/send_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| 429 | <code>[IvschatThrottlingException](amazon_interactive_video_service/models/ivschat_throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_composition(*, body: StartCompositionRequest | StartCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartCompositionResponse, StartCompositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a Composition from a stage based on the configuration provided in the request. A Composition is an ephemeral resource that exists after this operation returns successfully. Composition stops and the resource is deleted: When StopComposition is called. After a 1-minute timeout, when all participants are disconnected from the stage. After a 1-minute timeout, if there are no participants in the stage when StartComposition is called. When broadcasting to the IVS channel fails and all retries are exhausted. When broadcasting is disconnected and all attempts to reconnect are exhausted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_composition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartCompositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCompositionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_composition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartCompositionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCompositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartCompositionRequest](amazon_interactive_video_service/models/start_composition_request.py) \| [StartCompositionRequestDict](amazon_interactive_video_service/models/start_composition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[StartCompositionResponse](amazon_interactive_video_service/models/start_composition_response.py), [StartCompositionErrorBody](amazon_interactive_video_service/errors/start_composition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartCompositionResponse](amazon_interactive_video_service/models/start_composition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartCompositionErrorBody](amazon_interactive_video_service/errors/start_composition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_participant_replication(*, body: StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartParticipantReplicationResponse, StartParticipantReplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts replicating a publishing participant from a source stage to a destination stage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_participant_replication()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartParticipantReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartParticipantReplicationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_participant_replication()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartParticipantReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartParticipantReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartParticipantReplicationRequest](amazon_interactive_video_service/models/start_participant_replication_request.py) \| [StartParticipantReplicationRequestDict](amazon_interactive_video_service/models/start_participant_replication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[StartParticipantReplicationResponse](amazon_interactive_video_service/models/start_participant_replication_response.py), [StartParticipantReplicationErrorBody](amazon_interactive_video_service/errors/start_participant_replication_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartParticipantReplicationResponse](amazon_interactive_video_service/models/start_participant_replication_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartParticipantReplicationErrorBody](amazon_interactive_video_service/errors/start_participant_replication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_composition(*, body: StopCompositionRequest | StopCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopCompositionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops and deletes a Composition resource. Any broadcast from the Composition resource is stopped.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_composition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCompositionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_composition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopCompositionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StopCompositionRequest](amazon_interactive_video_service/models/stop_composition_request.py) \| [StopCompositionRequestDict](amazon_interactive_video_service/models/stop_composition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [StopCompositionErrorBody](amazon_interactive_video_service/errors/stop_composition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopCompositionErrorBody](amazon_interactive_video_service/errors/stop_composition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_participant_replication(*, body: StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopParticipantReplicationResponse, StopParticipantReplicationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a replicated participant session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_participant_replication()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopParticipantReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopParticipantReplicationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_participant_replication()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopParticipantReplicationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopParticipantReplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StopParticipantReplicationRequest](amazon_interactive_video_service/models/stop_participant_replication_request.py) \| [StopParticipantReplicationRequestDict](amazon_interactive_video_service/models/stop_participant_replication_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[StopParticipantReplicationResponse](amazon_interactive_video_service/models/stop_participant_replication_response.py), [StopParticipantReplicationErrorBody](amazon_interactive_video_service/errors/stop_participant_replication_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopParticipantReplicationResponse](amazon_interactive_video_service/models/stop_participant_replication_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopParticipantReplicationErrorBody](amazon_interactive_video_service/errors/stop_participant_replication_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ad_configuration(*, body: UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAdConfigurationResponse, UpdateAdConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified ad configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAdConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAdConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_ad_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAdConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAdConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateAdConfigurationRequest](amazon_interactive_video_service/models/update_ad_configuration_request.py) \| [UpdateAdConfigurationRequestDict](amazon_interactive_video_service/models/update_ad_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdateAdConfigurationResponse](amazon_interactive_video_service/models/update_ad_configuration_response.py), [UpdateAdConfigurationErrorBody](amazon_interactive_video_service/errors/update_ad_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAdConfigurationResponse](amazon_interactive_video_service/models/update_ad_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAdConfigurationErrorBody](amazon_interactive_video_service/errors/update_ad_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_failover_slate_configuration(*, body: UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateFailoverSlateConfigurationResponse, UpdateFailoverSlateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified failover slate configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFailoverSlateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFailoverSlateConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_failover_slate_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateFailoverSlateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFailoverSlateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateFailoverSlateConfigurationRequest](amazon_interactive_video_service/models/update_failover_slate_configuration_request.py) \| [UpdateFailoverSlateConfigurationRequestDict](amazon_interactive_video_service/models/update_failover_slate_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdateFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/update_failover_slate_configuration_response.py), [UpdateFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/update_failover_slate_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/update_failover_slate_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/update_failover_slate_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_ingest_configuration(*, body: UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateIngestConfigurationResponse, UpdateIngestConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified IngestConfiguration. Only the stage ARN attached to the IngestConfiguration can be updated. An IngestConfiguration that is active cannot be updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIngestConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIngestConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_ingest_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateIngestConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIngestConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateIngestConfigurationRequest](amazon_interactive_video_service/models/update_ingest_configuration_request.py) \| [UpdateIngestConfigurationRequestDict](amazon_interactive_video_service/models/update_ingest_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdateIngestConfigurationResponse](amazon_interactive_video_service/models/update_ingest_configuration_response.py), [UpdateIngestConfigurationErrorBody](amazon_interactive_video_service/errors/update_ingest_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateIngestConfigurationResponse](amazon_interactive_video_service/models/update_ingest_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateIngestConfigurationErrorBody](amazon_interactive_video_service/errors/update_ingest_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_logging_configuration(*, body: UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateLoggingConfigurationResponse, UpdateLoggingConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified logging configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLoggingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoggingConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_logging_configuration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateLoggingConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoggingConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateLoggingConfigurationRequest](amazon_interactive_video_service/models/update_logging_configuration_request.py) \| [UpdateLoggingConfigurationRequestDict](amazon_interactive_video_service/models/update_logging_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdateLoggingConfigurationResponse](amazon_interactive_video_service/models/update_logging_configuration_response.py), [UpdateLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/update_logging_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateLoggingConfigurationResponse](amazon_interactive_video_service/models/update_logging_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/update_logging_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| 409 | <code>[IvschatConflictException](amazon_interactive_video_service/models/ivschat_conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_playback_restriction_policy(*, body: UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePlaybackRestrictionPolicyResponse, UpdatePlaybackRestrictionPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified playback restriction policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePlaybackRestrictionPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePlaybackRestrictionPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_playback_restriction_policy()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePlaybackRestrictionPolicyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePlaybackRestrictionPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdatePlaybackRestrictionPolicyRequest](amazon_interactive_video_service/models/update_playback_restriction_policy_request.py) \| [UpdatePlaybackRestrictionPolicyRequestDict](amazon_interactive_video_service/models/update_playback_restriction_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdatePlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/update_playback_restriction_policy_response.py), [UpdatePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/update_playback_restriction_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/update_playback_restriction_policy_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/update_playback_restriction_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_room(*, body: UpdateRoomRequest | UpdateRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRoomResponse, UpdateRoomErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a room’s configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRoomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoomErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_room()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRoomResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRoomErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateRoomRequest](amazon_interactive_video_service/models/update_room_request.py) \| [UpdateRoomRequestDict](amazon_interactive_video_service/models/update_room_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdateRoomResponse](amazon_interactive_video_service/models/update_room_response.py), [UpdateRoomErrorBody](amazon_interactive_video_service/errors/update_room_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRoomResponse](amazon_interactive_video_service/models/update_room_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRoomErrorBody](amazon_interactive_video_service/errors/update_room_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[IvschatValidationException](amazon_interactive_video_service/models/ivschat_validation_exception.py)</code> |
| 403 | <code>[IvschatAccessDeniedException](amazon_interactive_video_service/models/ivschat_access_denied_exception.py)</code> |
| 404 | <code>[IvschatResourceNotFoundException](amazon_interactive_video_service/models/ivschat_resource_not_found_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_stage(*, body: UpdateStageRequest | UpdateStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateStageResponse, UpdateStageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a stage’s configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_stage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateStageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateStageRequest](amazon_interactive_video_service/models/update_stage_request.py) \| [UpdateStageRequestDict](amazon_interactive_video_service/models/update_stage_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdateStageResponse](amazon_interactive_video_service/models/update_stage_response.py), [UpdateStageErrorBody](amazon_interactive_video_service/errors/update_stage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateStageResponse](amazon_interactive_video_service/models/update_stage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateStageErrorBody](amazon_interactive_video_service/errors/update_stage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_interactive_video_service/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Putmetadata

> Source: [Putmetadata](amazon_interactive_video_service/apis/putmetadata.py)

<details>
<summary><code>def put_metadata(*, body: PutMetadataRequest | PutMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, PutMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Inserts metadata into the active stream of the specified channel. At most 5 requests per second per channel are allowed, each with a maximum 1 KB payload. (If 5 TPS is not sufficient for your needs, we recommend batching your data into a single PutMetadata call.) At most 155 requests per second per account are allowed. Also see Embedding Metadata within a Video Stream in the Amazon IVS User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.putmetadata.with_raw_response.put_metadata()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetadataErrorBody
```

**Async**

```python
result = await async_client.putmetadata.with_raw_response.put_metadata()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutMetadataRequest](amazon_interactive_video_service/models/put_metadata_request.py) \| [PutMetadataRequestDict](amazon_interactive_video_service/models/put_metadata_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;str, [PutMetadataErrorBody](amazon_interactive_video_service/errors/put_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[PutMetadataErrorBody](amazon_interactive_video_service/errors/put_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ChannelNotBroadcasting](amazon_interactive_video_service/models/channel_not_broadcasting.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Startviewersessionrevocation

> Source: [Startviewersessionrevocation](amazon_interactive_video_service/apis/startviewersessionrevocation.py)

<details>
<summary><code>def start_viewer_session_revocation(*, body: StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StartViewerSessionRevocationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the process of revoking the viewer session associated with a specified channel ARN and viewer ID. Optionally, you can provide a version to revoke viewer sessions less than and including that version. For instructions on associating a viewer ID with a viewer session, see Setting Up Private Channels.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.startviewersessionrevocation.with_raw_response.start_viewer_session_revocation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartViewerSessionRevocationErrorBody
```

**Async**

```python
result = await async_client.startviewersessionrevocation.with_raw_response.start_viewer_session_revocation()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartViewerSessionRevocationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartViewerSessionRevocationRequest](amazon_interactive_video_service/models/start_viewer_session_revocation_request.py) \| [StartViewerSessionRevocationRequestDict](amazon_interactive_video_service/models/start_viewer_session_revocation_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [StartViewerSessionRevocationErrorBody](amazon_interactive_video_service/errors/start_viewer_session_revocation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StartViewerSessionRevocationErrorBody](amazon_interactive_video_service/errors/start_viewer_session_revocation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Stopstream

> Source: [Stopstream](amazon_interactive_video_service/apis/stopstream.py)

<details>
<summary><code>def stop_stream(*, body: StopStreamRequest | StopStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disconnects the incoming RTMPS stream for the specified channel. Can be used in conjunction with DeleteStreamKey to prevent further streaming to a channel. Many streaming client-software libraries automatically reconnect a dropped RTMPS session, so to stop the stream permanently, you may want to first revoke the streamKey attached to the channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.stopstream.with_raw_response.stop_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopStreamErrorBody
```

**Async**

```python
result = await async_client.stopstream.with_raw_response.stop_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StopStreamRequest](amazon_interactive_video_service/models/stop_stream_request.py) \| [StopStreamRequestDict](amazon_interactive_video_service/models/stop_stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [StopStreamErrorBody](amazon_interactive_video_service/errors/stop_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopStreamErrorBody](amazon_interactive_video_service/errors/stop_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ChannelNotBroadcasting](amazon_interactive_video_service/models/channel_not_broadcasting.py)</code> |
| 503 | <code>[StreamUnavailable](amazon_interactive_video_service/models/stream_unavailable.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_interactive_video_service/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about Amazon Web Services tags for the specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to be retrieved. The ARN must be URL-encoded. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[ListTagsForResourceResponse](amazon_interactive_video_service/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_interactive_video_service/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_interactive_video_service/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_interactive_video_service/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates tags for the Amazon Web Services resource with the specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | ARN of the resource for which tags are to be added or updated. The ARN must be URL-encoded. |
| <code>body</code> | <code>[TagsRequest](amazon_interactive_video_service/models/tags_request.py) \| [TagsRequestDict](amazon_interactive_video_service/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_interactive_video_service/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_interactive_video_service/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from the resource with the specified ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | ARN of the resource for which tags are to be removed. The ARN must be URL-encoded. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | Array of tag keys (strings) for the tags to be removed. See Best practices and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what is documented there. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_interactive_video_service/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_interactive_video_service/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_interactive_video_service/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Updatechannel

> Source: [Updatechannel](amazon_interactive_video_service/apis/updatechannel.py)

<details>
<summary><code>def update_channel(*, body: UpdateChannelRequest | UpdateChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateChannelResponse, UpdateChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a channel's configuration. Live channels cannot be updated. You must stop the ongoing stream, update the channel, and restart the stream for the changes to take effect.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.updatechannel.with_raw_response.update_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateChannelErrorBody
```

**Async**

```python
result = await async_client.updatechannel.with_raw_response.update_channel()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateChannelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateChannelRequest](amazon_interactive_video_service/models/update_channel_request.py) \| [UpdateChannelRequestDict](amazon_interactive_video_service/models/update_channel_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_interactive_video_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_interactive_video_service/core/results.py)&#91;[UpdateChannelResponse](amazon_interactive_video_service/models/update_channel_response.py), [UpdateChannelErrorBody](amazon_interactive_video_service/errors/update_channel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateChannelResponse](amazon_interactive_video_service/models/update_channel_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateChannelErrorBody](amazon_interactive_video_service/errors/update_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_interactive_video_service/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_interactive_video_service/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_interactive_video_service/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_interactive_video_service/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_interactive_video_service/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_interactive_video_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

