from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.batchgetchannel import AsyncBatchgetchannel
from .apis.batchgetstreamkey import AsyncBatchgetstreamkey
from .apis.batchstartviewersessionrevocation import AsyncBatchstartviewersessionrevocation
from .apis.createchannel import AsyncCreatechannel
from .apis.createrecordingconfiguration import AsyncCreaterecordingconfiguration
from .apis.createstreamkey import AsyncCreatestreamkey
from .apis.deletechannel import AsyncDeletechannel
from .apis.deleteplaybackkeypair import AsyncDeleteplaybackkeypair
from .apis.deleterecordingconfiguration import AsyncDeleterecordingconfiguration
from .apis.deletestreamkey import AsyncDeletestreamkey
from .apis.getchannel import AsyncGetchannel
from .apis.getplaybackkeypair import AsyncGetplaybackkeypair
from .apis.getrecordingconfiguration import AsyncGetrecordingconfiguration
from .apis.getstream import AsyncGetstream
from .apis.getstreamkey import AsyncGetstreamkey
from .apis.getstreamsession import AsyncGetstreamsession
from .apis.importplaybackkeypair import AsyncImportplaybackkeypair
from .apis.listchannels import AsyncListchannels
from .apis.listplaybackkeypairs import AsyncListplaybackkeypairs
from .apis.listrecordingconfigurations import AsyncListrecordingconfigurations
from .apis.liststreamkeys import AsyncListstreamkeys
from .apis.liststreams import AsyncListstreams
from .apis.liststreamsessions import AsyncListstreamsessions
from .apis.operations import AsyncOperations
from .apis.putmetadata import AsyncPutmetadata
from .apis.startviewersessionrevocation import AsyncStartviewersessionrevocation
from .apis.stopstream import AsyncStopstream
from .apis.tags import AsyncTags
from .apis.updatechannel import AsyncUpdatechannel
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonInteractiveVideoServiceClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonInteractiveVideoServiceClient(BaseAmazonInteractiveVideoServiceClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonInteractiveVideoServiceClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_INTERACTIVE_VIDEO_SERVICE_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def batchgetchannel(self) -> AsyncBatchgetchannel:
        return AsyncBatchgetchannel(self._raw_client, self._server, self._auth)

    @cached_property
    def batchgetstreamkey(self) -> AsyncBatchgetstreamkey:
        return AsyncBatchgetstreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def batchstartviewersessionrevocation(self) -> AsyncBatchstartviewersessionrevocation:
        return AsyncBatchstartviewersessionrevocation(self._raw_client, self._server, self._auth)

    @cached_property
    def createchannel(self) -> AsyncCreatechannel:
        return AsyncCreatechannel(self._raw_client, self._server, self._auth)

    @cached_property
    def createrecordingconfiguration(self) -> AsyncCreaterecordingconfiguration:
        return AsyncCreaterecordingconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def createstreamkey(self) -> AsyncCreatestreamkey:
        return AsyncCreatestreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def deletechannel(self) -> AsyncDeletechannel:
        return AsyncDeletechannel(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteplaybackkeypair(self) -> AsyncDeleteplaybackkeypair:
        return AsyncDeleteplaybackkeypair(self._raw_client, self._server, self._auth)

    @cached_property
    def deleterecordingconfiguration(self) -> AsyncDeleterecordingconfiguration:
        return AsyncDeleterecordingconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def deletestreamkey(self) -> AsyncDeletestreamkey:
        return AsyncDeletestreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def getchannel(self) -> AsyncGetchannel:
        return AsyncGetchannel(self._raw_client, self._server, self._auth)

    @cached_property
    def getplaybackkeypair(self) -> AsyncGetplaybackkeypair:
        return AsyncGetplaybackkeypair(self._raw_client, self._server, self._auth)

    @cached_property
    def getrecordingconfiguration(self) -> AsyncGetrecordingconfiguration:
        return AsyncGetrecordingconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def getstream(self) -> AsyncGetstream:
        return AsyncGetstream(self._raw_client, self._server, self._auth)

    @cached_property
    def getstreamkey(self) -> AsyncGetstreamkey:
        return AsyncGetstreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def getstreamsession(self) -> AsyncGetstreamsession:
        return AsyncGetstreamsession(self._raw_client, self._server, self._auth)

    @cached_property
    def importplaybackkeypair(self) -> AsyncImportplaybackkeypair:
        return AsyncImportplaybackkeypair(self._raw_client, self._server, self._auth)

    @cached_property
    def listchannels(self) -> AsyncListchannels:
        return AsyncListchannels(self._raw_client, self._server, self._auth)

    @cached_property
    def listplaybackkeypairs(self) -> AsyncListplaybackkeypairs:
        return AsyncListplaybackkeypairs(self._raw_client, self._server, self._auth)

    @cached_property
    def listrecordingconfigurations(self) -> AsyncListrecordingconfigurations:
        return AsyncListrecordingconfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def liststreamkeys(self) -> AsyncListstreamkeys:
        return AsyncListstreamkeys(self._raw_client, self._server, self._auth)

    @cached_property
    def liststreams(self) -> AsyncListstreams:
        return AsyncListstreams(self._raw_client, self._server, self._auth)

    @cached_property
    def liststreamsessions(self) -> AsyncListstreamsessions:
        return AsyncListstreamsessions(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def putmetadata(self) -> AsyncPutmetadata:
        return AsyncPutmetadata(self._raw_client, self._server, self._auth)

    @cached_property
    def startviewersessionrevocation(self) -> AsyncStartviewersessionrevocation:
        return AsyncStartviewersessionrevocation(self._raw_client, self._server, self._auth)

    @cached_property
    def stopstream(self) -> AsyncStopstream:
        return AsyncStopstream(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def updatechannel(self) -> AsyncUpdatechannel:
        return AsyncUpdatechannel(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonInteractiveVideoServiceClient
