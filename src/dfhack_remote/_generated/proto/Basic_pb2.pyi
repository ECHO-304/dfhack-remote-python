from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EnumItemName(_message.Message):
    __slots__ = ("value", "name", "bit_size")
    VALUE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BIT_SIZE_FIELD_NUMBER: _ClassVar[int]
    value: int
    name: str
    bit_size: int
    def __init__(self, value: _Optional[int] = ..., name: _Optional[str] = ..., bit_size: _Optional[int] = ...) -> None: ...

class BasicMaterialId(_message.Message):
    __slots__ = ("type", "index")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    type: int
    index: int
    def __init__(self, type: _Optional[int] = ..., index: _Optional[int] = ...) -> None: ...

class BasicMaterialInfo(_message.Message):
    __slots__ = ("type", "index", "token", "flags", "subtype", "creature_id", "plant_id", "histfig_id", "name_prefix", "state_color", "state_name", "state_adj", "reaction_class", "reaction_product", "inorganic_flags")
    class Product(_message.Message):
        __slots__ = ("id", "type", "index")
        ID_FIELD_NUMBER: _ClassVar[int]
        TYPE_FIELD_NUMBER: _ClassVar[int]
        INDEX_FIELD_NUMBER: _ClassVar[int]
        id: str
        type: int
        index: int
        def __init__(self, id: _Optional[str] = ..., type: _Optional[int] = ..., index: _Optional[int] = ...) -> None: ...
    TYPE_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    SUBTYPE_FIELD_NUMBER: _ClassVar[int]
    CREATURE_ID_FIELD_NUMBER: _ClassVar[int]
    PLANT_ID_FIELD_NUMBER: _ClassVar[int]
    HISTFIG_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_PREFIX_FIELD_NUMBER: _ClassVar[int]
    STATE_COLOR_FIELD_NUMBER: _ClassVar[int]
    STATE_NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_ADJ_FIELD_NUMBER: _ClassVar[int]
    REACTION_CLASS_FIELD_NUMBER: _ClassVar[int]
    REACTION_PRODUCT_FIELD_NUMBER: _ClassVar[int]
    INORGANIC_FLAGS_FIELD_NUMBER: _ClassVar[int]
    type: int
    index: int
    token: str
    flags: _containers.RepeatedScalarFieldContainer[int]
    subtype: int
    creature_id: int
    plant_id: int
    histfig_id: int
    name_prefix: str
    state_color: _containers.RepeatedScalarFieldContainer[int]
    state_name: _containers.RepeatedScalarFieldContainer[str]
    state_adj: _containers.RepeatedScalarFieldContainer[str]
    reaction_class: _containers.RepeatedScalarFieldContainer[str]
    reaction_product: _containers.RepeatedCompositeFieldContainer[BasicMaterialInfo.Product]
    inorganic_flags: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, type: _Optional[int] = ..., index: _Optional[int] = ..., token: _Optional[str] = ..., flags: _Optional[_Iterable[int]] = ..., subtype: _Optional[int] = ..., creature_id: _Optional[int] = ..., plant_id: _Optional[int] = ..., histfig_id: _Optional[int] = ..., name_prefix: _Optional[str] = ..., state_color: _Optional[_Iterable[int]] = ..., state_name: _Optional[_Iterable[str]] = ..., state_adj: _Optional[_Iterable[str]] = ..., reaction_class: _Optional[_Iterable[str]] = ..., reaction_product: _Optional[_Iterable[_Union[BasicMaterialInfo.Product, _Mapping]]] = ..., inorganic_flags: _Optional[_Iterable[int]] = ...) -> None: ...

class BasicMaterialInfoMask(_message.Message):
    __slots__ = ("states", "temperature", "flags", "reaction")
    class StateType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        Solid: _ClassVar[BasicMaterialInfoMask.StateType]
        Liquid: _ClassVar[BasicMaterialInfoMask.StateType]
        Gas: _ClassVar[BasicMaterialInfoMask.StateType]
        Powder: _ClassVar[BasicMaterialInfoMask.StateType]
        Paste: _ClassVar[BasicMaterialInfoMask.StateType]
        Pressed: _ClassVar[BasicMaterialInfoMask.StateType]
    Solid: BasicMaterialInfoMask.StateType
    Liquid: BasicMaterialInfoMask.StateType
    Gas: BasicMaterialInfoMask.StateType
    Powder: BasicMaterialInfoMask.StateType
    Paste: BasicMaterialInfoMask.StateType
    Pressed: BasicMaterialInfoMask.StateType
    STATES_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    REACTION_FIELD_NUMBER: _ClassVar[int]
    states: _containers.RepeatedScalarFieldContainer[BasicMaterialInfoMask.StateType]
    temperature: int
    flags: bool
    reaction: bool
    def __init__(self, states: _Optional[_Iterable[_Union[BasicMaterialInfoMask.StateType, str]]] = ..., temperature: _Optional[int] = ..., flags: _Optional[bool] = ..., reaction: _Optional[bool] = ...) -> None: ...

