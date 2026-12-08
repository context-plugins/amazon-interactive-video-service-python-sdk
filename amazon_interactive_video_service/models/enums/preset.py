from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Preset(str, Enum):
    """Optional transcode preset for the channel. This is selectable only for ADVANCED_HD and ADVANCED_SD channel types.
    For those channel types, the default preset is HIGHER_BANDWIDTH_DELIVERY. For other channel types (BASIC and
    STANDARD), preset is the empty string ("")."""

    HIGHER_BANDWIDTH_DELIVERY = "HIGHER_BANDWIDTH_DELIVERY"
    CONSTRAINED_BANDWIDTH_DELIVERY = "CONSTRAINED_BANDWIDTH_DELIVERY"

    __str__ = str.__str__


PresetOrStr: TypeAlias = Annotated[Preset | str, open_enum_validator(Preset)]
