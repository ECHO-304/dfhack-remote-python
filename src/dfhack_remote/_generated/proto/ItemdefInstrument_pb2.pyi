from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PitchChoiceType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MEMBRANE_POSITION: _ClassVar[PitchChoiceType]
    SUBPART_CHOICE: _ClassVar[PitchChoiceType]
    KEYBOARD: _ClassVar[PitchChoiceType]
    STOPPING_FRET: _ClassVar[PitchChoiceType]
    STOPPING_AGAINST_BODY: _ClassVar[PitchChoiceType]
    STOPPING_HOLE: _ClassVar[PitchChoiceType]
    STOPPING_HOLE_KEY: _ClassVar[PitchChoiceType]
    SLIDE: _ClassVar[PitchChoiceType]
    HARMONIC_SERIES: _ClassVar[PitchChoiceType]
    VALVE_ROUTES_AIR: _ClassVar[PitchChoiceType]
    BP_IN_BELL: _ClassVar[PitchChoiceType]
    FOOT_PEDALS: _ClassVar[PitchChoiceType]

class SoundProductionType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PLUCKED_BY_BP: _ClassVar[SoundProductionType]
    PLUCKED: _ClassVar[SoundProductionType]
    BOWED: _ClassVar[SoundProductionType]
    STRUCK_BY_BP: _ClassVar[SoundProductionType]
    STRUCK: _ClassVar[SoundProductionType]
    VIBRATE_BP_AGAINST_OPENING: _ClassVar[SoundProductionType]
    BLOW_AGAINST_FIPPLE: _ClassVar[SoundProductionType]
    BLOW_OVER_OPENING_SIDE: _ClassVar[SoundProductionType]
    BLOW_OVER_OPENING_END: _ClassVar[SoundProductionType]
    BLOW_OVER_SINGLE_REED: _ClassVar[SoundProductionType]
    BLOW_OVER_DOUBLE_REED: _ClassVar[SoundProductionType]
    BLOW_OVER_FREE_REED: _ClassVar[SoundProductionType]
    STRUCK_TOGETHER: _ClassVar[SoundProductionType]
    SHAKEN: _ClassVar[SoundProductionType]
    SCRAPED: _ClassVar[SoundProductionType]
    FRICTION: _ClassVar[SoundProductionType]
    RESONATOR: _ClassVar[SoundProductionType]
    BAG_OVER_REED: _ClassVar[SoundProductionType]
    AIR_OVER_REED: _ClassVar[SoundProductionType]
    AIR_OVER_FREE_REED: _ClassVar[SoundProductionType]
    AIR_AGAINST_FIPPLE: _ClassVar[SoundProductionType]

class TuningType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PEGS: _ClassVar[TuningType]
    ADJUSTABLE_BRIDGES: _ClassVar[TuningType]
    CROOKS: _ClassVar[TuningType]
    TIGHTENING: _ClassVar[TuningType]
    LEVERS: _ClassVar[TuningType]
MEMBRANE_POSITION: PitchChoiceType
SUBPART_CHOICE: PitchChoiceType
KEYBOARD: PitchChoiceType
STOPPING_FRET: PitchChoiceType
STOPPING_AGAINST_BODY: PitchChoiceType
STOPPING_HOLE: PitchChoiceType
STOPPING_HOLE_KEY: PitchChoiceType
SLIDE: PitchChoiceType
HARMONIC_SERIES: PitchChoiceType
VALVE_ROUTES_AIR: PitchChoiceType
BP_IN_BELL: PitchChoiceType
FOOT_PEDALS: PitchChoiceType
PLUCKED_BY_BP: SoundProductionType
PLUCKED: SoundProductionType
BOWED: SoundProductionType
STRUCK_BY_BP: SoundProductionType
STRUCK: SoundProductionType
VIBRATE_BP_AGAINST_OPENING: SoundProductionType
BLOW_AGAINST_FIPPLE: SoundProductionType
BLOW_OVER_OPENING_SIDE: SoundProductionType
BLOW_OVER_OPENING_END: SoundProductionType
BLOW_OVER_SINGLE_REED: SoundProductionType
BLOW_OVER_DOUBLE_REED: SoundProductionType
BLOW_OVER_FREE_REED: SoundProductionType
STRUCK_TOGETHER: SoundProductionType
SHAKEN: SoundProductionType
SCRAPED: SoundProductionType
FRICTION: SoundProductionType
RESONATOR: SoundProductionType
BAG_OVER_REED: SoundProductionType
AIR_OVER_REED: SoundProductionType
AIR_OVER_FREE_REED: SoundProductionType
AIR_AGAINST_FIPPLE: SoundProductionType
PEGS: TuningType
ADJUSTABLE_BRIDGES: TuningType
CROOKS: TuningType
TIGHTENING: TuningType
LEVERS: TuningType