class JobSkillAttr(_message.Message):
    __slots__ = ("id", "key", "caption", "caption_noun", "profession", "labor", "type")
    ID_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    CAPTION_NOUN_FIELD_NUMBER: _ClassVar[int]
    PROFESSION_FIELD_NUMBER: _ClassVar[int]
    LABOR_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    id: int
    key: str
    caption: str
    caption_noun: str
    profession: int
    labor: int
    type: str
    def __init__(self, id: _Optional[int] = ..., key: _Optional[str] = ..., caption: _Optional[str] = ..., caption_noun: _Optional[str] = ..., profession: _Optional[int] = ..., labor: _Optional[int] = ..., type: _Optional[str] = ...) -> None: ...

class ProfessionAttr(_message.Message):
    __slots__ = ("id", "key", "caption", "military", "can_assign_labor", "parent")
    ID_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    MILITARY_FIELD_NUMBER: _ClassVar[int]
    CAN_ASSIGN_LABOR_FIELD_NUMBER: _ClassVar[int]
    PARENT_FIELD_NUMBER: _ClassVar[int]
    id: int
    key: str
    caption: str
    military: bool
    can_assign_labor: bool
    parent: int
    def __init__(self, id: _Optional[int] = ..., key: _Optional[str] = ..., caption: _Optional[str] = ..., military: _Optional[bool] = ..., can_assign_labor: _Optional[bool] = ..., parent: _Optional[int] = ...) -> None: ...

class UnitLaborAttr(_message.Message):
    __slots__ = ("id", "key", "caption")
    ID_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    id: int
    key: str
    caption: str
    def __init__(self, id: _Optional[int] = ..., key: _Optional[str] = ..., caption: _Optional[str] = ...) -> None: ...

class NameInfo(_message.Message):
    __slots__ = ("first_name", "nickname", "language_id", "last_name", "english_name")
    FIRST_NAME_FIELD_NUMBER: _ClassVar[int]
    NICKNAME_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_NAME_FIELD_NUMBER: _ClassVar[int]
    ENGLISH_NAME_FIELD_NUMBER: _ClassVar[int]
    first_name: str
    nickname: str
    language_id: int
    last_name: str
    english_name: str
    def __init__(self, first_name: _Optional[str] = ..., nickname: _Optional[str] = ..., language_id: _Optional[int] = ..., last_name: _Optional[str] = ..., english_name: _Optional[str] = ...) -> None: ...

class NameTriple(_message.Message):
    __slots__ = ("normal", "plural", "adjective")
    NORMAL_FIELD_NUMBER: _ClassVar[int]
    PLURAL_FIELD_NUMBER: _ClassVar[int]
    ADJECTIVE_FIELD_NUMBER: _ClassVar[int]
    normal: str
    plural: str
    adjective: str
    def __init__(self, normal: _Optional[str] = ..., plural: _Optional[str] = ..., adjective: _Optional[str] = ...) -> None: ...

class UnitCurseInfo(_message.Message):
    __slots__ = ("add_tags1", "rem_tags1", "add_tags2", "rem_tags2", "name")
    ADD_TAGS1_FIELD_NUMBER: _ClassVar[int]
    REM_TAGS1_FIELD_NUMBER: _ClassVar[int]
    ADD_TAGS2_FIELD_NUMBER: _ClassVar[int]
    REM_TAGS2_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    add_tags1: int
    rem_tags1: int
    add_tags2: int
    rem_tags2: int
    name: NameTriple
    def __init__(self, add_tags1: _Optional[int] = ..., rem_tags1: _Optional[int] = ..., add_tags2: _Optional[int] = ..., rem_tags2: _Optional[int] = ..., name: _Optional[_Union[NameTriple, _Mapping]] = ...) -> None: ...

class SkillInfo(_message.Message):
    __slots__ = ("id", "level", "experience")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    EXPERIENCE_FIELD_NUMBER: _ClassVar[int]
    id: int
    level: int
    experience: int
    def __init__(self, id: _Optional[int] = ..., level: _Optional[int] = ..., experience: _Optional[int] = ...) -> None: ...

class UnitMiscTrait(_message.Message):
    __slots__ = ("id", "value")
    ID_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    id: int
    value: int
    def __init__(self, id: _Optional[int] = ..., value: _Optional[int] = ...) -> None: ...

