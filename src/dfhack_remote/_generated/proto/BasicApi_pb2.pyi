from . import Basic_pb2 as _Basic_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GetWorldInfoOut(_message.Message):
    __slots__ = ("mode", "save_dir", "world_name", "civ_id", "site_id", "group_id", "race_id", "player_unit_id", "player_histfig_id", "companion_histfig_ids")
    class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MODE_DWARF: _ClassVar[GetWorldInfoOut.Mode]
        MODE_ADVENTURE: _ClassVar[GetWorldInfoOut.Mode]
        MODE_LEGENDS: _ClassVar[GetWorldInfoOut.Mode]
    MODE_DWARF: GetWorldInfoOut.Mode
    MODE_ADVENTURE: GetWorldInfoOut.Mode
    MODE_LEGENDS: GetWorldInfoOut.Mode
    MODE_FIELD_NUMBER: _ClassVar[int]
    SAVE_DIR_FIELD_NUMBER: _ClassVar[int]
    WORLD_NAME_FIELD_NUMBER: _ClassVar[int]
    CIV_ID_FIELD_NUMBER: _ClassVar[int]
    SITE_ID_FIELD_NUMBER: _ClassVar[int]
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    RACE_ID_FIELD_NUMBER: _ClassVar[int]
    PLAYER_UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    PLAYER_HISTFIG_ID_FIELD_NUMBER: _ClassVar[int]
    COMPANION_HISTFIG_IDS_FIELD_NUMBER: _ClassVar[int]
    mode: GetWorldInfoOut.Mode
    save_dir: str
    world_name: _Basic_pb2.NameInfo
    civ_id: int
    site_id: int
    group_id: int
    race_id: int
    player_unit_id: int
    player_histfig_id: int
    companion_histfig_ids: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, mode: _Optional[_Union[GetWorldInfoOut.Mode, str]] = ..., save_dir: _Optional[str] = ..., world_name: _Optional[_Union[_Basic_pb2.NameInfo, _Mapping]] = ..., civ_id: _Optional[int] = ..., site_id: _Optional[int] = ..., group_id: _Optional[int] = ..., race_id: _Optional[int] = ..., player_unit_id: _Optional[int] = ..., player_histfig_id: _Optional[int] = ..., companion_histfig_ids: _Optional[_Iterable[int]] = ...) -> None: ...

class ListEnumsOut(_message.Message):
    __slots__ = ("material_flags", "inorganic_flags", "unit_flags1", "unit_flags2", "unit_flags3", "unit_labor", "job_skill", "cie_add_tag_mask1", "cie_add_tag_mask2", "death_info_flags", "profession")
    MATERIAL_FLAGS_FIELD_NUMBER: _ClassVar[int]
    INORGANIC_FLAGS_FIELD_NUMBER: _ClassVar[int]
    UNIT_FLAGS1_FIELD_NUMBER: _ClassVar[int]
    UNIT_FLAGS2_FIELD_NUMBER: _ClassVar[int]
    UNIT_FLAGS3_FIELD_NUMBER: _ClassVar[int]
    UNIT_LABOR_FIELD_NUMBER: _ClassVar[int]
    JOB_SKILL_FIELD_NUMBER: _ClassVar[int]
    CIE_ADD_TAG_MASK1_FIELD_NUMBER: _ClassVar[int]
    CIE_ADD_TAG_MASK2_FIELD_NUMBER: _ClassVar[int]
    DEATH_INFO_FLAGS_FIELD_NUMBER: _ClassVar[int]
    PROFESSION_FIELD_NUMBER: _ClassVar[int]
    material_flags: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    inorganic_flags: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    unit_flags1: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    unit_flags2: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    unit_flags3: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    unit_labor: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    job_skill: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    cie_add_tag_mask1: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    cie_add_tag_mask2: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    death_info_flags: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    profession: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.EnumItemName]
    def __init__(self, material_flags: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., inorganic_flags: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., unit_flags1: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., unit_flags2: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., unit_flags3: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., unit_labor: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., job_skill: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., cie_add_tag_mask1: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., cie_add_tag_mask2: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., death_info_flags: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ..., profession: _Optional[_Iterable[_Union[_Basic_pb2.EnumItemName, _Mapping]]] = ...) -> None: ...