class InstrumentFlags(_message.Message):
    __slots__ = ("indefinite_pitch", "placed_as_building", "metal_mat", "stone_mat", "wood_mat", "glass_mat", "ceramic_mat", "shell_mat", "bone_mat")
    INDEFINITE_PITCH_FIELD_NUMBER: _ClassVar[int]
    PLACED_AS_BUILDING_FIELD_NUMBER: _ClassVar[int]
    METAL_MAT_FIELD_NUMBER: _ClassVar[int]
    STONE_MAT_FIELD_NUMBER: _ClassVar[int]
    WOOD_MAT_FIELD_NUMBER: _ClassVar[int]
    GLASS_MAT_FIELD_NUMBER: _ClassVar[int]
    CERAMIC_MAT_FIELD_NUMBER: _ClassVar[int]
    SHELL_MAT_FIELD_NUMBER: _ClassVar[int]
    BONE_MAT_FIELD_NUMBER: _ClassVar[int]
    indefinite_pitch: bool
    placed_as_building: bool
    metal_mat: bool
    stone_mat: bool
    wood_mat: bool
    glass_mat: bool
    ceramic_mat: bool
    shell_mat: bool
    bone_mat: bool
    def __init__(self, indefinite_pitch: _Optional[bool] = ..., placed_as_building: _Optional[bool] = ..., metal_mat: _Optional[bool] = ..., stone_mat: _Optional[bool] = ..., wood_mat: _Optional[bool] = ..., glass_mat: _Optional[bool] = ..., ceramic_mat: _Optional[bool] = ..., shell_mat: _Optional[bool] = ..., bone_mat: _Optional[bool] = ...) -> None: ...

class InstrumentPiece(_message.Message):
    __slots__ = ("type", "id", "name", "name_plural")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    NAME_PLURAL_FIELD_NUMBER: _ClassVar[int]
    type: str
    id: str
    name: str
    name_plural: str
    def __init__(self, type: _Optional[str] = ..., id: _Optional[str] = ..., name: _Optional[str] = ..., name_plural: _Optional[str] = ...) -> None: ...

class InstrumentRegister(_message.Message):
    __slots__ = ("pitch_range_min", "pitch_range_max")
    PITCH_RANGE_MIN_FIELD_NUMBER: _ClassVar[int]
    PITCH_RANGE_MAX_FIELD_NUMBER: _ClassVar[int]
    pitch_range_min: int
    pitch_range_max: int
    def __init__(self, pitch_range_min: _Optional[int] = ..., pitch_range_max: _Optional[int] = ...) -> None: ...

class InstrumentDef(_message.Message):
    __slots__ = ("flags", "size", "value", "material_size", "pieces", "pitch_range_min", "pitch_range_max", "volume_mb_min", "volume_mb_max", "sound_production", "sound_production_parm1", "sound_production_parm2", "pitch_choice", "pitch_choice_parm1", "pitch_choice_parm2", "tuning", "tuning_parm", "registers", "description")
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_SIZE_FIELD_NUMBER: _ClassVar[int]
    PIECES_FIELD_NUMBER: _ClassVar[int]
    PITCH_RANGE_MIN_FIELD_NUMBER: _ClassVar[int]
    PITCH_RANGE_MAX_FIELD_NUMBER: _ClassVar[int]
    VOLUME_MB_MIN_FIELD_NUMBER: _ClassVar[int]
    VOLUME_MB_MAX_FIELD_NUMBER: _ClassVar[int]
    SOUND_PRODUCTION_FIELD_NUMBER: _ClassVar[int]
    SOUND_PRODUCTION_PARM1_FIELD_NUMBER: _ClassVar[int]
    SOUND_PRODUCTION_PARM2_FIELD_NUMBER: _ClassVar[int]
    PITCH_CHOICE_FIELD_NUMBER: _ClassVar[int]
    PITCH_CHOICE_PARM1_FIELD_NUMBER: _ClassVar[int]
    PITCH_CHOICE_PARM2_FIELD_NUMBER: _ClassVar[int]
    TUNING_FIELD_NUMBER: _ClassVar[int]
    TUNING_PARM_FIELD_NUMBER: _ClassVar[int]
    REGISTERS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    flags: InstrumentFlags
    size: int
    value: int
    material_size: int
    pieces: _containers.RepeatedCompositeFieldContainer[InstrumentPiece]
    pitch_range_min: int
    pitch_range_max: int
    volume_mb_min: int
    volume_mb_max: int
    sound_production: _containers.RepeatedScalarFieldContainer[SoundProductionType]
    sound_production_parm1: _containers.RepeatedScalarFieldContainer[str]
    sound_production_parm2: _containers.RepeatedScalarFieldContainer[str]
    pitch_choice: _containers.RepeatedScalarFieldContainer[PitchChoiceType]
    pitch_choice_parm1: _containers.RepeatedScalarFieldContainer[str]
    pitch_choice_parm2: _containers.RepeatedScalarFieldContainer[str]
    tuning: _containers.RepeatedScalarFieldContainer[TuningType]
    tuning_parm: _containers.RepeatedScalarFieldContainer[str]
    registers: _containers.RepeatedCompositeFieldContainer[InstrumentRegister]
    description: str
    def __init__(self, flags: _Optional[_Union[InstrumentFlags, _Mapping]] = ..., size: _Optional[int] = ..., value: _Optional[int] = ..., material_size: _Optional[int] = ..., pieces: _Optional[_Iterable[_Union[InstrumentPiece, _Mapping]]] = ..., pitch_range_min: _Optional[int] = ..., pitch_range_max: _Optional[int] = ..., volume_mb_min: _Optional[int] = ..., volume_mb_max: _Optional[int] = ..., sound_production: _Optional[_Iterable[_Union[SoundProductionType, str]]] = ..., sound_production_parm1: _Optional[_Iterable[str]] = ..., sound_production_parm2: _Optional[_Iterable[str]] = ..., pitch_choice: _Optional[_Iterable[_Union[PitchChoiceType, str]]] = ..., pitch_choice_parm1: _Optional[_Iterable[str]] = ..., pitch_choice_parm2: _Optional[_Iterable[str]] = ..., tuning: _Optional[_Iterable[_Union[TuningType, str]]] = ..., tuning_parm: _Optional[_Iterable[str]] = ..., registers: _Optional[_Iterable[_Union[InstrumentRegister, _Mapping]]] = ..., description: _Optional[str] = ...) -> None: ...
