from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_key import PublicKey, PublicKeyDict


class GetPublicKeyResponse(SdkBaseModel):
    public_key: Optional[PublicKey] = Field(default=UNSET, alias="publicKey")


class GetPublicKeyResponseDict(TypedDict):
    public_key: NotRequired[PublicKeyDict]
