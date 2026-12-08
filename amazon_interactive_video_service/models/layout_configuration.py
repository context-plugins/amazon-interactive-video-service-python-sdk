from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grid_configuration import GridConfiguration, GridConfigurationDict
from .pip_configuration import PipConfiguration, PipConfigurationDict


class LayoutConfiguration(SdkBaseModel):
    grid: Optional[GridConfiguration] = UNSET
    pip: Optional[PipConfiguration] = UNSET


class LayoutConfigurationDict(TypedDict):
    grid: NotRequired[GridConfigurationDict]
    pip: NotRequired[PipConfigurationDict]
