from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_key import PublicKey, PublicKeyDict


class ImportPublicKeyResponse(SdkBaseModel):
    public_key: Optional[PublicKey] = Field(default=UNSET, alias="publicKey")


class ImportPublicKeyResponseDict(TypedDict):
    public_key: NotRequired[PublicKeyDict]
