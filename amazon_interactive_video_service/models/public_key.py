from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PublicKey(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Public key ARN."""

    name: Optional[str] = UNSET
    """Public key name."""

    public_key_material: Optional[str] = Field(default=UNSET, alias="publicKeyMaterial")
    """Public key material."""

    fingerprint: Optional[str] = UNSET
    """The public key fingerprint, a short string used to identify or verify the full public key."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class PublicKeyDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    public_key_material: NotRequired[str]
    fingerprint: NotRequired[str]
    tags: NotRequired[dict[str, str]]
