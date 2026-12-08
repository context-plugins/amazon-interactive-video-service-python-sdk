from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportPublicKeyRequest(SdkBaseModel):
    public_key_material: str = Field(alias="publicKeyMaterial")
    """The content of the public key to be imported."""

    name: Optional[str] = UNSET
    """Name of the public key to be imported."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value). See Best practices and
    strategies in Tagging AWS Resources and Tag Editor for details, including restrictions that apply to tags and "Tag
    naming limits and requirements"; Amazon IVS has no constraints on tags beyond what is documented there."""


class ImportPublicKeyRequestDict(TypedDict):
    public_key_material: str
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