class ListJobSkillsOut(_message.Message):
    __slots__ = ("skill", "profession", "labor")
    SKILL_FIELD_NUMBER: _ClassVar[int]
    PROFESSION_FIELD_NUMBER: _ClassVar[int]
    LABOR_FIELD_NUMBER: _ClassVar[int]
    skill: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.JobSkillAttr]
    profession: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.ProfessionAttr]
    labor: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.UnitLaborAttr]
    def __init__(self, skill: _Optional[_Iterable[_Union[_Basic_pb2.JobSkillAttr, _Mapping]]] = ..., profession: _Optional[_Iterable[_Union[_Basic_pb2.ProfessionAttr, _Mapping]]] = ..., labor: _Optional[_Iterable[_Union[_Basic_pb2.UnitLaborAttr, _Mapping]]] = ...) -> None: ...

class ListMaterialsIn(_message.Message):
    __slots__ = ("mask", "id_list", "builtin", "inorganic", "creatures", "plants")
    MASK_FIELD_NUMBER: _ClassVar[int]
    ID_LIST_FIELD_NUMBER: _ClassVar[int]
    BUILTIN_FIELD_NUMBER: _ClassVar[int]
    INORGANIC_FIELD_NUMBER: _ClassVar[int]
    CREATURES_FIELD_NUMBER: _ClassVar[int]
    PLANTS_FIELD_NUMBER: _ClassVar[int]
    mask: _Basic_pb2.BasicMaterialInfoMask
    id_list: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.BasicMaterialId]
    builtin: bool
    inorganic: bool
    creatures: bool
    plants: bool
    def __init__(self, mask: _Optional[_Union[_Basic_pb2.BasicMaterialInfoMask, _Mapping]] = ..., id_list: _Optional[_Iterable[_Union[_Basic_pb2.BasicMaterialId, _Mapping]]] = ..., builtin: _Optional[bool] = ..., inorganic: _Optional[bool] = ..., creatures: _Optional[bool] = ..., plants: _Optional[bool] = ...) -> None: ...

class ListMaterialsOut(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.BasicMaterialInfo]
    def __init__(self, value: _Optional[_Iterable[_Union[_Basic_pb2.BasicMaterialInfo, _Mapping]]] = ...) -> None: ...

class ListUnitsIn(_message.Message):
    __slots__ = ("mask", "id_list", "scan_all", "race", "civ_id", "dead", "alive", "sane")
    MASK_FIELD_NUMBER: _ClassVar[int]
    ID_LIST_FIELD_NUMBER: _ClassVar[int]
    SCAN_ALL_FIELD_NUMBER: _ClassVar[int]
    RACE_FIELD_NUMBER: _ClassVar[int]
    CIV_ID_FIELD_NUMBER: _ClassVar[int]
    DEAD_FIELD_NUMBER: _ClassVar[int]
    ALIVE_FIELD_NUMBER: _ClassVar[int]
    SANE_FIELD_NUMBER: _ClassVar[int]
    mask: _Basic_pb2.BasicUnitInfoMask
    id_list: _containers.RepeatedScalarFieldContainer[int]
    scan_all: bool
    race: int
    civ_id: int
    dead: bool
    alive: bool
    sane: bool
    def __init__(self, mask: _Optional[_Union[_Basic_pb2.BasicUnitInfoMask, _Mapping]] = ..., id_list: _Optional[_Iterable[int]] = ..., scan_all: _Optional[bool] = ..., race: _Optional[int] = ..., civ_id: _Optional[int] = ..., dead: _Optional[bool] = ..., alive: _Optional[bool] = ..., sane: _Optional[bool] = ...) -> None: ...

class ListUnitsOut(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.BasicUnitInfo]
    def __init__(self, value: _Optional[_Iterable[_Union[_Basic_pb2.BasicUnitInfo, _Mapping]]] = ...) -> None: ...

class ListSquadsIn(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListSquadsOut(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.BasicSquadInfo]
    def __init__(self, value: _Optional[_Iterable[_Union[_Basic_pb2.BasicSquadInfo, _Mapping]]] = ...) -> None: ...

class SetUnitLaborsIn(_message.Message):
    __slots__ = ("change",)
    CHANGE_FIELD_NUMBER: _ClassVar[int]
    change: _containers.RepeatedCompositeFieldContainer[_Basic_pb2.UnitLaborState]
    def __init__(self, change: _Optional[_Iterable[_Union[_Basic_pb2.UnitLaborState, _Mapping]]] = ...) -> None: ...