class BasicUnitInfo(_message.Message):
    __slots__ = ("unit_id", "pos_x", "pos_y", "pos_z", "name", "flags1", "flags2", "flags3", "race", "caste", "gender", "civ_id", "histfig_id", "death_id", "death_flags", "squad_id", "squad_position", "profession", "custom_profession", "labors", "skills", "misc_traits", "curse", "burrows")
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    POS_X_FIELD_NUMBER: _ClassVar[int]
    POS_Y_FIELD_NUMBER: _ClassVar[int]
    POS_Z_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FLAGS1_FIELD_NUMBER: _ClassVar[int]
    FLAGS2_FIELD_NUMBER: _ClassVar[int]
    FLAGS3_FIELD_NUMBER: _ClassVar[int]
    RACE_FIELD_NUMBER: _ClassVar[int]
    CASTE_FIELD_NUMBER: _ClassVar[int]
    GENDER_FIELD_NUMBER: _ClassVar[int]
    CIV_ID_FIELD_NUMBER: _ClassVar[int]
    HISTFIG_ID_FIELD_NUMBER: _ClassVar[int]
    DEATH_ID_FIELD_NUMBER: _ClassVar[int]
    DEATH_FLAGS_FIELD_NUMBER: _ClassVar[int]
    SQUAD_ID_FIELD_NUMBER: _ClassVar[int]
    SQUAD_POSITION_FIELD_NUMBER: _ClassVar[int]
    PROFESSION_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_PROFESSION_FIELD_NUMBER: _ClassVar[int]
    LABORS_FIELD_NUMBER: _ClassVar[int]
    SKILLS_FIELD_NUMBER: _ClassVar[int]
    MISC_TRAITS_FIELD_NUMBER: _ClassVar[int]
    CURSE_FIELD_NUMBER: _ClassVar[int]
    BURROWS_FIELD_NUMBER: _ClassVar[int]
    unit_id: int
    pos_x: int
    pos_y: int
    pos_z: int
    name: NameInfo
    flags1: int
    flags2: int
    flags3: int
    race: int
    caste: int
    gender: int
    civ_id: int
    histfig_id: int
    death_id: int
    death_flags: int
    squad_id: int
    squad_position: int
    profession: int
    custom_profession: str
    labors: _containers.RepeatedScalarFieldContainer[int]
    skills: _containers.RepeatedCompositeFieldContainer[SkillInfo]
    misc_traits: _containers.RepeatedCompositeFieldContainer[UnitMiscTrait]
    curse: UnitCurseInfo
    burrows: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, unit_id: _Optional[int] = ..., pos_x: _Optional[int] = ..., pos_y: _Optional[int] = ..., pos_z: _Optional[int] = ..., name: _Optional[_Union[NameInfo, _Mapping]] = ..., flags1: _Optional[int] = ..., flags2: _Optional[int] = ..., flags3: _Optional[int] = ..., race: _Optional[int] = ..., caste: _Optional[int] = ..., gender: _Optional[int] = ..., civ_id: _Optional[int] = ..., histfig_id: _Optional[int] = ..., death_id: _Optional[int] = ..., death_flags: _Optional[int] = ..., squad_id: _Optional[int] = ..., squad_position: _Optional[int] = ..., profession: _Optional[int] = ..., custom_profession: _Optional[str] = ..., labors: _Optional[_Iterable[int]] = ..., skills: _Optional[_Iterable[_Union[SkillInfo, _Mapping]]] = ..., misc_traits: _Optional[_Iterable[_Union[UnitMiscTrait, _Mapping]]] = ..., curse: _Optional[_Union[UnitCurseInfo, _Mapping]] = ..., burrows: _Optional[_Iterable[int]] = ...) -> None: ...

class BasicUnitInfoMask(_message.Message):
    __slots__ = ("labors", "skills", "profession", "misc_traits")
    LABORS_FIELD_NUMBER: _ClassVar[int]
    SKILLS_FIELD_NUMBER: _ClassVar[int]
    PROFESSION_FIELD_NUMBER: _ClassVar[int]
    MISC_TRAITS_FIELD_NUMBER: _ClassVar[int]
    labors: bool
    skills: bool
    profession: bool
    misc_traits: bool
    def __init__(self, labors: _Optional[bool] = ..., skills: _Optional[bool] = ..., profession: _Optional[bool] = ..., misc_traits: _Optional[bool] = ...) -> None: ...

class BasicSquadInfo(_message.Message):
    __slots__ = ("squad_id", "name", "alias", "members")
    SQUAD_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ALIAS_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    squad_id: int
    name: NameInfo
    alias: str
    members: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, squad_id: _Optional[int] = ..., name: _Optional[_Union[NameInfo, _Mapping]] = ..., alias: _Optional[str] = ..., members: _Optional[_Iterable[int]] = ...) -> None: ...

class UnitLaborState(_message.Message):
    __slots__ = ("unit_id", "labor", "value")
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    LABOR_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    unit_id: int
    labor: int
    value: bool
    def __init__(self, unit_id: _Optional[int] = ..., labor: _Optional[int] = ..., value: _Optional[bool] = ...) -> None: ...
