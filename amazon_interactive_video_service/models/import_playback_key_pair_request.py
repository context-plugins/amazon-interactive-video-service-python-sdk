from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportPlaybackKeyPairRequest(SdkBaseModel):
    public_key_material: str = Field(alias="publicKeyMaterial")
    """The public portion of a customer-generated key pair."""

    name: Optional[str] = UNSET
    """Playback-key-pair name. The value does not need to be unique."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags provided with the request are added to the playback key pair tags. See Best practices and strategies in
    Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what is documented there."""


class ImportPlaybackKeyPairRequestDict(TypedDict):
    public_key_material: str
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
