from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.batchgetchannel import Batchgetchannel
from .apis.batchgetstreamkey import Batchgetstreamkey
from .apis.batchstartviewersessionrevocation import Batchstartviewersessionrevocation
from .apis.createchannel import Createchannel
from .apis.createrecordingconfiguration import Createrecordingconfiguration
from .apis.createstreamkey import Createstreamkey
from .apis.deletechannel import Deletechannel
from .apis.deleteplaybackkeypair import Deleteplaybackkeypair
from .apis.deleterecordingconfiguration import Deleterecordingconfiguration
from .apis.deletestreamkey import Deletestreamkey
from .apis.getchannel import Getchannel
from .apis.getplaybackkeypair import Getplaybackkeypair
from .apis.getrecordingconfiguration import Getrecordingconfiguration
from .apis.getstream import Getstream
from .apis.getstreamkey import Getstreamkey
from .apis.getstreamsession import Getstreamsession
from .apis.importplaybackkeypair import Importplaybackkeypair
from .apis.listchannels import Listchannels
from .apis.listplaybackkeypairs import Listplaybackkeypairs
from .apis.listrecordingconfigurations import Listrecordingconfigurations
from .apis.liststreamkeys import Liststreamkeys
from .apis.liststreams import Liststreams
from .apis.liststreamsessions import Liststreamsessions
from .apis.operations import Operations
from .apis.putmetadata import Putmetadata
from .apis.startviewersessionrevocation import Startviewersessionrevocation
from .apis.stopstream import Stopstream
from .apis.tags import Tags
from .apis.updatechannel import Updatechannel
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonInteractiveVideoServiceClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonInteractiveVideoServiceClient(BaseAmazonInteractiveVideoServiceClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def batchgetchannel(self) -> Batchgetchannel:
        return Batchgetchannel(self._raw_client, self._server, self._auth)

    @cached_property
    def batchgetstreamkey(self) -> Batchgetstreamkey:
        return Batchgetstreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def batchstartviewersessionrevocation(self) -> Batchstartviewersessionrevocation:
        return Batchstartviewersessionrevocation(self._raw_client, self._server, self._auth)

    @cached_property
    def createchannel(self) -> Createchannel:
        return Createchannel(self._raw_client, self._server, self._auth)

    @cached_property
    def createrecordingconfiguration(self) -> Createrecordingconfiguration:
        return Createrecordingconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def createstreamkey(self) -> Createstreamkey:
        return Createstreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def deletechannel(self) -> Deletechannel:
        return Deletechannel(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteplaybackkeypair(self) -> Deleteplaybackkeypair:
        return Deleteplaybackkeypair(self._raw_client, self._server, self._auth)

    @cached_property
    def deleterecordingconfiguration(self) -> Deleterecordingconfiguration:
        return Deleterecordingconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def deletestreamkey(self) -> Deletestreamkey:
        return Deletestreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def getchannel(self) -> Getchannel:
        return Getchannel(self._raw_client, self._server, self._auth)

    @cached_property
    def getplaybackkeypair(self) -> Getplaybackkeypair:
        return Getplaybackkeypair(self._raw_client, self._server, self._auth)

    @cached_property
    def getrecordingconfiguration(self) -> Getrecordingconfiguration:
        return Getrecordingconfiguration(self._raw_client, self._server, self._auth)

    @cached_property
    def getstream(self) -> Getstream:
        return Getstream(self._raw_client, self._server, self._auth)

    @cached_property
    def getstreamkey(self) -> Getstreamkey:
        return Getstreamkey(self._raw_client, self._server, self._auth)

    @cached_property
    def getstreamsession(self) -> Getstreamsession:
        return Getstreamsession(self._raw_client, self._server, self._auth)

    @cached_property
    def importplaybackkeypair(self) -> Importplaybackkeypair:
        return Importplaybackkeypair(self._raw_client, self._server, self._auth)

    @cached_property
    def listchannels(self) -> Listchannels:
        return Listchannels(self._raw_client, self._server, self._auth)

    @cached_property
    def listplaybackkeypairs(self) -> Listplaybackkeypairs:
        return Listplaybackkeypairs(self._raw_client, self._server, self._auth)

    @cached_property
    def listrecordingconfigurations(self) -> Listrecordingconfigurations:
        return Listrecordingconfigurations(self._raw_client, self._server, self._auth)

    @cached_property
    def liststreamkeys(self) -> Liststreamkeys:
        return Liststreamkeys(self._raw_client, self._server, self._auth)

    @cached_property
    def liststreams(self) -> Liststreams:
        return Liststreams(self._raw_client, self._server, self._auth)

    @cached_property
    def liststreamsessions(self) -> Liststreamsessions:
        return Liststreamsessions(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def putmetadata(self) -> Putmetadata:
        return Putmetadata(self._raw_client, self._server, self._auth)

    @cached_property
    def startviewersessionrevocation(self) -> Startviewersessionrevocation:
        return Startviewersessionrevocation(self._raw_client, self._server, self._auth)

    @cached_property
    def stopstream(self) -> Stopstream:
        return Stopstream(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def updatechannel(self) -> Updatechannel:
        return Updatechannel(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonInteractiveVideoServiceClient
