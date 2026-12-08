from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .composition import Composition, CompositionDict


class StartCompositionResponse(SdkBaseModel):
    composition: Optional[Composition] = UNSET


class StartCompositionResponseDict(TypedDict):
    composition: NotRequired[CompositionDict]
