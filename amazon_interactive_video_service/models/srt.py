from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Srt(SdkBaseModel):
    endpoint: Optional[str] = UNSET
    """The endpoint to be used when streaming with IVS using the SRT protocol."""

    passphrase: Optional[str] = UNSET
    """Auto-generated passphrase to enable encryption. This field is applicable only if the end user has not enabled the
    insecureIngest option for the channel."""


class SrtDict(TypedDict):
    endpoint: NotRequired[str]
    passphrase: NotRequired[str]
