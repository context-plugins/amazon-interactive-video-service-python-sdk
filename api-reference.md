# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonInteractiveVideoServiceClient](amazon_interactive_video_service/client.py)

## Batchgetchannel

> Source: [Batchgetchannel](amazon_interactive_video_service/apis/batchgetchannel.py)

<details>
<summary><code>def batch_get_channel(*, body: BatchGetChannelRequest | BatchGetChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetChannelResponse</code></summary>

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
try:
    response = client.batchgetchannel.batch_get_channel()
    # TODO: Handle 'response' of type BatchGetChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetChannelErrorBody
```

**Async**

```python
try:
    response = await async_client.batchgetchannel.batch_get_channel()
    # TODO: Handle 'response' of type BatchGetChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetChannelErrorBody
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

**OnSuccess**: <code>[BatchGetChannelResponse](amazon_interactive_video_service/models/batch_get_channel_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[BatchGetChannelErrorBody](amazon_interactive_video_service/errors/batch_get_channel_error.py)&#93;</code>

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
<summary><code>def batch_get_stream_key(*, body: BatchGetStreamKeyRequest | BatchGetStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetStreamKeyResponse</code></summary>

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
try:
    response = client.batchgetstreamkey.batch_get_stream_key()
    # TODO: Handle 'response' of type BatchGetStreamKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetStreamKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.batchgetstreamkey.batch_get_stream_key()
    # TODO: Handle 'response' of type BatchGetStreamKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetStreamKeyErrorBody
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

**OnSuccess**: <code>[BatchGetStreamKeyResponse](amazon_interactive_video_service/models/batch_get_stream_key_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[BatchGetStreamKeyErrorBody](amazon_interactive_video_service/errors/batch_get_stream_key_error.py)&#93;</code>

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
<summary><code>def batch_start_viewer_session_revocation(*, body: BatchStartViewerSessionRevocationRequest | BatchStartViewerSessionRevocationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchStartViewerSessionRevocationResponse</code></summary>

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
try:
    response = client.batchstartviewersessionrevocation.batch_start_viewer_session_revocation()
    # TODO: Handle 'response' of type BatchStartViewerSessionRevocationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchStartViewerSessionRevocationErrorBody
```

**Async**

```python
try:
    response = await async_client.batchstartviewersessionrevocation.batch_start_viewer_session_revocation()
    # TODO: Handle 'response' of type BatchStartViewerSessionRevocationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchStartViewerSessionRevocationErrorBody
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

**OnSuccess**: <code>[BatchStartViewerSessionRevocationResponse](amazon_interactive_video_service/models/batch_start_viewer_session_revocation_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[BatchStartViewerSessionRevocationErrorBody](amazon_interactive_video_service/errors/batch_start_viewer_session_revocation_error.py)&#93;</code>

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
<summary><code>def create_channel(*, body: CreateChannelRequest | CreateChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateChannelResponse</code></summary>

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
try:
    response = client.createchannel.create_channel()
    # TODO: Handle 'response' of type CreateChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateChannelErrorBody
```

**Async**

```python
try:
    response = await async_client.createchannel.create_channel()
    # TODO: Handle 'response' of type CreateChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateChannelErrorBody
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

**OnSuccess**: <code>[CreateChannelResponse](amazon_interactive_video_service/models/create_channel_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateChannelErrorBody](amazon_interactive_video_service/errors/create_channel_error.py)&#93;</code>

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
<summary><code>def create_recording_configuration(*, body: CreateRecordingConfigurationRequest | CreateRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateRecordingConfigurationResponse</code></summary>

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
try:
    response = client.createrecordingconfiguration.create_recording_configuration()
    # TODO: Handle 'response' of type CreateRecordingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRecordingConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.createrecordingconfiguration.create_recording_configuration()
    # TODO: Handle 'response' of type CreateRecordingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRecordingConfigurationErrorBody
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

**OnSuccess**: <code>[CreateRecordingConfigurationResponse](amazon_interactive_video_service/models/create_recording_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/create_recording_configuration_error.py)&#93;</code>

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
<summary><code>def create_stream_key(*, body: CreateStreamKeyRequest | CreateStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateStreamKeyResponse</code></summary>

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
try:
    response = client.createstreamkey.create_stream_key()
    # TODO: Handle 'response' of type CreateStreamKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStreamKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.createstreamkey.create_stream_key()
    # TODO: Handle 'response' of type CreateStreamKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStreamKeyErrorBody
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

**OnSuccess**: <code>[CreateStreamKeyResponse](amazon_interactive_video_service/models/create_stream_key_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateStreamKeyErrorBody](amazon_interactive_video_service/errors/create_stream_key_error.py)&#93;</code>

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
<summary><code>def delete_channel(*, body: DeleteChannelRequest | DeleteChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.deletechannel.delete_channel()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteChannelErrorBody
```

**Async**

```python
try:
    response = await async_client.deletechannel.delete_channel()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteChannelErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteChannelErrorBody](amazon_interactive_video_service/errors/delete_channel_error.py)&#93;</code>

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
<summary><code>def delete_playback_key_pair(*, body: DeletePlaybackKeyPairRequest | DeletePlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.deleteplaybackkeypair.delete_playback_key_pair()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePlaybackKeyPairErrorBody
```

**Async**

```python
try:
    response = await async_client.deleteplaybackkeypair.delete_playback_key_pair()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePlaybackKeyPairErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeletePlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/delete_playback_key_pair_error.py)&#93;</code>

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
<summary><code>def delete_recording_configuration(*, body: DeleteRecordingConfigurationRequest | DeleteRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.deleterecordingconfiguration.delete_recording_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRecordingConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.deleterecordingconfiguration.delete_recording_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRecordingConfigurationErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/delete_recording_configuration_error.py)&#93;</code>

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
<summary><code>def delete_stream_key(*, body: DeleteStreamKeyRequest | DeleteStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.deletestreamkey.delete_stream_key()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStreamKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.deletestreamkey.delete_stream_key()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStreamKeyErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteStreamKeyErrorBody](amazon_interactive_video_service/errors/delete_stream_key_error.py)&#93;</code>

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
<summary><code>def get_channel(*, body: GetChannelRequest | GetChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetChannelResponse</code></summary>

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
try:
    response = client.getchannel.get_channel()
    # TODO: Handle 'response' of type GetChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChannelErrorBody
```

**Async**

```python
try:
    response = await async_client.getchannel.get_channel()
    # TODO: Handle 'response' of type GetChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetChannelErrorBody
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

**OnSuccess**: <code>[GetChannelResponse](amazon_interactive_video_service/models/get_channel_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetChannelErrorBody](amazon_interactive_video_service/errors/get_channel_error.py)&#93;</code>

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
<summary><code>def get_playback_key_pair(*, body: GetPlaybackKeyPairRequest | GetPlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPlaybackKeyPairResponse</code></summary>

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
try:
    response = client.getplaybackkeypair.get_playback_key_pair()
    # TODO: Handle 'response' of type GetPlaybackKeyPairResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPlaybackKeyPairErrorBody
```

**Async**

```python
try:
    response = await async_client.getplaybackkeypair.get_playback_key_pair()
    # TODO: Handle 'response' of type GetPlaybackKeyPairResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPlaybackKeyPairErrorBody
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

**OnSuccess**: <code>[GetPlaybackKeyPairResponse](amazon_interactive_video_service/models/get_playback_key_pair_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetPlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/get_playback_key_pair_error.py)&#93;</code>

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
<summary><code>def get_recording_configuration(*, body: GetRecordingConfigurationRequest | GetRecordingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetRecordingConfigurationResponse</code></summary>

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
try:
    response = client.getrecordingconfiguration.get_recording_configuration()
    # TODO: Handle 'response' of type GetRecordingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRecordingConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.getrecordingconfiguration.get_recording_configuration()
    # TODO: Handle 'response' of type GetRecordingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRecordingConfigurationErrorBody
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

**OnSuccess**: <code>[GetRecordingConfigurationResponse](amazon_interactive_video_service/models/get_recording_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetRecordingConfigurationErrorBody](amazon_interactive_video_service/errors/get_recording_configuration_error.py)&#93;</code>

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
<summary><code>def get_stream(*, body: GetStreamRequest | GetStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetStreamResponse</code></summary>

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
try:
    response = client.getstream.get_stream()
    # TODO: Handle 'response' of type GetStreamResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.getstream.get_stream()
    # TODO: Handle 'response' of type GetStreamResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamErrorBody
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

**OnSuccess**: <code>[GetStreamResponse](amazon_interactive_video_service/models/get_stream_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetStreamErrorBody](amazon_interactive_video_service/errors/get_stream_error.py)&#93;</code>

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
<summary><code>def get_stream_key(*, body: GetStreamKeyRequest | GetStreamKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetStreamKeyResponse</code></summary>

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
try:
    response = client.getstreamkey.get_stream_key()
    # TODO: Handle 'response' of type GetStreamKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.getstreamkey.get_stream_key()
    # TODO: Handle 'response' of type GetStreamKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamKeyErrorBody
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

**OnSuccess**: <code>[GetStreamKeyResponse](amazon_interactive_video_service/models/get_stream_key_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetStreamKeyErrorBody](amazon_interactive_video_service/errors/get_stream_key_error.py)&#93;</code>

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
<summary><code>def get_stream_session(*, body: GetStreamSessionRequest | GetStreamSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetStreamSessionResponse</code></summary>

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
try:
    response = client.getstreamsession.get_stream_session()
    # TODO: Handle 'response' of type GetStreamSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.getstreamsession.get_stream_session()
    # TODO: Handle 'response' of type GetStreamSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamSessionErrorBody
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

**OnSuccess**: <code>[GetStreamSessionResponse](amazon_interactive_video_service/models/get_stream_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetStreamSessionErrorBody](amazon_interactive_video_service/errors/get_stream_session_error.py)&#93;</code>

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
<summary><code>def import_playback_key_pair(*, body: ImportPlaybackKeyPairRequest | ImportPlaybackKeyPairRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportPlaybackKeyPairResponse</code></summary>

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
try:
    response = client.importplaybackkeypair.import_playback_key_pair()
    # TODO: Handle 'response' of type ImportPlaybackKeyPairResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportPlaybackKeyPairErrorBody
```

**Async**

```python
try:
    response = await async_client.importplaybackkeypair.import_playback_key_pair()
    # TODO: Handle 'response' of type ImportPlaybackKeyPairResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportPlaybackKeyPairErrorBody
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

**OnSuccess**: <code>[ImportPlaybackKeyPairResponse](amazon_interactive_video_service/models/import_playback_key_pair_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ImportPlaybackKeyPairErrorBody](amazon_interactive_video_service/errors/import_playback_key_pair_error.py)&#93;</code>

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
<summary><code>def list_channels(*, body: ListChannelsRequest | ListChannelsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListChannelsResponse</code></summary>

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
try:
    response = client.listchannels.list_channels()
    # TODO: Handle 'response' of type ListChannelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListChannelsErrorBody
```

**Async**

```python
try:
    response = await async_client.listchannels.list_channels()
    # TODO: Handle 'response' of type ListChannelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListChannelsErrorBody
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

**OnSuccess**: <code>[ListChannelsResponse](amazon_interactive_video_service/models/list_channels_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListChannelsErrorBody](amazon_interactive_video_service/errors/list_channels_error.py)&#93;</code>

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
<summary><code>def list_playback_key_pairs(*, body: ListPlaybackKeyPairsRequest | ListPlaybackKeyPairsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPlaybackKeyPairsResponse</code></summary>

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
try:
    response = client.listplaybackkeypairs.list_playback_key_pairs()
    # TODO: Handle 'response' of type ListPlaybackKeyPairsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPlaybackKeyPairsErrorBody
```

**Async**

```python
try:
    response = await async_client.listplaybackkeypairs.list_playback_key_pairs()
    # TODO: Handle 'response' of type ListPlaybackKeyPairsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPlaybackKeyPairsErrorBody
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

**OnSuccess**: <code>[ListPlaybackKeyPairsResponse](amazon_interactive_video_service/models/list_playback_key_pairs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListPlaybackKeyPairsErrorBody](amazon_interactive_video_service/errors/list_playback_key_pairs_error.py)&#93;</code>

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
<summary><code>def list_recording_configurations(*, body: ListRecordingConfigurationsRequest | ListRecordingConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRecordingConfigurationsResponse</code></summary>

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
try:
    response = client.listrecordingconfigurations.list_recording_configurations()
    # TODO: Handle 'response' of type ListRecordingConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecordingConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.listrecordingconfigurations.list_recording_configurations()
    # TODO: Handle 'response' of type ListRecordingConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRecordingConfigurationsErrorBody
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

**OnSuccess**: <code>[ListRecordingConfigurationsResponse](amazon_interactive_video_service/models/list_recording_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListRecordingConfigurationsErrorBody](amazon_interactive_video_service/errors/list_recording_configurations_error.py)&#93;</code>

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
<summary><code>def list_stream_keys(*, body: ListStreamKeysRequest | ListStreamKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStreamKeysResponse</code></summary>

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
try:
    response = client.liststreamkeys.list_stream_keys()
    # TODO: Handle 'response' of type ListStreamKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamKeysErrorBody
```

**Async**

```python
try:
    response = await async_client.liststreamkeys.list_stream_keys()
    # TODO: Handle 'response' of type ListStreamKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamKeysErrorBody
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

**OnSuccess**: <code>[ListStreamKeysResponse](amazon_interactive_video_service/models/list_stream_keys_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListStreamKeysErrorBody](amazon_interactive_video_service/errors/list_stream_keys_error.py)&#93;</code>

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
<summary><code>def list_streams(*, body: ListStreamsRequest | ListStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStreamsResponse</code></summary>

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
try:
    response = client.liststreams.list_streams()
    # TODO: Handle 'response' of type ListStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamsErrorBody
```

**Async**

```python
try:
    response = await async_client.liststreams.list_streams()
    # TODO: Handle 'response' of type ListStreamsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamsErrorBody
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

**OnSuccess**: <code>[ListStreamsResponse](amazon_interactive_video_service/models/list_streams_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListStreamsErrorBody](amazon_interactive_video_service/errors/list_streams_error.py)&#93;</code>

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
<summary><code>def list_stream_sessions(*, body: ListStreamSessionsRequest | ListStreamSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStreamSessionsResponse</code></summary>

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
try:
    response = client.liststreamsessions.list_stream_sessions()
    # TODO: Handle 'response' of type ListStreamSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamSessionsErrorBody
```

**Async**

```python
try:
    response = await async_client.liststreamsessions.list_stream_sessions()
    # TODO: Handle 'response' of type ListStreamSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamSessionsErrorBody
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

**OnSuccess**: <code>[ListStreamSessionsResponse](amazon_interactive_video_service/models/list_stream_sessions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListStreamSessionsErrorBody](amazon_interactive_video_service/errors/list_stream_sessions_error.py)&#93;</code>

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
<summary><code>def create_ad_configuration(*, body: CreateAdConfigurationRequest | CreateAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateAdConfigurationResponse</code></summary>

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
try:
    response = client.operations.create_ad_configuration()
    # TODO: Handle 'response' of type CreateAdConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAdConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_ad_configuration()
    # TODO: Handle 'response' of type CreateAdConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAdConfigurationErrorBody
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

**OnSuccess**: <code>[CreateAdConfigurationResponse](amazon_interactive_video_service/models/create_ad_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateAdConfigurationErrorBody](amazon_interactive_video_service/errors/create_ad_configuration_error.py)&#93;</code>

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
<summary><code>def create_chat_token(*, body: CreateChatTokenRequest | CreateChatTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateChatTokenResponse</code></summary>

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
try:
    response = client.operations.create_chat_token()
    # TODO: Handle 'response' of type CreateChatTokenResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateChatTokenErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_chat_token()
    # TODO: Handle 'response' of type CreateChatTokenResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateChatTokenErrorBody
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

**OnSuccess**: <code>[CreateChatTokenResponse](amazon_interactive_video_service/models/create_chat_token_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateChatTokenErrorBody](amazon_interactive_video_service/errors/create_chat_token_error.py)&#93;</code>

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
<summary><code>def create_encoder_configuration(*, body: CreateEncoderConfigurationRequest | CreateEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateEncoderConfigurationResponse</code></summary>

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
try:
    response = client.operations.create_encoder_configuration()
    # TODO: Handle 'response' of type CreateEncoderConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEncoderConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_encoder_configuration()
    # TODO: Handle 'response' of type CreateEncoderConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEncoderConfigurationErrorBody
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

**OnSuccess**: <code>[CreateEncoderConfigurationResponse](amazon_interactive_video_service/models/create_encoder_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/create_encoder_configuration_error.py)&#93;</code>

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
<summary><code>def create_failover_slate_configuration(*, body: CreateFailoverSlateConfigurationRequest | CreateFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateFailoverSlateConfigurationResponse</code></summary>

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
try:
    response = client.operations.create_failover_slate_configuration()
    # TODO: Handle 'response' of type CreateFailoverSlateConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFailoverSlateConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_failover_slate_configuration()
    # TODO: Handle 'response' of type CreateFailoverSlateConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateFailoverSlateConfigurationErrorBody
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

**OnSuccess**: <code>[CreateFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/create_failover_slate_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/create_failover_slate_configuration_error.py)&#93;</code>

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
<summary><code>def create_ingest_configuration(*, body: CreateIngestConfigurationRequest | CreateIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateIngestConfigurationResponse</code></summary>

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
try:
    response = client.operations.create_ingest_configuration()
    # TODO: Handle 'response' of type CreateIngestConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIngestConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_ingest_configuration()
    # TODO: Handle 'response' of type CreateIngestConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIngestConfigurationErrorBody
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

**OnSuccess**: <code>[CreateIngestConfigurationResponse](amazon_interactive_video_service/models/create_ingest_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateIngestConfigurationErrorBody](amazon_interactive_video_service/errors/create_ingest_configuration_error.py)&#93;</code>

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
<summary><code>def create_logging_configuration(*, body: CreateLoggingConfigurationRequest | CreateLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateLoggingConfigurationResponse</code></summary>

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
try:
    response = client.operations.create_logging_configuration()
    # TODO: Handle 'response' of type CreateLoggingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLoggingConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_logging_configuration()
    # TODO: Handle 'response' of type CreateLoggingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLoggingConfigurationErrorBody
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

**OnSuccess**: <code>[CreateLoggingConfigurationResponse](amazon_interactive_video_service/models/create_logging_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/create_logging_configuration_error.py)&#93;</code>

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
<summary><code>def create_participant_token(*, body: CreateParticipantTokenRequest | CreateParticipantTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateParticipantTokenResponse</code></summary>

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
try:
    response = client.operations.create_participant_token()
    # TODO: Handle 'response' of type CreateParticipantTokenResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateParticipantTokenErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_participant_token()
    # TODO: Handle 'response' of type CreateParticipantTokenResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateParticipantTokenErrorBody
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

**OnSuccess**: <code>[CreateParticipantTokenResponse](amazon_interactive_video_service/models/create_participant_token_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateParticipantTokenErrorBody](amazon_interactive_video_service/errors/create_participant_token_error.py)&#93;</code>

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
<summary><code>def create_playback_restriction_policy(*, body: CreatePlaybackRestrictionPolicyRequest | CreatePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreatePlaybackRestrictionPolicyResponse</code></summary>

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
try:
    response = client.operations.create_playback_restriction_policy()
    # TODO: Handle 'response' of type CreatePlaybackRestrictionPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePlaybackRestrictionPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_playback_restriction_policy()
    # TODO: Handle 'response' of type CreatePlaybackRestrictionPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePlaybackRestrictionPolicyErrorBody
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

**OnSuccess**: <code>[CreatePlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/create_playback_restriction_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreatePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/create_playback_restriction_policy_error.py)&#93;</code>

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
<summary><code>def create_room(*, body: CreateRoomRequest | CreateRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateRoomResponse</code></summary>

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
try:
    response = client.operations.create_room()
    # TODO: Handle 'response' of type CreateRoomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRoomErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_room()
    # TODO: Handle 'response' of type CreateRoomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRoomErrorBody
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

**OnSuccess**: <code>[CreateRoomResponse](amazon_interactive_video_service/models/create_room_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateRoomErrorBody](amazon_interactive_video_service/errors/create_room_error.py)&#93;</code>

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
<summary><code>def create_stage(*, body: CreateStageRequest | CreateStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateStageResponse</code></summary>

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
try:
    response = client.operations.create_stage()
    # TODO: Handle 'response' of type CreateStageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_stage()
    # TODO: Handle 'response' of type CreateStageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStageErrorBody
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

**OnSuccess**: <code>[CreateStageResponse](amazon_interactive_video_service/models/create_stage_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateStageErrorBody](amazon_interactive_video_service/errors/create_stage_error.py)&#93;</code>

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
<summary><code>def create_storage_configuration(*, body: CreateStorageConfigurationRequest | CreateStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateStorageConfigurationResponse</code></summary>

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
try:
    response = client.operations.create_storage_configuration()
    # TODO: Handle 'response' of type CreateStorageConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStorageConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_storage_configuration()
    # TODO: Handle 'response' of type CreateStorageConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStorageConfigurationErrorBody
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

**OnSuccess**: <code>[CreateStorageConfigurationResponse](amazon_interactive_video_service/models/create_storage_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[CreateStorageConfigurationErrorBody](amazon_interactive_video_service/errors/create_storage_configuration_error.py)&#93;</code>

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
<summary><code>def delete_ad_configuration(*, body: DeleteAdConfigurationRequest | DeleteAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.operations.delete_ad_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAdConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_ad_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAdConfigurationErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteAdConfigurationErrorBody](amazon_interactive_video_service/errors/delete_ad_configuration_error.py)&#93;</code>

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
<summary><code>def delete_encoder_configuration(*, body: DeleteEncoderConfigurationRequest | DeleteEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.delete_encoder_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEncoderConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_encoder_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEncoderConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/delete_encoder_configuration_error.py)&#93;</code>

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
<summary><code>def delete_failover_slate_configuration(*, body: DeleteFailoverSlateConfigurationRequest | DeleteFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.operations.delete_failover_slate_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFailoverSlateConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_failover_slate_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFailoverSlateConfigurationErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/delete_failover_slate_configuration_error.py)&#93;</code>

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
<summary><code>def delete_ingest_configuration(*, body: DeleteIngestConfigurationRequest | DeleteIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.delete_ingest_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIngestConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_ingest_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIngestConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteIngestConfigurationErrorBody](amazon_interactive_video_service/errors/delete_ingest_configuration_error.py)&#93;</code>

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
<summary><code>def delete_logging_configuration(*, body: DeleteLoggingConfigurationRequest | DeleteLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.operations.delete_logging_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLoggingConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_logging_configuration()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLoggingConfigurationErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/delete_logging_configuration_error.py)&#93;</code>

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
<summary><code>def delete_message(*, body: DeleteMessageRequest | DeleteMessageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteMessageResponse</code></summary>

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
try:
    response = client.operations.delete_message()
    # TODO: Handle 'response' of type DeleteMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMessageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_message()
    # TODO: Handle 'response' of type DeleteMessageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMessageErrorBody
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

**OnSuccess**: <code>[DeleteMessageResponse](amazon_interactive_video_service/models/delete_message_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteMessageErrorBody](amazon_interactive_video_service/errors/delete_message_error.py)&#93;</code>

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
<summary><code>def delete_playback_restriction_policy(*, body: DeletePlaybackRestrictionPolicyRequest | DeletePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.operations.delete_playback_restriction_policy()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePlaybackRestrictionPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_playback_restriction_policy()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePlaybackRestrictionPolicyErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeletePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/delete_playback_restriction_policy_error.py)&#93;</code>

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
<summary><code>def delete_public_key(*, body: DeletePublicKeyRequest | DeletePublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.delete_public_key()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePublicKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_public_key()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePublicKeyErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeletePublicKeyErrorBody](amazon_interactive_video_service/errors/delete_public_key_error.py)&#93;</code>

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
<summary><code>def delete_room(*, body: DeleteRoomRequest | DeleteRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.operations.delete_room()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRoomErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_room()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRoomErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteRoomErrorBody](amazon_interactive_video_service/errors/delete_room_error.py)&#93;</code>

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
<summary><code>def delete_stage(*, body: DeleteStageRequest | DeleteStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.delete_stage()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_stage()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStageErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteStageErrorBody](amazon_interactive_video_service/errors/delete_stage_error.py)&#93;</code>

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
<summary><code>def delete_storage_configuration(*, body: DeleteStorageConfigurationRequest | DeleteStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.delete_storage_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStorageConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.delete_storage_configuration()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStorageConfigurationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DeleteStorageConfigurationErrorBody](amazon_interactive_video_service/errors/delete_storage_configuration_error.py)&#93;</code>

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
<summary><code>def disconnect_participant(*, body: DisconnectParticipantRequest | DisconnectParticipantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.disconnect_participant()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisconnectParticipantErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.disconnect_participant()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisconnectParticipantErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DisconnectParticipantErrorBody](amazon_interactive_video_service/errors/disconnect_participant_error.py)&#93;</code>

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
<summary><code>def disconnect_user(*, body: DisconnectUserRequest | DisconnectUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.disconnect_user()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisconnectUserErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.disconnect_user()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisconnectUserErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[DisconnectUserErrorBody](amazon_interactive_video_service/errors/disconnect_user_error.py)&#93;</code>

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
<summary><code>def get_ad_configuration(*, body: GetAdConfigurationRequest | GetAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetAdConfigurationResponse</code></summary>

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
try:
    response = client.operations.get_ad_configuration()
    # TODO: Handle 'response' of type GetAdConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAdConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_ad_configuration()
    # TODO: Handle 'response' of type GetAdConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetAdConfigurationErrorBody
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

**OnSuccess**: <code>[GetAdConfigurationResponse](amazon_interactive_video_service/models/get_ad_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetAdConfigurationErrorBody](amazon_interactive_video_service/errors/get_ad_configuration_error.py)&#93;</code>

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
<summary><code>def get_composition(*, body: GetCompositionRequest | GetCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetCompositionResponse</code></summary>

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
try:
    response = client.operations.get_composition()
    # TODO: Handle 'response' of type GetCompositionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompositionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_composition()
    # TODO: Handle 'response' of type GetCompositionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCompositionErrorBody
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

**OnSuccess**: <code>[GetCompositionResponse](amazon_interactive_video_service/models/get_composition_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetCompositionErrorBody](amazon_interactive_video_service/errors/get_composition_error.py)&#93;</code>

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
<summary><code>def get_encoder_configuration(*, body: GetEncoderConfigurationRequest | GetEncoderConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetEncoderConfigurationResponse</code></summary>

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
try:
    response = client.operations.get_encoder_configuration()
    # TODO: Handle 'response' of type GetEncoderConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEncoderConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_encoder_configuration()
    # TODO: Handle 'response' of type GetEncoderConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEncoderConfigurationErrorBody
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

**OnSuccess**: <code>[GetEncoderConfigurationResponse](amazon_interactive_video_service/models/get_encoder_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetEncoderConfigurationErrorBody](amazon_interactive_video_service/errors/get_encoder_configuration_error.py)&#93;</code>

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
<summary><code>def get_failover_slate_configuration(*, body: GetFailoverSlateConfigurationRequest | GetFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetFailoverSlateConfigurationResponse</code></summary>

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
try:
    response = client.operations.get_failover_slate_configuration()
    # TODO: Handle 'response' of type GetFailoverSlateConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFailoverSlateConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_failover_slate_configuration()
    # TODO: Handle 'response' of type GetFailoverSlateConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFailoverSlateConfigurationErrorBody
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

**OnSuccess**: <code>[GetFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/get_failover_slate_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/get_failover_slate_configuration_error.py)&#93;</code>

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
<summary><code>def get_ingest_configuration(*, body: GetIngestConfigurationRequest | GetIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetIngestConfigurationResponse</code></summary>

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
try:
    response = client.operations.get_ingest_configuration()
    # TODO: Handle 'response' of type GetIngestConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIngestConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_ingest_configuration()
    # TODO: Handle 'response' of type GetIngestConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIngestConfigurationErrorBody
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

**OnSuccess**: <code>[GetIngestConfigurationResponse](amazon_interactive_video_service/models/get_ingest_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetIngestConfigurationErrorBody](amazon_interactive_video_service/errors/get_ingest_configuration_error.py)&#93;</code>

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
<summary><code>def get_logging_configuration(*, body: GetLoggingConfigurationRequest | GetLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetLoggingConfigurationResponse</code></summary>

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
try:
    response = client.operations.get_logging_configuration()
    # TODO: Handle 'response' of type GetLoggingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoggingConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_logging_configuration()
    # TODO: Handle 'response' of type GetLoggingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLoggingConfigurationErrorBody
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

**OnSuccess**: <code>[GetLoggingConfigurationResponse](amazon_interactive_video_service/models/get_logging_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/get_logging_configuration_error.py)&#93;</code>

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
<summary><code>def get_participant(*, body: GetParticipantRequest | GetParticipantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetParticipantResponse</code></summary>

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
try:
    response = client.operations.get_participant()
    # TODO: Handle 'response' of type GetParticipantResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetParticipantErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_participant()
    # TODO: Handle 'response' of type GetParticipantResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetParticipantErrorBody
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

**OnSuccess**: <code>[GetParticipantResponse](amazon_interactive_video_service/models/get_participant_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetParticipantErrorBody](amazon_interactive_video_service/errors/get_participant_error.py)&#93;</code>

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
<summary><code>def get_playback_restriction_policy(*, body: GetPlaybackRestrictionPolicyRequest | GetPlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPlaybackRestrictionPolicyResponse</code></summary>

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
try:
    response = client.operations.get_playback_restriction_policy()
    # TODO: Handle 'response' of type GetPlaybackRestrictionPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPlaybackRestrictionPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_playback_restriction_policy()
    # TODO: Handle 'response' of type GetPlaybackRestrictionPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPlaybackRestrictionPolicyErrorBody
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

**OnSuccess**: <code>[GetPlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/get_playback_restriction_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetPlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/get_playback_restriction_policy_error.py)&#93;</code>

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
<summary><code>def get_public_key(*, body: GetPublicKeyRequest | GetPublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetPublicKeyResponse</code></summary>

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
try:
    response = client.operations.get_public_key()
    # TODO: Handle 'response' of type GetPublicKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPublicKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_public_key()
    # TODO: Handle 'response' of type GetPublicKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPublicKeyErrorBody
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

**OnSuccess**: <code>[GetPublicKeyResponse](amazon_interactive_video_service/models/get_public_key_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetPublicKeyErrorBody](amazon_interactive_video_service/errors/get_public_key_error.py)&#93;</code>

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
<summary><code>def get_room(*, body: GetRoomRequest | GetRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetRoomResponse</code></summary>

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
try:
    response = client.operations.get_room()
    # TODO: Handle 'response' of type GetRoomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoomErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_room()
    # TODO: Handle 'response' of type GetRoomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoomErrorBody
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

**OnSuccess**: <code>[GetRoomResponse](amazon_interactive_video_service/models/get_room_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetRoomErrorBody](amazon_interactive_video_service/errors/get_room_error.py)&#93;</code>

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
<summary><code>def get_stage(*, body: GetStageRequest | GetStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetStageResponse</code></summary>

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
try:
    response = client.operations.get_stage()
    # TODO: Handle 'response' of type GetStageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_stage()
    # TODO: Handle 'response' of type GetStageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStageErrorBody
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

**OnSuccess**: <code>[GetStageResponse](amazon_interactive_video_service/models/get_stage_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetStageErrorBody](amazon_interactive_video_service/errors/get_stage_error.py)&#93;</code>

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
<summary><code>def get_stage_session(*, body: GetStageSessionRequest | GetStageSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetStageSessionResponse</code></summary>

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
try:
    response = client.operations.get_stage_session()
    # TODO: Handle 'response' of type GetStageSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStageSessionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_stage_session()
    # TODO: Handle 'response' of type GetStageSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStageSessionErrorBody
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

**OnSuccess**: <code>[GetStageSessionResponse](amazon_interactive_video_service/models/get_stage_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetStageSessionErrorBody](amazon_interactive_video_service/errors/get_stage_session_error.py)&#93;</code>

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
<summary><code>def get_storage_configuration(*, body: GetStorageConfigurationRequest | GetStorageConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetStorageConfigurationResponse</code></summary>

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
try:
    response = client.operations.get_storage_configuration()
    # TODO: Handle 'response' of type GetStorageConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStorageConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_storage_configuration()
    # TODO: Handle 'response' of type GetStorageConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStorageConfigurationErrorBody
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

**OnSuccess**: <code>[GetStorageConfigurationResponse](amazon_interactive_video_service/models/get_storage_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[GetStorageConfigurationErrorBody](amazon_interactive_video_service/errors/get_storage_configuration_error.py)&#93;</code>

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
<summary><code>def import_public_key(*, body: ImportPublicKeyRequest | ImportPublicKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ImportPublicKeyResponse</code></summary>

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
try:
    response = client.operations.import_public_key()
    # TODO: Handle 'response' of type ImportPublicKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportPublicKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.import_public_key()
    # TODO: Handle 'response' of type ImportPublicKeyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ImportPublicKeyErrorBody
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

**OnSuccess**: <code>[ImportPublicKeyResponse](amazon_interactive_video_service/models/import_public_key_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ImportPublicKeyErrorBody](amazon_interactive_video_service/errors/import_public_key_error.py)&#93;</code>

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
<summary><code>def insert_ad_break(*, body: InsertAdBreakRequest | InsertAdBreakRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> InsertAdBreakResponse</code></summary>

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
try:
    response = client.operations.insert_ad_break()
    # TODO: Handle 'response' of type InsertAdBreakResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InsertAdBreakErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.insert_ad_break()
    # TODO: Handle 'response' of type InsertAdBreakResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type InsertAdBreakErrorBody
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

**OnSuccess**: <code>[InsertAdBreakResponse](amazon_interactive_video_service/models/insert_ad_break_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[InsertAdBreakErrorBody](amazon_interactive_video_service/errors/insert_ad_break_error.py)&#93;</code>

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
<summary><code>def list_ad_configurations(*, body: ListAdConfigurationsRequest | ListAdConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAdConfigurationsResponse</code></summary>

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
try:
    response = client.operations.list_ad_configurations()
    # TODO: Handle 'response' of type ListAdConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAdConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_ad_configurations()
    # TODO: Handle 'response' of type ListAdConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAdConfigurationsErrorBody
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

**OnSuccess**: <code>[ListAdConfigurationsResponse](amazon_interactive_video_service/models/list_ad_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListAdConfigurationsErrorBody](amazon_interactive_video_service/errors/list_ad_configurations_error.py)&#93;</code>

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
<summary><code>def list_compositions(*, body: ListCompositionsRequest | ListCompositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListCompositionsResponse</code></summary>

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
try:
    response = client.operations.list_compositions()
    # TODO: Handle 'response' of type ListCompositionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCompositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_compositions()
    # TODO: Handle 'response' of type ListCompositionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCompositionsErrorBody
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

**OnSuccess**: <code>[ListCompositionsResponse](amazon_interactive_video_service/models/list_compositions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListCompositionsErrorBody](amazon_interactive_video_service/errors/list_compositions_error.py)&#93;</code>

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
<summary><code>def list_encoder_configurations(*, body: ListEncoderConfigurationsRequest | ListEncoderConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListEncoderConfigurationsResponse</code></summary>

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
try:
    response = client.operations.list_encoder_configurations()
    # TODO: Handle 'response' of type ListEncoderConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEncoderConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_encoder_configurations()
    # TODO: Handle 'response' of type ListEncoderConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEncoderConfigurationsErrorBody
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

**OnSuccess**: <code>[ListEncoderConfigurationsResponse](amazon_interactive_video_service/models/list_encoder_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListEncoderConfigurationsErrorBody](amazon_interactive_video_service/errors/list_encoder_configurations_error.py)&#93;</code>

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
<summary><code>def list_failover_slate_configurations(*, body: ListFailoverSlateConfigurationsRequest | ListFailoverSlateConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListFailoverSlateConfigurationsResponse</code></summary>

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
try:
    response = client.operations.list_failover_slate_configurations()
    # TODO: Handle 'response' of type ListFailoverSlateConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFailoverSlateConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_failover_slate_configurations()
    # TODO: Handle 'response' of type ListFailoverSlateConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFailoverSlateConfigurationsErrorBody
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

**OnSuccess**: <code>[ListFailoverSlateConfigurationsResponse](amazon_interactive_video_service/models/list_failover_slate_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListFailoverSlateConfigurationsErrorBody](amazon_interactive_video_service/errors/list_failover_slate_configurations_error.py)&#93;</code>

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
<summary><code>def list_ingest_configurations(*, body: ListIngestConfigurationsRequest | ListIngestConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIngestConfigurationsResponse</code></summary>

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
try:
    response = client.operations.list_ingest_configurations()
    # TODO: Handle 'response' of type ListIngestConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIngestConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_ingest_configurations()
    # TODO: Handle 'response' of type ListIngestConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIngestConfigurationsErrorBody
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

**OnSuccess**: <code>[ListIngestConfigurationsResponse](amazon_interactive_video_service/models/list_ingest_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListIngestConfigurationsErrorBody](amazon_interactive_video_service/errors/list_ingest_configurations_error.py)&#93;</code>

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
<summary><code>def list_logging_configurations(*, body: ListLoggingConfigurationsRequest | ListLoggingConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListLoggingConfigurationsResponse</code></summary>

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
try:
    response = client.operations.list_logging_configurations()
    # TODO: Handle 'response' of type ListLoggingConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLoggingConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_logging_configurations()
    # TODO: Handle 'response' of type ListLoggingConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLoggingConfigurationsErrorBody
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

**OnSuccess**: <code>[ListLoggingConfigurationsResponse](amazon_interactive_video_service/models/list_logging_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListLoggingConfigurationsErrorBody](amazon_interactive_video_service/errors/list_logging_configurations_error.py)&#93;</code>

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
<summary><code>def list_participant_events(*, body: ListParticipantEventsRequest | ListParticipantEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListParticipantEventsResponse</code></summary>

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
try:
    response = client.operations.list_participant_events()
    # TODO: Handle 'response' of type ListParticipantEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListParticipantEventsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_participant_events()
    # TODO: Handle 'response' of type ListParticipantEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListParticipantEventsErrorBody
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

**OnSuccess**: <code>[ListParticipantEventsResponse](amazon_interactive_video_service/models/list_participant_events_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListParticipantEventsErrorBody](amazon_interactive_video_service/errors/list_participant_events_error.py)&#93;</code>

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
<summary><code>def list_participant_replicas(*, body: ListParticipantReplicasRequest | ListParticipantReplicasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListParticipantReplicasResponse</code></summary>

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
try:
    response = client.operations.list_participant_replicas()
    # TODO: Handle 'response' of type ListParticipantReplicasResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListParticipantReplicasErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_participant_replicas()
    # TODO: Handle 'response' of type ListParticipantReplicasResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListParticipantReplicasErrorBody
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

**OnSuccess**: <code>[ListParticipantReplicasResponse](amazon_interactive_video_service/models/list_participant_replicas_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListParticipantReplicasErrorBody](amazon_interactive_video_service/errors/list_participant_replicas_error.py)&#93;</code>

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
<summary><code>def list_participants(*, body: ListParticipantsRequest | ListParticipantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListParticipantsResponse</code></summary>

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
try:
    response = client.operations.list_participants()
    # TODO: Handle 'response' of type ListParticipantsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListParticipantsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_participants()
    # TODO: Handle 'response' of type ListParticipantsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListParticipantsErrorBody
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

**OnSuccess**: <code>[ListParticipantsResponse](amazon_interactive_video_service/models/list_participants_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListParticipantsErrorBody](amazon_interactive_video_service/errors/list_participants_error.py)&#93;</code>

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
<summary><code>def list_playback_restriction_policies(*, body: ListPlaybackRestrictionPoliciesRequest | ListPlaybackRestrictionPoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPlaybackRestrictionPoliciesResponse</code></summary>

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
try:
    response = client.operations.list_playback_restriction_policies()
    # TODO: Handle 'response' of type ListPlaybackRestrictionPoliciesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPlaybackRestrictionPoliciesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_playback_restriction_policies()
    # TODO: Handle 'response' of type ListPlaybackRestrictionPoliciesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPlaybackRestrictionPoliciesErrorBody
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

**OnSuccess**: <code>[ListPlaybackRestrictionPoliciesResponse](amazon_interactive_video_service/models/list_playback_restriction_policies_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListPlaybackRestrictionPoliciesErrorBody](amazon_interactive_video_service/errors/list_playback_restriction_policies_error.py)&#93;</code>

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
<summary><code>def list_public_keys(*, body: ListPublicKeysRequest | ListPublicKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListPublicKeysResponse</code></summary>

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
try:
    response = client.operations.list_public_keys()
    # TODO: Handle 'response' of type ListPublicKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPublicKeysErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_public_keys()
    # TODO: Handle 'response' of type ListPublicKeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPublicKeysErrorBody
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

**OnSuccess**: <code>[ListPublicKeysResponse](amazon_interactive_video_service/models/list_public_keys_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListPublicKeysErrorBody](amazon_interactive_video_service/errors/list_public_keys_error.py)&#93;</code>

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
<summary><code>def list_rooms(*, body: ListRoomsRequest | ListRoomsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRoomsResponse</code></summary>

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
try:
    response = client.operations.list_rooms()
    # TODO: Handle 'response' of type ListRoomsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRoomsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_rooms()
    # TODO: Handle 'response' of type ListRoomsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRoomsErrorBody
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

**OnSuccess**: <code>[ListRoomsResponse](amazon_interactive_video_service/models/list_rooms_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListRoomsErrorBody](amazon_interactive_video_service/errors/list_rooms_error.py)&#93;</code>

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
<summary><code>def list_stage_sessions(*, body: ListStageSessionsRequest | ListStageSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStageSessionsResponse</code></summary>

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
try:
    response = client.operations.list_stage_sessions()
    # TODO: Handle 'response' of type ListStageSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStageSessionsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_stage_sessions()
    # TODO: Handle 'response' of type ListStageSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStageSessionsErrorBody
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

**OnSuccess**: <code>[ListStageSessionsResponse](amazon_interactive_video_service/models/list_stage_sessions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListStageSessionsErrorBody](amazon_interactive_video_service/errors/list_stage_sessions_error.py)&#93;</code>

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
<summary><code>def list_stages(*, body: ListStagesRequest | ListStagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStagesResponse</code></summary>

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
try:
    response = client.operations.list_stages()
    # TODO: Handle 'response' of type ListStagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStagesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_stages()
    # TODO: Handle 'response' of type ListStagesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStagesErrorBody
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

**OnSuccess**: <code>[ListStagesResponse](amazon_interactive_video_service/models/list_stages_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListStagesErrorBody](amazon_interactive_video_service/errors/list_stages_error.py)&#93;</code>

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
<summary><code>def list_storage_configurations(*, body: ListStorageConfigurationsRequest | ListStorageConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStorageConfigurationsResponse</code></summary>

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
try:
    response = client.operations.list_storage_configurations()
    # TODO: Handle 'response' of type ListStorageConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorageConfigurationsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_storage_configurations()
    # TODO: Handle 'response' of type ListStorageConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorageConfigurationsErrorBody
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

**OnSuccess**: <code>[ListStorageConfigurationsResponse](amazon_interactive_video_service/models/list_storage_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListStorageConfigurationsErrorBody](amazon_interactive_video_service/errors/list_storage_configurations_error.py)&#93;</code>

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
<summary><code>def revoke_connection_token(*, body: RevokeConnectionTokenRequest | RevokeConnectionTokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.revoke_connection_token()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokeConnectionTokenErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.revoke_connection_token()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RevokeConnectionTokenErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[RevokeConnectionTokenErrorBody](amazon_interactive_video_service/errors/revoke_connection_token_error.py)&#93;</code>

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
<summary><code>def send_event(*, body: SendEventRequest | SendEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> SendEventResponse</code></summary>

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
try:
    response = client.operations.send_event()
    # TODO: Handle 'response' of type SendEventResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendEventErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.send_event()
    # TODO: Handle 'response' of type SendEventResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendEventErrorBody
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

**OnSuccess**: <code>[SendEventResponse](amazon_interactive_video_service/models/send_event_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[SendEventErrorBody](amazon_interactive_video_service/errors/send_event_error.py)&#93;</code>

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
<summary><code>def start_composition(*, body: StartCompositionRequest | StartCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartCompositionResponse</code></summary>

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
try:
    response = client.operations.start_composition()
    # TODO: Handle 'response' of type StartCompositionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCompositionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_composition()
    # TODO: Handle 'response' of type StartCompositionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartCompositionErrorBody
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

**OnSuccess**: <code>[StartCompositionResponse](amazon_interactive_video_service/models/start_composition_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[StartCompositionErrorBody](amazon_interactive_video_service/errors/start_composition_error.py)&#93;</code>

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
<summary><code>def start_participant_replication(*, body: StartParticipantReplicationRequest | StartParticipantReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartParticipantReplicationResponse</code></summary>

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
try:
    response = client.operations.start_participant_replication()
    # TODO: Handle 'response' of type StartParticipantReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartParticipantReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_participant_replication()
    # TODO: Handle 'response' of type StartParticipantReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartParticipantReplicationErrorBody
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

**OnSuccess**: <code>[StartParticipantReplicationResponse](amazon_interactive_video_service/models/start_participant_replication_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[StartParticipantReplicationErrorBody](amazon_interactive_video_service/errors/start_participant_replication_error.py)&#93;</code>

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
<summary><code>def stop_composition(*, body: StopCompositionRequest | StopCompositionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.operations.stop_composition()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopCompositionErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.stop_composition()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopCompositionErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[StopCompositionErrorBody](amazon_interactive_video_service/errors/stop_composition_error.py)&#93;</code>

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
<summary><code>def stop_participant_replication(*, body: StopParticipantReplicationRequest | StopParticipantReplicationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StopParticipantReplicationResponse</code></summary>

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
try:
    response = client.operations.stop_participant_replication()
    # TODO: Handle 'response' of type StopParticipantReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopParticipantReplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.stop_participant_replication()
    # TODO: Handle 'response' of type StopParticipantReplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopParticipantReplicationErrorBody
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

**OnSuccess**: <code>[StopParticipantReplicationResponse](amazon_interactive_video_service/models/stop_participant_replication_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[StopParticipantReplicationErrorBody](amazon_interactive_video_service/errors/stop_participant_replication_error.py)&#93;</code>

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
<summary><code>def update_ad_configuration(*, body: UpdateAdConfigurationRequest | UpdateAdConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateAdConfigurationResponse</code></summary>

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
try:
    response = client.operations.update_ad_configuration()
    # TODO: Handle 'response' of type UpdateAdConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAdConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_ad_configuration()
    # TODO: Handle 'response' of type UpdateAdConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateAdConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateAdConfigurationResponse](amazon_interactive_video_service/models/update_ad_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdateAdConfigurationErrorBody](amazon_interactive_video_service/errors/update_ad_configuration_error.py)&#93;</code>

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
<summary><code>def update_failover_slate_configuration(*, body: UpdateFailoverSlateConfigurationRequest | UpdateFailoverSlateConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateFailoverSlateConfigurationResponse</code></summary>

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
try:
    response = client.operations.update_failover_slate_configuration()
    # TODO: Handle 'response' of type UpdateFailoverSlateConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFailoverSlateConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_failover_slate_configuration()
    # TODO: Handle 'response' of type UpdateFailoverSlateConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFailoverSlateConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateFailoverSlateConfigurationResponse](amazon_interactive_video_service/models/update_failover_slate_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdateFailoverSlateConfigurationErrorBody](amazon_interactive_video_service/errors/update_failover_slate_configuration_error.py)&#93;</code>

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
<summary><code>def update_ingest_configuration(*, body: UpdateIngestConfigurationRequest | UpdateIngestConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateIngestConfigurationResponse</code></summary>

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
try:
    response = client.operations.update_ingest_configuration()
    # TODO: Handle 'response' of type UpdateIngestConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIngestConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_ingest_configuration()
    # TODO: Handle 'response' of type UpdateIngestConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIngestConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateIngestConfigurationResponse](amazon_interactive_video_service/models/update_ingest_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdateIngestConfigurationErrorBody](amazon_interactive_video_service/errors/update_ingest_configuration_error.py)&#93;</code>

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
<summary><code>def update_logging_configuration(*, body: UpdateLoggingConfigurationRequest | UpdateLoggingConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateLoggingConfigurationResponse</code></summary>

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
try:
    response = client.operations.update_logging_configuration()
    # TODO: Handle 'response' of type UpdateLoggingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLoggingConfigurationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_logging_configuration()
    # TODO: Handle 'response' of type UpdateLoggingConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLoggingConfigurationErrorBody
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

**OnSuccess**: <code>[UpdateLoggingConfigurationResponse](amazon_interactive_video_service/models/update_logging_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdateLoggingConfigurationErrorBody](amazon_interactive_video_service/errors/update_logging_configuration_error.py)&#93;</code>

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
<summary><code>def update_playback_restriction_policy(*, body: UpdatePlaybackRestrictionPolicyRequest | UpdatePlaybackRestrictionPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdatePlaybackRestrictionPolicyResponse</code></summary>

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
try:
    response = client.operations.update_playback_restriction_policy()
    # TODO: Handle 'response' of type UpdatePlaybackRestrictionPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePlaybackRestrictionPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_playback_restriction_policy()
    # TODO: Handle 'response' of type UpdatePlaybackRestrictionPolicyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePlaybackRestrictionPolicyErrorBody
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

**OnSuccess**: <code>[UpdatePlaybackRestrictionPolicyResponse](amazon_interactive_video_service/models/update_playback_restriction_policy_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdatePlaybackRestrictionPolicyErrorBody](amazon_interactive_video_service/errors/update_playback_restriction_policy_error.py)&#93;</code>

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
<summary><code>def update_room(*, body: UpdateRoomRequest | UpdateRoomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateRoomResponse</code></summary>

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
try:
    response = client.operations.update_room()
    # TODO: Handle 'response' of type UpdateRoomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRoomErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_room()
    # TODO: Handle 'response' of type UpdateRoomResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRoomErrorBody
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

**OnSuccess**: <code>[UpdateRoomResponse](amazon_interactive_video_service/models/update_room_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdateRoomErrorBody](amazon_interactive_video_service/errors/update_room_error.py)&#93;</code>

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
<summary><code>def update_stage(*, body: UpdateStageRequest | UpdateStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateStageResponse</code></summary>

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
try:
    response = client.operations.update_stage()
    # TODO: Handle 'response' of type UpdateStageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStageErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.update_stage()
    # TODO: Handle 'response' of type UpdateStageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStageErrorBody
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

**OnSuccess**: <code>[UpdateStageResponse](amazon_interactive_video_service/models/update_stage_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdateStageErrorBody](amazon_interactive_video_service/errors/update_stage_error.py)&#93;</code>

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
<summary><code>def put_metadata(*, body: PutMetadataRequest | PutMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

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
try:
    response = client.putmetadata.put_metadata()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutMetadataErrorBody
```

**Async**

```python
try:
    response = await async_client.putmetadata.put_metadata()
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutMetadataErrorBody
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

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[PutMetadataErrorBody](amazon_interactive_video_service/errors/put_metadata_error.py)&#93;</code>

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
<summary><code>def start_viewer_session_revocation(*, body: StartViewerSessionRevocationRequest | StartViewerSessionRevocationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.startviewersessionrevocation.start_viewer_session_revocation()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartViewerSessionRevocationErrorBody
```

**Async**

```python
try:
    response = await async_client.startviewersessionrevocation.start_viewer_session_revocation()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartViewerSessionRevocationErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[StartViewerSessionRevocationErrorBody](amazon_interactive_video_service/errors/start_viewer_session_revocation_error.py)&#93;</code>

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
<summary><code>def stop_stream(*, body: StopStreamRequest | StopStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.stopstream.stop_stream()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.stopstream.stop_stream()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopStreamErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[StopStreamErrorBody](amazon_interactive_video_service/errors/stop_stream_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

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
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_interactive_video_service/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_interactive_video_service/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_interactive_video_service/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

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
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_interactive_video_service/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def update_channel(*, body: UpdateChannelRequest | UpdateChannelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateChannelResponse</code></summary>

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
try:
    response = client.updatechannel.update_channel()
    # TODO: Handle 'response' of type UpdateChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateChannelErrorBody
```

**Async**

```python
try:
    response = await async_client.updatechannel.update_channel()
    # TODO: Handle 'response' of type UpdateChannelResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateChannelErrorBody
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

**OnSuccess**: <code>[UpdateChannelResponse](amazon_interactive_video_service/models/update_channel_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_interactive_video_service/core/exceptions.py)&#91;[UpdateChannelErrorBody](amazon_interactive_video_service/errors/update_channel_error.py)&#93;</code>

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

