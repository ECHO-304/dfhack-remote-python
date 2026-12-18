from . import ItemdefInstrument_pb2 as _ItemdefInstrument_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TiletypeShape(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NO_SHAPE: _ClassVar[TiletypeShape]
    EMPTY: _ClassVar[TiletypeShape]
    FLOOR: _ClassVar[TiletypeShape]
    BOULDER: _ClassVar[TiletypeShape]
    PEBBLES: _ClassVar[TiletypeShape]
    WALL: _ClassVar[TiletypeShape]
    FORTIFICATION: _ClassVar[TiletypeShape]
    STAIR_UP: _ClassVar[TiletypeShape]
    STAIR_DOWN: _ClassVar[TiletypeShape]
    STAIR_UPDOWN: _ClassVar[TiletypeShape]
    RAMP: _ClassVar[TiletypeShape]
    RAMP_TOP: _ClassVar[TiletypeShape]
    BROOK_BED: _ClassVar[TiletypeShape]
    BROOK_TOP: _ClassVar[TiletypeShape]
    TREE_SHAPE: _ClassVar[TiletypeShape]
    SAPLING: _ClassVar[TiletypeShape]
    SHRUB: _ClassVar[TiletypeShape]
    ENDLESS_PIT: _ClassVar[TiletypeShape]
    BRANCH: _ClassVar[TiletypeShape]
    TRUNK_BRANCH: _ClassVar[TiletypeShape]
    TWIG: _ClassVar[TiletypeShape]

class TiletypeSpecial(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NO_SPECIAL: _ClassVar[TiletypeSpecial]
    NORMAL: _ClassVar[TiletypeSpecial]
    RIVER_SOURCE: _ClassVar[TiletypeSpecial]
    WATERFALL: _ClassVar[TiletypeSpecial]
    SMOOTH: _ClassVar[TiletypeSpecial]
    FURROWED: _ClassVar[TiletypeSpecial]
    WET: _ClassVar[TiletypeSpecial]
    DEAD: _ClassVar[TiletypeSpecial]
    WORN_1: _ClassVar[TiletypeSpecial]
    WORN_2: _ClassVar[TiletypeSpecial]
    WORN_3: _ClassVar[TiletypeSpecial]
    TRACK: _ClassVar[TiletypeSpecial]
    SMOOTH_DEAD: _ClassVar[TiletypeSpecial]

class TiletypeMaterial(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NO_MATERIAL: _ClassVar[TiletypeMaterial]
    AIR: _ClassVar[TiletypeMaterial]
    SOIL: _ClassVar[TiletypeMaterial]
    STONE: _ClassVar[TiletypeMaterial]
    FEATURE: _ClassVar[TiletypeMaterial]
    LAVA_STONE: _ClassVar[TiletypeMaterial]
    MINERAL: _ClassVar[TiletypeMaterial]
    FROZEN_LIQUID: _ClassVar[TiletypeMaterial]
    CONSTRUCTION: _ClassVar[TiletypeMaterial]
    GRASS_LIGHT: _ClassVar[TiletypeMaterial]
    GRASS_DARK: _ClassVar[TiletypeMaterial]
    GRASS_DRY: _ClassVar[TiletypeMaterial]
    GRASS_DEAD: _ClassVar[TiletypeMaterial]
    PLANT: _ClassVar[TiletypeMaterial]
    HFS: _ClassVar[TiletypeMaterial]
    CAMPFIRE: _ClassVar[TiletypeMaterial]
    FIRE: _ClassVar[TiletypeMaterial]
    ASHES: _ClassVar[TiletypeMaterial]
    MAGMA: _ClassVar[TiletypeMaterial]
    DRIFTWOOD: _ClassVar[TiletypeMaterial]
    POOL: _ClassVar[TiletypeMaterial]
    BROOK: _ClassVar[TiletypeMaterial]
    RIVER: _ClassVar[TiletypeMaterial]
    ROOT: _ClassVar[TiletypeMaterial]
    TREE_MATERIAL: _ClassVar[TiletypeMaterial]
    MUSHROOM: _ClassVar[TiletypeMaterial]
    UNDERWORLD_GATE: _ClassVar[TiletypeMaterial]

class TiletypeVariant(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NO_VARIANT: _ClassVar[TiletypeVariant]
    VAR_1: _ClassVar[TiletypeVariant]
    VAR_2: _ClassVar[TiletypeVariant]
    VAR_3: _ClassVar[TiletypeVariant]
    VAR_4: _ClassVar[TiletypeVariant]

class WorldPoles(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NO_POLES: _ClassVar[WorldPoles]
    NORTH_POLE: _ClassVar[WorldPoles]
    SOUTH_POLE: _ClassVar[WorldPoles]
    BOTH_POLES: _ClassVar[WorldPoles]

class BuildingDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NORTH: _ClassVar[BuildingDirection]
    EAST: _ClassVar[BuildingDirection]
    SOUTH: _ClassVar[BuildingDirection]
    WEST: _ClassVar[BuildingDirection]
    NORTHEAST: _ClassVar[BuildingDirection]
    SOUTHEAST: _ClassVar[BuildingDirection]
    SOUTHWEST: _ClassVar[BuildingDirection]
    NORTHWEST: _ClassVar[BuildingDirection]
    NONE: _ClassVar[BuildingDirection]

class TileDigDesignation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NO_DIG: _ClassVar[TileDigDesignation]
    DEFAULT_DIG: _ClassVar[TileDigDesignation]
    UP_DOWN_STAIR_DIG: _ClassVar[TileDigDesignation]
    CHANNEL_DIG: _ClassVar[TileDigDesignation]
    RAMP_DIG: _ClassVar[TileDigDesignation]
    DOWN_STAIR_DIG: _ClassVar[TileDigDesignation]
    UP_STAIR_DIG: _ClassVar[TileDigDesignation]

class HairStyle(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKEMPT: _ClassVar[HairStyle]
    NEATLY_COMBED: _ClassVar[HairStyle]
    BRAIDED: _ClassVar[HairStyle]
    DOUBLE_BRAID: _ClassVar[HairStyle]
    PONY_TAILS: _ClassVar[HairStyle]
    CLEAN_SHAVEN: _ClassVar[HairStyle]

class InventoryMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Hauled: _ClassVar[InventoryMode]
    Weapon: _ClassVar[InventoryMode]
    Worn: _ClassVar[InventoryMode]
    Piercing: _ClassVar[InventoryMode]
    Flask: _ClassVar[InventoryMode]
    WrappedAround: _ClassVar[InventoryMode]
    StuckIn: _ClassVar[InventoryMode]
    InMouth: _ClassVar[InventoryMode]
    Pet: _ClassVar[InventoryMode]
    SewnInto: _ClassVar[InventoryMode]
    Strapped: _ClassVar[InventoryMode]

class ArmorLayer(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LAYER_UNDER: _ClassVar[ArmorLayer]
    LAYER_OVER: _ClassVar[ArmorLayer]
    LAYER_ARMOR: _ClassVar[ArmorLayer]
    LAYER_COVER: _ClassVar[ArmorLayer]

class MatterState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Solid: _ClassVar[MatterState]
    Liquid: _ClassVar[MatterState]
    Gas: _ClassVar[MatterState]
    Powder: _ClassVar[MatterState]
    Paste: _ClassVar[MatterState]
    Pressed: _ClassVar[MatterState]

class FrontType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FRONT_NONE: _ClassVar[FrontType]
    FRONT_WARM: _ClassVar[FrontType]
    FRONT_COLD: _ClassVar[FrontType]
    FRONT_OCCLUDED: _ClassVar[FrontType]

class CumulusType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CUMULUS_NONE: _ClassVar[CumulusType]
    CUMULUS_MEDIUM: _ClassVar[CumulusType]
    CUMULUS_MULTI: _ClassVar[CumulusType]
    CUMULUS_NIMBUS: _ClassVar[CumulusType]

class StratusType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STRATUS_NONE: _ClassVar[StratusType]
    STRATUS_ALTO: _ClassVar[StratusType]
    STRATUS_PROPER: _ClassVar[StratusType]
    STRATUS_NIMBUS: _ClassVar[StratusType]

class FogType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FOG_NONE: _ClassVar[FogType]
    FOG_MIST: _ClassVar[FogType]
    FOG_NORMAL: _ClassVar[FogType]
    F0G_THICK: _ClassVar[FogType]

class PatternType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MONOTONE: _ClassVar[PatternType]
    STRIPES: _ClassVar[PatternType]
    IRIS_EYE: _ClassVar[PatternType]
    SPOTS: _ClassVar[PatternType]
    PUPIL_EYE: _ClassVar[PatternType]
    MOTTLED: _ClassVar[PatternType]

class ArtImageElementType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    IMAGE_CREATURE: _ClassVar[ArtImageElementType]
    IMAGE_PLANT: _ClassVar[ArtImageElementType]
    IMAGE_TREE: _ClassVar[ArtImageElementType]
    IMAGE_SHAPE: _ClassVar[ArtImageElementType]
    IMAGE_ITEM: _ClassVar[ArtImageElementType]

class ArtImagePropertyType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRANSITIVE_VERB: _ClassVar[ArtImagePropertyType]
    INTRANSITIVE_VERB: _ClassVar[ArtImagePropertyType]

class ArtImageVerb(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VERB_WITHERING: _ClassVar[ArtImageVerb]
    VERB_SURROUNDEDBY: _ClassVar[ArtImageVerb]
    VERB_MASSACRING: _ClassVar[ArtImageVerb]
    VERB_FIGHTING: _ClassVar[ArtImageVerb]
    VERB_LABORING: _ClassVar[ArtImageVerb]
    VERB_GREETING: _ClassVar[ArtImageVerb]
    VERB_REFUSING: _ClassVar[ArtImageVerb]
    VERB_SPEAKING: _ClassVar[ArtImageVerb]
    VERB_EMBRACING: _ClassVar[ArtImageVerb]
    VERB_STRIKINGDOWN: _ClassVar[ArtImageVerb]
    VERB_MENACINGPOSE: _ClassVar[ArtImageVerb]
    VERB_TRAVELING: _ClassVar[ArtImageVerb]
    VERB_RAISING: _ClassVar[ArtImageVerb]
    VERB_HIDING: _ClassVar[ArtImageVerb]
    VERB_LOOKINGCONFUSED: _ClassVar[ArtImageVerb]
    VERB_LOOKINGTERRIFIED: _ClassVar[ArtImageVerb]
    VERB_DEVOURING: _ClassVar[ArtImageVerb]
    VERB_ADMIRING: _ClassVar[ArtImageVerb]
    VERB_BURNING: _ClassVar[ArtImageVerb]
    VERB_WEEPING: _ClassVar[ArtImageVerb]
    VERB_LOOKINGDEJECTED: _ClassVar[ArtImageVerb]
    VERB_CRINGING: _ClassVar[ArtImageVerb]
    VERB_SCREAMING: _ClassVar[ArtImageVerb]
    VERB_SUBMISSIVEGESTURE: _ClassVar[ArtImageVerb]
    VERB_FETALPOSITION: _ClassVar[ArtImageVerb]
    VERB_SMEAREDINTOSPIRAL: _ClassVar[ArtImageVerb]
    VERB_FALLING: _ClassVar[ArtImageVerb]
    VERB_DEAD: _ClassVar[ArtImageVerb]
    VERB_LAUGHING: _ClassVar[ArtImageVerb]
    VERB_LOOKINGOFFENDED: _ClassVar[ArtImageVerb]
    VERB_BEINGSHOT: _ClassVar[ArtImageVerb]
    VERB_PLAINTIVEGESTURE: _ClassVar[ArtImageVerb]
    VERB_MELTING: _ClassVar[ArtImageVerb]
    VERB_SHOOTING: _ClassVar[ArtImageVerb]
    VERB_TORTURING: _ClassVar[ArtImageVerb]
    VERB_COMMITTINGDEPRAVEDACT: _ClassVar[ArtImageVerb]
    VERB_PRAYING: _ClassVar[ArtImageVerb]
    VERB_CONTEMPLATING: _ClassVar[ArtImageVerb]
    VERB_COOKING: _ClassVar[ArtImageVerb]
    VERB_ENGRAVING: _ClassVar[ArtImageVerb]
    VERB_PROSTRATING: _ClassVar[ArtImageVerb]
    VERB_SUFFERING: _ClassVar[ArtImageVerb]
    VERB_BEINGIMPALED: _ClassVar[ArtImageVerb]
    VERB_BEINGCONTORTED: _ClassVar[ArtImageVerb]
    VERB_BEINGFLAYED: _ClassVar[ArtImageVerb]
    VERB_HANGINGFROM: _ClassVar[ArtImageVerb]
    VERB_BEINGMUTILATED: _ClassVar[ArtImageVerb]
    VERB_TRIUMPHANTPOSE: _ClassVar[ArtImageVerb]

class FlowType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Miasma: _ClassVar[FlowType]
    Steam: _ClassVar[FlowType]
    Mist: _ClassVar[FlowType]
    MaterialDust: _ClassVar[FlowType]
    MagmaMist: _ClassVar[FlowType]
    Smoke: _ClassVar[FlowType]
    Dragonfire: _ClassVar[FlowType]
    Fire: _ClassVar[FlowType]
    Web: _ClassVar[FlowType]
    MaterialGas: _ClassVar[FlowType]
    MaterialVapor: _ClassVar[FlowType]
    OceanWave: _ClassVar[FlowType]
    SeaFoam: _ClassVar[FlowType]
    ItemCloud: _ClassVar[FlowType]
    CampFire: _ClassVar[FlowType]
NO_SHAPE: TiletypeShape
EMPTY: TiletypeShape
FLOOR: TiletypeShape
BOULDER: TiletypeShape
PEBBLES: TiletypeShape
WALL: TiletypeShape
FORTIFICATION: TiletypeShape
STAIR_UP: TiletypeShape
STAIR_DOWN: TiletypeShape
STAIR_UPDOWN: TiletypeShape
RAMP: TiletypeShape
RAMP_TOP: TiletypeShape
BROOK_BED: TiletypeShape
BROOK_TOP: TiletypeShape
TREE_SHAPE: TiletypeShape
SAPLING: TiletypeShape
SHRUB: TiletypeShape
ENDLESS_PIT: TiletypeShape
BRANCH: TiletypeShape
TRUNK_BRANCH: TiletypeShape
TWIG: TiletypeShape
NO_SPECIAL: TiletypeSpecial
NORMAL: TiletypeSpecial
RIVER_SOURCE: TiletypeSpecial
WATERFALL: TiletypeSpecial
SMOOTH: TiletypeSpecial
FURROWED: TiletypeSpecial
WET: TiletypeSpecial
DEAD: TiletypeSpecial
WORN_1: TiletypeSpecial
WORN_2: TiletypeSpecial
WORN_3: TiletypeSpecial
TRACK: TiletypeSpecial
SMOOTH_DEAD: TiletypeSpecial
NO_MATERIAL: TiletypeMaterial
AIR: TiletypeMaterial
SOIL: TiletypeMaterial
STONE: TiletypeMaterial
FEATURE: TiletypeMaterial
LAVA_STONE: TiletypeMaterial
MINERAL: TiletypeMaterial
FROZEN_LIQUID: TiletypeMaterial
CONSTRUCTION: TiletypeMaterial
GRASS_LIGHT: TiletypeMaterial
GRASS_DARK: TiletypeMaterial
GRASS_DRY: TiletypeMaterial
GRASS_DEAD: TiletypeMaterial
PLANT: TiletypeMaterial
HFS: TiletypeMaterial
CAMPFIRE: TiletypeMaterial
FIRE: TiletypeMaterial
ASHES: TiletypeMaterial
MAGMA: TiletypeMaterial
DRIFTWOOD: TiletypeMaterial
POOL: TiletypeMaterial
BROOK: TiletypeMaterial
RIVER: TiletypeMaterial
ROOT: TiletypeMaterial
TREE_MATERIAL: TiletypeMaterial
MUSHROOM: TiletypeMaterial
UNDERWORLD_GATE: TiletypeMaterial
NO_VARIANT: TiletypeVariant
VAR_1: TiletypeVariant
VAR_2: TiletypeVariant
VAR_3: TiletypeVariant
VAR_4: TiletypeVariant
NO_POLES: WorldPoles
NORTH_POLE: WorldPoles
SOUTH_POLE: WorldPoles
BOTH_POLES: WorldPoles
NORTH: BuildingDirection
EAST: BuildingDirection
SOUTH: BuildingDirection
WEST: BuildingDirection
NORTHEAST: BuildingDirection
SOUTHEAST: BuildingDirection
SOUTHWEST: BuildingDirection
NORTHWEST: BuildingDirection
NONE: BuildingDirection
NO_DIG: TileDigDesignation
DEFAULT_DIG: TileDigDesignation
UP_DOWN_STAIR_DIG: TileDigDesignation
CHANNEL_DIG: TileDigDesignation
RAMP_DIG: TileDigDesignation
DOWN_STAIR_DIG: TileDigDesignation
UP_STAIR_DIG: TileDigDesignation
UNKEMPT: HairStyle
NEATLY_COMBED: HairStyle
BRAIDED: HairStyle
DOUBLE_BRAID: HairStyle
PONY_TAILS: HairStyle
CLEAN_SHAVEN: HairStyle
Hauled: InventoryMode
Weapon: InventoryMode
Worn: InventoryMode
Piercing: InventoryMode
Flask: InventoryMode
WrappedAround: InventoryMode
StuckIn: InventoryMode
InMouth: InventoryMode
Pet: InventoryMode
SewnInto: InventoryMode
Strapped: InventoryMode
LAYER_UNDER: ArmorLayer
LAYER_OVER: ArmorLayer
LAYER_ARMOR: ArmorLayer
LAYER_COVER: ArmorLayer
Solid: MatterState
Liquid: MatterState
Gas: MatterState
Powder: MatterState
Paste: MatterState
Pressed: MatterState
FRONT_NONE: FrontType
FRONT_WARM: FrontType
FRONT_COLD: FrontType
FRONT_OCCLUDED: FrontType
CUMULUS_NONE: CumulusType
CUMULUS_MEDIUM: CumulusType
CUMULUS_MULTI: CumulusType
CUMULUS_NIMBUS: CumulusType
STRATUS_NONE: StratusType
STRATUS_ALTO: StratusType
STRATUS_PROPER: StratusType
STRATUS_NIMBUS: StratusType
FOG_NONE: FogType
FOG_MIST: FogType
FOG_NORMAL: FogType
F0G_THICK: FogType
MONOTONE: PatternType
STRIPES: PatternType
IRIS_EYE: PatternType
SPOTS: PatternType
PUPIL_EYE: PatternType
MOTTLED: PatternType
IMAGE_CREATURE: ArtImageElementType
IMAGE_PLANT: ArtImageElementType
IMAGE_TREE: ArtImageElementType
IMAGE_SHAPE: ArtImageElementType
IMAGE_ITEM: ArtImageElementType
TRANSITIVE_VERB: ArtImagePropertyType
INTRANSITIVE_VERB: ArtImagePropertyType
VERB_WITHERING: ArtImageVerb
VERB_SURROUNDEDBY: ArtImageVerb
VERB_MASSACRING: ArtImageVerb
VERB_FIGHTING: ArtImageVerb
VERB_LABORING: ArtImageVerb
VERB_GREETING: ArtImageVerb
VERB_REFUSING: ArtImageVerb
VERB_SPEAKING: ArtImageVerb
VERB_EMBRACING: ArtImageVerb
VERB_STRIKINGDOWN: ArtImageVerb
VERB_MENACINGPOSE: ArtImageVerb
VERB_TRAVELING: ArtImageVerb
VERB_RAISING: ArtImageVerb
VERB_HIDING: ArtImageVerb
VERB_LOOKINGCONFUSED: ArtImageVerb
VERB_LOOKINGTERRIFIED: ArtImageVerb
VERB_DEVOURING: ArtImageVerb
VERB_ADMIRING: ArtImageVerb
VERB_BURNING: ArtImageVerb
VERB_WEEPING: ArtImageVerb
VERB_LOOKINGDEJECTED: ArtImageVerb
VERB_CRINGING: ArtImageVerb
VERB_SCREAMING: ArtImageVerb
VERB_SUBMISSIVEGESTURE: ArtImageVerb
VERB_FETALPOSITION: ArtImageVerb
VERB_SMEAREDINTOSPIRAL: ArtImageVerb
VERB_FALLING: ArtImageVerb
VERB_DEAD: ArtImageVerb
VERB_LAUGHING: ArtImageVerb
VERB_LOOKINGOFFENDED: ArtImageVerb
VERB_BEINGSHOT: ArtImageVerb
VERB_PLAINTIVEGESTURE: ArtImageVerb
VERB_MELTING: ArtImageVerb
VERB_SHOOTING: ArtImageVerb
VERB_TORTURING: ArtImageVerb
VERB_COMMITTINGDEPRAVEDACT: ArtImageVerb
VERB_PRAYING: ArtImageVerb
VERB_CONTEMPLATING: ArtImageVerb
VERB_COOKING: ArtImageVerb
VERB_ENGRAVING: ArtImageVerb
VERB_PROSTRATING: ArtImageVerb
VERB_SUFFERING: ArtImageVerb
VERB_BEINGIMPALED: ArtImageVerb
VERB_BEINGCONTORTED: ArtImageVerb
VERB_BEINGFLAYED: ArtImageVerb
VERB_HANGINGFROM: ArtImageVerb
VERB_BEINGMUTILATED: ArtImageVerb
VERB_TRIUMPHANTPOSE: ArtImageVerb
Miasma: FlowType
Steam: FlowType
Mist: FlowType
MaterialDust: FlowType
MagmaMist: FlowType
Smoke: FlowType
Dragonfire: FlowType
Fire: FlowType
Web: FlowType
MaterialGas: FlowType
MaterialVapor: FlowType
OceanWave: FlowType
SeaFoam: FlowType
ItemCloud: FlowType
CampFire: FlowType

class Coord(_message.Message):
    __slots__ = ("x", "y", "z")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    x: int
    y: int
    z: int
    def __init__(self, x: _Optional[int] = ..., y: _Optional[int] = ..., z: _Optional[int] = ...) -> None: ...

class Tiletype(_message.Message):
    __slots__ = ("id", "name", "caption", "shape", "special", "material", "variant", "direction")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    SHAPE_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    VARIANT_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    id: int
    name: str
    caption: str
    shape: TiletypeShape
    special: TiletypeSpecial
    material: TiletypeMaterial
    variant: TiletypeVariant
    direction: str
    def __init__(self, id: _Optional[int] = ..., name: _Optional[str] = ..., caption: _Optional[str] = ..., shape: _Optional[_Union[TiletypeShape, str]] = ..., special: _Optional[_Union[TiletypeSpecial, str]] = ..., material: _Optional[_Union[TiletypeMaterial, str]] = ..., variant: _Optional[_Union[TiletypeVariant, str]] = ..., direction: _Optional[str] = ...) -> None: ...

class TiletypeList(_message.Message):
    __slots__ = ("tiletype_list",)
    TILETYPE_LIST_FIELD_NUMBER: _ClassVar[int]
    tiletype_list: _containers.RepeatedCompositeFieldContainer[Tiletype]
    def __init__(self, tiletype_list: _Optional[_Iterable[_Union[Tiletype, _Mapping]]] = ...) -> None: ...

class BuildingExtents(_message.Message):
    __slots__ = ("pos_x", "pos_y", "width", "height", "extents")
    POS_X_FIELD_NUMBER: _ClassVar[int]
    POS_Y_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    EXTENTS_FIELD_NUMBER: _ClassVar[int]
    pos_x: int
    pos_y: int
    width: int
    height: int
    extents: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, pos_x: _Optional[int] = ..., pos_y: _Optional[int] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., extents: _Optional[_Iterable[int]] = ...) -> None: ...

class BuildingItem(_message.Message):
    __slots__ = ("item", "mode")
    ITEM_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    item: Item
    mode: int
    def __init__(self, item: _Optional[_Union[Item, _Mapping]] = ..., mode: _Optional[int] = ...) -> None: ...

class BuildingInstance(_message.Message):
    __slots__ = ("index", "pos_x_min", "pos_y_min", "pos_z_min", "pos_x_max", "pos_y_max", "pos_z_max", "building_type", "material", "building_flags", "is_room", "room", "direction", "items", "active")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    POS_X_MIN_FIELD_NUMBER: _ClassVar[int]
    POS_Y_MIN_FIELD_NUMBER: _ClassVar[int]
    POS_Z_MIN_FIELD_NUMBER: _ClassVar[int]
    POS_X_MAX_FIELD_NUMBER: _ClassVar[int]
    POS_Y_MAX_FIELD_NUMBER: _ClassVar[int]
    POS_Z_MAX_FIELD_NUMBER: _ClassVar[int]
    BUILDING_TYPE_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    BUILDING_FLAGS_FIELD_NUMBER: _ClassVar[int]
    IS_ROOM_FIELD_NUMBER: _ClassVar[int]
    ROOM_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    index: int
    pos_x_min: int
    pos_y_min: int
    pos_z_min: int
    pos_x_max: int
    pos_y_max: int
    pos_z_max: int
    building_type: BuildingType
    material: MatPair
    building_flags: int
    is_room: bool
    room: BuildingExtents
    direction: BuildingDirection
    items: _containers.RepeatedCompositeFieldContainer[BuildingItem]
    active: int
    def __init__(self, index: _Optional[int] = ..., pos_x_min: _Optional[int] = ..., pos_y_min: _Optional[int] = ..., pos_z_min: _Optional[int] = ..., pos_x_max: _Optional[int] = ..., pos_y_max: _Optional[int] = ..., pos_z_max: _Optional[int] = ..., building_type: _Optional[_Union[BuildingType, _Mapping]] = ..., material: _Optional[_Union[MatPair, _Mapping]] = ..., building_flags: _Optional[int] = ..., is_room: _Optional[bool] = ..., room: _Optional[_Union[BuildingExtents, _Mapping]] = ..., direction: _Optional[_Union[BuildingDirection, str]] = ..., items: _Optional[_Iterable[_Union[BuildingItem, _Mapping]]] = ..., active: _Optional[int] = ...) -> None: ...

class RiverEdge(_message.Message):
    __slots__ = ("min_pos", "max_pos", "active", "elevation")
    MIN_POS_FIELD_NUMBER: _ClassVar[int]
    MAX_POS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    ELEVATION_FIELD_NUMBER: _ClassVar[int]
    min_pos: int
    max_pos: int
    active: int
    elevation: int
    def __init__(self, min_pos: _Optional[int] = ..., max_pos: _Optional[int] = ..., active: _Optional[int] = ..., elevation: _Optional[int] = ...) -> None: ...

class RiverTile(_message.Message):
    __slots__ = ("north", "south", "east", "west")
    NORTH_FIELD_NUMBER: _ClassVar[int]
    SOUTH_FIELD_NUMBER: _ClassVar[int]
    EAST_FIELD_NUMBER: _ClassVar[int]
    WEST_FIELD_NUMBER: _ClassVar[int]
    north: RiverEdge
    south: RiverEdge
    east: RiverEdge
    west: RiverEdge
    def __init__(self, north: _Optional[_Union[RiverEdge, _Mapping]] = ..., south: _Optional[_Union[RiverEdge, _Mapping]] = ..., east: _Optional[_Union[RiverEdge, _Mapping]] = ..., west: _Optional[_Union[RiverEdge, _Mapping]] = ...) -> None: ...

class Spatter(_message.Message):
    __slots__ = ("material", "amount", "state", "item")
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ITEM_FIELD_NUMBER: _ClassVar[int]
    material: MatPair
    amount: int
    state: MatterState
    item: MatPair
    def __init__(self, material: _Optional[_Union[MatPair, _Mapping]] = ..., amount: _Optional[int] = ..., state: _Optional[_Union[MatterState, str]] = ..., item: _Optional[_Union[MatPair, _Mapping]] = ...) -> None: ...

class SpatterPile(_message.Message):
    __slots__ = ("spatters",)
    SPATTERS_FIELD_NUMBER: _ClassVar[int]
    spatters: _containers.RepeatedCompositeFieldContainer[Spatter]
    def __init__(self, spatters: _Optional[_Iterable[_Union[Spatter, _Mapping]]] = ...) -> None: ...

class Item(_message.Message):
    __slots__ = ("id", "pos", "flags1", "flags2", "type", "material", "dye", "stack_size", "subpos_x", "subpos_y", "subpos_z", "projectile", "velocity_x", "velocity_y", "velocity_z", "volume", "improvements", "image")
    ID_FIELD_NUMBER: _ClassVar[int]
    POS_FIELD_NUMBER: _ClassVar[int]
    FLAGS1_FIELD_NUMBER: _ClassVar[int]
    FLAGS2_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    DYE_FIELD_NUMBER: _ClassVar[int]
    STACK_SIZE_FIELD_NUMBER: _ClassVar[int]
    SUBPOS_X_FIELD_NUMBER: _ClassVar[int]
    SUBPOS_Y_FIELD_NUMBER: _ClassVar[int]
    SUBPOS_Z_FIELD_NUMBER: _ClassVar[int]
    PROJECTILE_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_X_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_Y_FIELD_NUMBER: _ClassVar[int]
    VELOCITY_Z_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    IMPROVEMENTS_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    id: int
    pos: Coord
    flags1: int
    flags2: int
    type: MatPair
    material: MatPair
    dye: ColorDefinition
    stack_size: int
    subpos_x: float
    subpos_y: float
    subpos_z: float
    projectile: bool
    velocity_x: float
    velocity_y: float
    velocity_z: float
    volume: int
    improvements: _containers.RepeatedCompositeFieldContainer[ItemImprovement]
    image: ArtImage
    def __init__(self, id: _Optional[int] = ..., pos: _Optional[_Union[Coord, _Mapping]] = ..., flags1: _Optional[int] = ..., flags2: _Optional[int] = ..., type: _Optional[_Union[MatPair, _Mapping]] = ..., material: _Optional[_Union[MatPair, _Mapping]] = ..., dye: _Optional[_Union[ColorDefinition, _Mapping]] = ..., stack_size: _Optional[int] = ..., subpos_x: _Optional[float] = ..., subpos_y: _Optional[float] = ..., subpos_z: _Optional[float] = ..., projectile: _Optional[bool] = ..., velocity_x: _Optional[float] = ..., velocity_y: _Optional[float] = ..., velocity_z: _Optional[float] = ..., volume: _Optional[int] = ..., improvements: _Optional[_Iterable[_Union[ItemImprovement, _Mapping]]] = ..., image: _Optional[_Union[ArtImage, _Mapping]] = ...) -> None: ...

class PlantTile(_message.Message):
    __slots__ = ("trunk", "connection_east", "connection_south", "connection_west", "connection_north", "branches", "twigs", "tile_type")
    TRUNK_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_EAST_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_SOUTH_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_WEST_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_NORTH_FIELD_NUMBER: _ClassVar[int]
    BRANCHES_FIELD_NUMBER: _ClassVar[int]
    TWIGS_FIELD_NUMBER: _ClassVar[int]
    TILE_TYPE_FIELD_NUMBER: _ClassVar[int]
    trunk: bool
    connection_east: bool
    connection_south: bool
    connection_west: bool
    connection_north: bool
    branches: bool
    twigs: bool
    tile_type: TiletypeSpecial
    def __init__(self, trunk: _Optional[bool] = ..., connection_east: _Optional[bool] = ..., connection_south: _Optional[bool] = ..., connection_west: _Optional[bool] = ..., connection_north: _Optional[bool] = ..., branches: _Optional[bool] = ..., twigs: _Optional[bool] = ..., tile_type: _Optional[_Union[TiletypeSpecial, str]] = ...) -> None: ...

class TreeInfo(_message.Message):
    __slots__ = ("size", "tiles")
    SIZE_FIELD_NUMBER: _ClassVar[int]
    TILES_FIELD_NUMBER: _ClassVar[int]
    size: Coord
    tiles: _containers.RepeatedCompositeFieldContainer[PlantTile]
    def __init__(self, size: _Optional[_Union[Coord, _Mapping]] = ..., tiles: _Optional[_Iterable[_Union[PlantTile, _Mapping]]] = ...) -> None: ...

class PlantInstance(_message.Message):
    __slots__ = ("plant_type", "pos", "tree_info")
    PLANT_TYPE_FIELD_NUMBER: _ClassVar[int]
    POS_FIELD_NUMBER: _ClassVar[int]
    TREE_INFO_FIELD_NUMBER: _ClassVar[int]
    plant_type: int
    pos: Coord
    tree_info: TreeInfo
    def __init__(self, plant_type: _Optional[int] = ..., pos: _Optional[_Union[Coord, _Mapping]] = ..., tree_info: _Optional[_Union[TreeInfo, _Mapping]] = ...) -> None: ...

class MapBlock(_message.Message):
    __slots__ = ("map_x", "map_y", "map_z", "tiles", "materials", "layer_materials", "vein_materials", "base_materials", "magma", "water", "hidden", "light", "subterranean", "outside", "aquifer", "water_stagnant", "water_salt", "construction_items", "buildings", "tree_percent", "tree_x", "tree_y", "tree_z", "tile_dig_designation", "spatterPile", "items", "tile_dig_designation_marker", "tile_dig_designation_auto", "grass_percent", "flows")
    MAP_X_FIELD_NUMBER: _ClassVar[int]
    MAP_Y_FIELD_NUMBER: _ClassVar[int]
    MAP_Z_FIELD_NUMBER: _ClassVar[int]
    TILES_FIELD_NUMBER: _ClassVar[int]
    MATERIALS_FIELD_NUMBER: _ClassVar[int]
    LAYER_MATERIALS_FIELD_NUMBER: _ClassVar[int]
    VEIN_MATERIALS_FIELD_NUMBER: _ClassVar[int]
    BASE_MATERIALS_FIELD_NUMBER: _ClassVar[int]
    MAGMA_FIELD_NUMBER: _ClassVar[int]
    WATER_FIELD_NUMBER: _ClassVar[int]
    HIDDEN_FIELD_NUMBER: _ClassVar[int]
    LIGHT_FIELD_NUMBER: _ClassVar[int]
    SUBTERRANEAN_FIELD_NUMBER: _ClassVar[int]
    OUTSIDE_FIELD_NUMBER: _ClassVar[int]
    AQUIFER_FIELD_NUMBER: _ClassVar[int]
    WATER_STAGNANT_FIELD_NUMBER: _ClassVar[int]
    WATER_SALT_FIELD_NUMBER: _ClassVar[int]
    CONSTRUCTION_ITEMS_FIELD_NUMBER: _ClassVar[int]
    BUILDINGS_FIELD_NUMBER: _ClassVar[int]
    TREE_PERCENT_FIELD_NUMBER: _ClassVar[int]
    TREE_X_FIELD_NUMBER: _ClassVar[int]
    TREE_Y_FIELD_NUMBER: _ClassVar[int]
    TREE_Z_FIELD_NUMBER: _ClassVar[int]
    TILE_DIG_DESIGNATION_FIELD_NUMBER: _ClassVar[int]
    SPATTERPILE_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    TILE_DIG_DESIGNATION_MARKER_FIELD_NUMBER: _ClassVar[int]
    TILE_DIG_DESIGNATION_AUTO_FIELD_NUMBER: _ClassVar[int]
    GRASS_PERCENT_FIELD_NUMBER: _ClassVar[int]
    FLOWS_FIELD_NUMBER: _ClassVar[int]
    map_x: int
    map_y: int
    map_z: int
    tiles: _containers.RepeatedScalarFieldContainer[int]
    materials: _containers.RepeatedCompositeFieldContainer[MatPair]
    layer_materials: _containers.RepeatedCompositeFieldContainer[MatPair]
    vein_materials: _containers.RepeatedCompositeFieldContainer[MatPair]
    base_materials: _containers.RepeatedCompositeFieldContainer[MatPair]
    magma: _containers.RepeatedScalarFieldContainer[int]
    water: _containers.RepeatedScalarFieldContainer[int]
    hidden: _containers.RepeatedScalarFieldContainer[bool]
    light: _containers.RepeatedScalarFieldContainer[bool]
    subterranean: _containers.RepeatedScalarFieldContainer[bool]
    outside: _containers.RepeatedScalarFieldContainer[bool]
    aquifer: _containers.RepeatedScalarFieldContainer[bool]
    water_stagnant: _containers.RepeatedScalarFieldContainer[bool]
    water_salt: _containers.RepeatedScalarFieldContainer[bool]
    construction_items: _containers.RepeatedCompositeFieldContainer[MatPair]
    buildings: _containers.RepeatedCompositeFieldContainer[BuildingInstance]
    tree_percent: _containers.RepeatedScalarFieldContainer[int]
    tree_x: _containers.RepeatedScalarFieldContainer[int]
    tree_y: _containers.RepeatedScalarFieldContainer[int]
    tree_z: _containers.RepeatedScalarFieldContainer[int]
    tile_dig_designation: _containers.RepeatedScalarFieldContainer[TileDigDesignation]
    spatterPile: _containers.RepeatedCompositeFieldContainer[SpatterPile]
    items: _containers.RepeatedCompositeFieldContainer[Item]
    tile_dig_designation_marker: _containers.RepeatedScalarFieldContainer[bool]
    tile_dig_designation_auto: _containers.RepeatedScalarFieldContainer[bool]
    grass_percent: _containers.RepeatedScalarFieldContainer[int]
    flows: _containers.RepeatedCompositeFieldContainer[FlowInfo]
    def __init__(self, map_x: _Optional[int] = ..., map_y: _Optional[int] = ..., map_z: _Optional[int] = ..., tiles: _Optional[_Iterable[int]] = ..., materials: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., layer_materials: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., vein_materials: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., base_materials: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., magma: _Optional[_Iterable[int]] = ..., water: _Optional[_Iterable[int]] = ..., hidden: _Optional[_Iterable[bool]] = ..., light: _Optional[_Iterable[bool]] = ..., subterranean: _Optional[_Iterable[bool]] = ..., outside: _Optional[_Iterable[bool]] = ..., aquifer: _Optional[_Iterable[bool]] = ..., water_stagnant: _Optional[_Iterable[bool]] = ..., water_salt: _Optional[_Iterable[bool]] = ..., construction_items: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., buildings: _Optional[_Iterable[_Union[BuildingInstance, _Mapping]]] = ..., tree_percent: _Optional[_Iterable[int]] = ..., tree_x: _Optional[_Iterable[int]] = ..., tree_y: _Optional[_Iterable[int]] = ..., tree_z: _Optional[_Iterable[int]] = ..., tile_dig_designation: _Optional[_Iterable[_Union[TileDigDesignation, str]]] = ..., spatterPile: _Optional[_Iterable[_Union[SpatterPile, _Mapping]]] = ..., items: _Optional[_Iterable[_Union[Item, _Mapping]]] = ..., tile_dig_designation_marker: _Optional[_Iterable[bool]] = ..., tile_dig_designation_auto: _Optional[_Iterable[bool]] = ..., grass_percent: _Optional[_Iterable[int]] = ..., flows: _Optional[_Iterable[_Union[FlowInfo, _Mapping]]] = ...) -> None: ...

class MatPair(_message.Message):
    __slots__ = ("mat_type", "mat_index")
    MAT_TYPE_FIELD_NUMBER: _ClassVar[int]
    MAT_INDEX_FIELD_NUMBER: _ClassVar[int]
    mat_type: int
    mat_index: int
    def __init__(self, mat_type: _Optional[int] = ..., mat_index: _Optional[int] = ...) -> None: ...

class ColorDefinition(_message.Message):
    __slots__ = ("red", "green", "blue")
    RED_FIELD_NUMBER: _ClassVar[int]
    GREEN_FIELD_NUMBER: _ClassVar[int]
    BLUE_FIELD_NUMBER: _ClassVar[int]
    red: int
    green: int
    blue: int
    def __init__(self, red: _Optional[int] = ..., green: _Optional[int] = ..., blue: _Optional[int] = ...) -> None: ...

class MaterialDefinition(_message.Message):
    __slots__ = ("mat_pair", "id", "name", "state_color", "instrument", "up_step", "down_step", "layer")
    MAT_PAIR_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_COLOR_FIELD_NUMBER: _ClassVar[int]
    INSTRUMENT_FIELD_NUMBER: _ClassVar[int]
    UP_STEP_FIELD_NUMBER: _ClassVar[int]
    DOWN_STEP_FIELD_NUMBER: _ClassVar[int]
    LAYER_FIELD_NUMBER: _ClassVar[int]
    mat_pair: MatPair
    id: str
    name: str
    state_color: ColorDefinition
    instrument: _ItemdefInstrument_pb2.InstrumentDef
    up_step: int
    down_step: int
    layer: ArmorLayer
    def __init__(self, mat_pair: _Optional[_Union[MatPair, _Mapping]] = ..., id: _Optional[str] = ..., name: _Optional[str] = ..., state_color: _Optional[_Union[ColorDefinition, _Mapping]] = ..., instrument: _Optional[_Union[_ItemdefInstrument_pb2.InstrumentDef, _Mapping]] = ..., up_step: _Optional[int] = ..., down_step: _Optional[int] = ..., layer: _Optional[_Union[ArmorLayer, str]] = ...) -> None: ...

class BuildingType(_message.Message):
    __slots__ = ("building_type", "building_subtype", "building_custom")
    BUILDING_TYPE_FIELD_NUMBER: _ClassVar[int]
    BUILDING_SUBTYPE_FIELD_NUMBER: _ClassVar[int]
    BUILDING_CUSTOM_FIELD_NUMBER: _ClassVar[int]
    building_type: int
    building_subtype: int
    building_custom: int
    def __init__(self, building_type: _Optional[int] = ..., building_subtype: _Optional[int] = ..., building_custom: _Optional[int] = ...) -> None: ...

class BuildingDefinition(_message.Message):
    __slots__ = ("building_type", "id", "name")
    BUILDING_TYPE_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    building_type: BuildingType
    id: str
    name: str
    def __init__(self, building_type: _Optional[_Union[BuildingType, _Mapping]] = ..., id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class BuildingList(_message.Message):
    __slots__ = ("building_list",)
    BUILDING_LIST_FIELD_NUMBER: _ClassVar[int]
    building_list: _containers.RepeatedCompositeFieldContainer[BuildingDefinition]
    def __init__(self, building_list: _Optional[_Iterable[_Union[BuildingDefinition, _Mapping]]] = ...) -> None: ...

class MaterialList(_message.Message):
    __slots__ = ("material_list",)
    MATERIAL_LIST_FIELD_NUMBER: _ClassVar[int]
    material_list: _containers.RepeatedCompositeFieldContainer[MaterialDefinition]
    def __init__(self, material_list: _Optional[_Iterable[_Union[MaterialDefinition, _Mapping]]] = ...) -> None: ...

class Hair(_message.Message):
    __slots__ = ("length", "style")
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    length: int
    style: HairStyle
    def __init__(self, length: _Optional[int] = ..., style: _Optional[_Union[HairStyle, str]] = ...) -> None: ...

class BodySizeInfo(_message.Message):
    __slots__ = ("size_cur", "size_base", "area_cur", "area_base", "length_cur", "length_base")
    SIZE_CUR_FIELD_NUMBER: _ClassVar[int]
    SIZE_BASE_FIELD_NUMBER: _ClassVar[int]
    AREA_CUR_FIELD_NUMBER: _ClassVar[int]
    AREA_BASE_FIELD_NUMBER: _ClassVar[int]
    LENGTH_CUR_FIELD_NUMBER: _ClassVar[int]
    LENGTH_BASE_FIELD_NUMBER: _ClassVar[int]
    size_cur: int
    size_base: int
    area_cur: int
    area_base: int
    length_cur: int
    length_base: int
    def __init__(self, size_cur: _Optional[int] = ..., size_base: _Optional[int] = ..., area_cur: _Optional[int] = ..., area_base: _Optional[int] = ..., length_cur: _Optional[int] = ..., length_base: _Optional[int] = ...) -> None: ...

class UnitAppearance(_message.Message):
    __slots__ = ("body_modifiers", "bp_modifiers", "size_modifier", "colors", "hair", "beard", "moustache", "sideburns", "physical_description")
    BODY_MODIFIERS_FIELD_NUMBER: _ClassVar[int]
    BP_MODIFIERS_FIELD_NUMBER: _ClassVar[int]
    SIZE_MODIFIER_FIELD_NUMBER: _ClassVar[int]
    COLORS_FIELD_NUMBER: _ClassVar[int]
    HAIR_FIELD_NUMBER: _ClassVar[int]
    BEARD_FIELD_NUMBER: _ClassVar[int]
    MOUSTACHE_FIELD_NUMBER: _ClassVar[int]
    SIDEBURNS_FIELD_NUMBER: _ClassVar[int]
    PHYSICAL_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    body_modifiers: _containers.RepeatedScalarFieldContainer[int]
    bp_modifiers: _containers.RepeatedScalarFieldContainer[int]
    size_modifier: int
    colors: _containers.RepeatedScalarFieldContainer[int]
    hair: Hair
    beard: Hair
    moustache: Hair
    sideburns: Hair
    physical_description: str
    def __init__(self, body_modifiers: _Optional[_Iterable[int]] = ..., bp_modifiers: _Optional[_Iterable[int]] = ..., size_modifier: _Optional[int] = ..., colors: _Optional[_Iterable[int]] = ..., hair: _Optional[_Union[Hair, _Mapping]] = ..., beard: _Optional[_Union[Hair, _Mapping]] = ..., moustache: _Optional[_Union[Hair, _Mapping]] = ..., sideburns: _Optional[_Union[Hair, _Mapping]] = ..., physical_description: _Optional[str] = ...) -> None: ...

class InventoryItem(_message.Message):
    __slots__ = ("mode", "item", "body_part_id")
    MODE_FIELD_NUMBER: _ClassVar[int]
    ITEM_FIELD_NUMBER: _ClassVar[int]
    BODY_PART_ID_FIELD_NUMBER: _ClassVar[int]
    mode: InventoryMode
    item: Item
    body_part_id: int
    def __init__(self, mode: _Optional[_Union[InventoryMode, str]] = ..., item: _Optional[_Union[Item, _Mapping]] = ..., body_part_id: _Optional[int] = ...) -> None: ...

class WoundPart(_message.Message):
    __slots__ = ("global_layer_idx", "body_part_id", "layer_idx")
    GLOBAL_LAYER_IDX_FIELD_NUMBER: _ClassVar[int]
    BODY_PART_ID_FIELD_NUMBER: _ClassVar[int]
    LAYER_IDX_FIELD_NUMBER: _ClassVar[int]
    global_layer_idx: int
    body_part_id: int
    layer_idx: int
    def __init__(self, global_layer_idx: _Optional[int] = ..., body_part_id: _Optional[int] = ..., layer_idx: _Optional[int] = ...) -> None: ...

class UnitWound(_message.Message):
    __slots__ = ("parts", "severed_part")
    PARTS_FIELD_NUMBER: _ClassVar[int]
    SEVERED_PART_FIELD_NUMBER: _ClassVar[int]
    parts: _containers.RepeatedCompositeFieldContainer[WoundPart]
    severed_part: bool
    def __init__(self, parts: _Optional[_Iterable[_Union[WoundPart, _Mapping]]] = ..., severed_part: _Optional[bool] = ...) -> None: ...

class UnitDefinition(_message.Message):
    __slots__ = ("id", "isValid", "pos_x", "pos_y", "pos_z", "race", "profession_color", "flags1", "flags2", "flags3", "is_soldier", "size_info", "name", "blood_max", "blood_count", "appearance", "profession_id", "noble_positions", "rider_id", "inventory", "subpos_x", "subpos_y", "subpos_z", "facing", "age", "wounds")
    ID_FIELD_NUMBER: _ClassVar[int]
    ISVALID_FIELD_NUMBER: _ClassVar[int]
    POS_X_FIELD_NUMBER: _ClassVar[int]
    POS_Y_FIELD_NUMBER: _ClassVar[int]
    POS_Z_FIELD_NUMBER: _ClassVar[int]
    RACE_FIELD_NUMBER: _ClassVar[int]
    PROFESSION_COLOR_FIELD_NUMBER: _ClassVar[int]
    FLAGS1_FIELD_NUMBER: _ClassVar[int]
    FLAGS2_FIELD_NUMBER: _ClassVar[int]
    FLAGS3_FIELD_NUMBER: _ClassVar[int]
    IS_SOLDIER_FIELD_NUMBER: _ClassVar[int]
    SIZE_INFO_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BLOOD_MAX_FIELD_NUMBER: _ClassVar[int]
    BLOOD_COUNT_FIELD_NUMBER: _ClassVar[int]
    APPEARANCE_FIELD_NUMBER: _ClassVar[int]
    PROFESSION_ID_FIELD_NUMBER: _ClassVar[int]
    NOBLE_POSITIONS_FIELD_NUMBER: _ClassVar[int]
    RIDER_ID_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_FIELD_NUMBER: _ClassVar[int]
    SUBPOS_X_FIELD_NUMBER: _ClassVar[int]
    SUBPOS_Y_FIELD_NUMBER: _ClassVar[int]
    SUBPOS_Z_FIELD_NUMBER: _ClassVar[int]
    FACING_FIELD_NUMBER: _ClassVar[int]
    AGE_FIELD_NUMBER: _ClassVar[int]
    WOUNDS_FIELD_NUMBER: _ClassVar[int]
    id: int
    isValid: bool
    pos_x: int
    pos_y: int
    pos_z: int
    race: MatPair
    profession_color: ColorDefinition
    flags1: int
    flags2: int
    flags3: int
    is_soldier: bool
    size_info: BodySizeInfo
    name: str
    blood_max: int
    blood_count: int
    appearance: UnitAppearance
    profession_id: int
    noble_positions: _containers.RepeatedScalarFieldContainer[str]
    rider_id: int
    inventory: _containers.RepeatedCompositeFieldContainer[InventoryItem]
    subpos_x: float
    subpos_y: float
    subpos_z: float
    facing: Coord
    age: int
    wounds: _containers.RepeatedCompositeFieldContainer[UnitWound]
    def __init__(self, id: _Optional[int] = ..., isValid: _Optional[bool] = ..., pos_x: _Optional[int] = ..., pos_y: _Optional[int] = ..., pos_z: _Optional[int] = ..., race: _Optional[_Union[MatPair, _Mapping]] = ..., profession_color: _Optional[_Union[ColorDefinition, _Mapping]] = ..., flags1: _Optional[int] = ..., flags2: _Optional[int] = ..., flags3: _Optional[int] = ..., is_soldier: _Optional[bool] = ..., size_info: _Optional[_Union[BodySizeInfo, _Mapping]] = ..., name: _Optional[str] = ..., blood_max: _Optional[int] = ..., blood_count: _Optional[int] = ..., appearance: _Optional[_Union[UnitAppearance, _Mapping]] = ..., profession_id: _Optional[int] = ..., noble_positions: _Optional[_Iterable[str]] = ..., rider_id: _Optional[int] = ..., inventory: _Optional[_Iterable[_Union[InventoryItem, _Mapping]]] = ..., subpos_x: _Optional[float] = ..., subpos_y: _Optional[float] = ..., subpos_z: _Optional[float] = ..., facing: _Optional[_Union[Coord, _Mapping]] = ..., age: _Optional[int] = ..., wounds: _Optional[_Iterable[_Union[UnitWound, _Mapping]]] = ...) -> None: ...

class UnitList(_message.Message):
    __slots__ = ("creature_list",)
    CREATURE_LIST_FIELD_NUMBER: _ClassVar[int]
    creature_list: _containers.RepeatedCompositeFieldContainer[UnitDefinition]
    def __init__(self, creature_list: _Optional[_Iterable[_Union[UnitDefinition, _Mapping]]] = ...) -> None: ...

class BlockRequest(_message.Message):
    __slots__ = ("blocks_needed", "min_x", "max_x", "min_y", "max_y", "min_z", "max_z", "force_reload")
    BLOCKS_NEEDED_FIELD_NUMBER: _ClassVar[int]
    MIN_X_FIELD_NUMBER: _ClassVar[int]
    MAX_X_FIELD_NUMBER: _ClassVar[int]
    MIN_Y_FIELD_NUMBER: _ClassVar[int]
    MAX_Y_FIELD_NUMBER: _ClassVar[int]
    MIN_Z_FIELD_NUMBER: _ClassVar[int]
    MAX_Z_FIELD_NUMBER: _ClassVar[int]
    FORCE_RELOAD_FIELD_NUMBER: _ClassVar[int]
    blocks_needed: int
    min_x: int
    max_x: int
    min_y: int
    max_y: int
    min_z: int
    max_z: int
    force_reload: bool
    def __init__(self, blocks_needed: _Optional[int] = ..., min_x: _Optional[int] = ..., max_x: _Optional[int] = ..., min_y: _Optional[int] = ..., max_y: _Optional[int] = ..., min_z: _Optional[int] = ..., max_z: _Optional[int] = ..., force_reload: _Optional[bool] = ...) -> None: ...

class BlockList(_message.Message):
    __slots__ = ("map_blocks", "map_x", "map_y", "engravings", "ocean_waves")
    MAP_BLOCKS_FIELD_NUMBER: _ClassVar[int]
    MAP_X_FIELD_NUMBER: _ClassVar[int]
    MAP_Y_FIELD_NUMBER: _ClassVar[int]
    ENGRAVINGS_FIELD_NUMBER: _ClassVar[int]
    OCEAN_WAVES_FIELD_NUMBER: _ClassVar[int]
    map_blocks: _containers.RepeatedCompositeFieldContainer[MapBlock]
    map_x: int
    map_y: int
    engravings: _containers.RepeatedCompositeFieldContainer[Engraving]
    ocean_waves: _containers.RepeatedCompositeFieldContainer[Wave]
    def __init__(self, map_blocks: _Optional[_Iterable[_Union[MapBlock, _Mapping]]] = ..., map_x: _Optional[int] = ..., map_y: _Optional[int] = ..., engravings: _Optional[_Iterable[_Union[Engraving, _Mapping]]] = ..., ocean_waves: _Optional[_Iterable[_Union[Wave, _Mapping]]] = ...) -> None: ...

class PlantDef(_message.Message):
    __slots__ = ("pos_x", "pos_y", "pos_z", "index")
    POS_X_FIELD_NUMBER: _ClassVar[int]
    POS_Y_FIELD_NUMBER: _ClassVar[int]
    POS_Z_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    pos_x: int
    pos_y: int
    pos_z: int
    index: int
    def __init__(self, pos_x: _Optional[int] = ..., pos_y: _Optional[int] = ..., pos_z: _Optional[int] = ..., index: _Optional[int] = ...) -> None: ...

class PlantList(_message.Message):
    __slots__ = ("plant_list",)
    PLANT_LIST_FIELD_NUMBER: _ClassVar[int]
    plant_list: _containers.RepeatedCompositeFieldContainer[PlantDef]
    def __init__(self, plant_list: _Optional[_Iterable[_Union[PlantDef, _Mapping]]] = ...) -> None: ...

class ViewInfo(_message.Message):
    __slots__ = ("view_pos_x", "view_pos_y", "view_pos_z", "view_size_x", "view_size_y", "cursor_pos_x", "cursor_pos_y", "cursor_pos_z", "follow_unit_id", "follow_item_id")
    VIEW_POS_X_FIELD_NUMBER: _ClassVar[int]
    VIEW_POS_Y_FIELD_NUMBER: _ClassVar[int]
    VIEW_POS_Z_FIELD_NUMBER: _ClassVar[int]
    VIEW_SIZE_X_FIELD_NUMBER: _ClassVar[int]
    VIEW_SIZE_Y_FIELD_NUMBER: _ClassVar[int]
    CURSOR_POS_X_FIELD_NUMBER: _ClassVar[int]
    CURSOR_POS_Y_FIELD_NUMBER: _ClassVar[int]
    CURSOR_POS_Z_FIELD_NUMBER: _ClassVar[int]
    FOLLOW_UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    FOLLOW_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    view_pos_x: int
    view_pos_y: int
    view_pos_z: int
    view_size_x: int
    view_size_y: int
    cursor_pos_x: int
    cursor_pos_y: int
    cursor_pos_z: int
    follow_unit_id: int
    follow_item_id: int
    def __init__(self, view_pos_x: _Optional[int] = ..., view_pos_y: _Optional[int] = ..., view_pos_z: _Optional[int] = ..., view_size_x: _Optional[int] = ..., view_size_y: _Optional[int] = ..., cursor_pos_x: _Optional[int] = ..., cursor_pos_y: _Optional[int] = ..., cursor_pos_z: _Optional[int] = ..., follow_unit_id: _Optional[int] = ..., follow_item_id: _Optional[int] = ...) -> None: ...

class MapInfo(_message.Message):
    __slots__ = ("block_size_x", "block_size_y", "block_size_z", "block_pos_x", "block_pos_y", "block_pos_z", "world_name", "world_name_english", "save_name")
    BLOCK_SIZE_X_FIELD_NUMBER: _ClassVar[int]
    BLOCK_SIZE_Y_FIELD_NUMBER: _ClassVar[int]
    BLOCK_SIZE_Z_FIELD_NUMBER: _ClassVar[int]
    BLOCK_POS_X_FIELD_NUMBER: _ClassVar[int]
    BLOCK_POS_Y_FIELD_NUMBER: _ClassVar[int]
    BLOCK_POS_Z_FIELD_NUMBER: _ClassVar[int]
    WORLD_NAME_FIELD_NUMBER: _ClassVar[int]
    WORLD_NAME_ENGLISH_FIELD_NUMBER: _ClassVar[int]
    SAVE_NAME_FIELD_NUMBER: _ClassVar[int]
    block_size_x: int
    block_size_y: int
    block_size_z: int
    block_pos_x: int
    block_pos_y: int
    block_pos_z: int
    world_name: str
    world_name_english: str
    save_name: str
    def __init__(self, block_size_x: _Optional[int] = ..., block_size_y: _Optional[int] = ..., block_size_z: _Optional[int] = ..., block_pos_x: _Optional[int] = ..., block_pos_y: _Optional[int] = ..., block_pos_z: _Optional[int] = ..., world_name: _Optional[str] = ..., world_name_english: _Optional[str] = ..., save_name: _Optional[str] = ...) -> None: ...

class Cloud(_message.Message):
    __slots__ = ("front", "cumulus", "cirrus", "stratus", "fog")
    FRONT_FIELD_NUMBER: _ClassVar[int]
    CUMULUS_FIELD_NUMBER: _ClassVar[int]
    CIRRUS_FIELD_NUMBER: _ClassVar[int]
    STRATUS_FIELD_NUMBER: _ClassVar[int]
    FOG_FIELD_NUMBER: _ClassVar[int]
    front: FrontType
    cumulus: CumulusType
    cirrus: bool
    stratus: StratusType
    fog: FogType
    def __init__(self, front: _Optional[_Union[FrontType, str]] = ..., cumulus: _Optional[_Union[CumulusType, str]] = ..., cirrus: _Optional[bool] = ..., stratus: _Optional[_Union[StratusType, str]] = ..., fog: _Optional[_Union[FogType, str]] = ...) -> None: ...

class WorldMap(_message.Message):
    __slots__ = ("world_width", "world_height", "name", "name_english", "elevation", "rainfall", "vegetation", "temperature", "evilness", "drainage", "volcanism", "savagery", "clouds", "salinity", "map_x", "map_y", "center_x", "center_y", "center_z", "cur_year", "cur_year_tick", "world_poles", "river_tiles", "water_elevation", "region_tiles")
    WORLD_WIDTH_FIELD_NUMBER: _ClassVar[int]
    WORLD_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    NAME_ENGLISH_FIELD_NUMBER: _ClassVar[int]
    ELEVATION_FIELD_NUMBER: _ClassVar[int]
    RAINFALL_FIELD_NUMBER: _ClassVar[int]
    VEGETATION_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    EVILNESS_FIELD_NUMBER: _ClassVar[int]
    DRAINAGE_FIELD_NUMBER: _ClassVar[int]
    VOLCANISM_FIELD_NUMBER: _ClassVar[int]
    SAVAGERY_FIELD_NUMBER: _ClassVar[int]
    CLOUDS_FIELD_NUMBER: _ClassVar[int]
    SALINITY_FIELD_NUMBER: _ClassVar[int]
    MAP_X_FIELD_NUMBER: _ClassVar[int]
    MAP_Y_FIELD_NUMBER: _ClassVar[int]
    CENTER_X_FIELD_NUMBER: _ClassVar[int]
    CENTER_Y_FIELD_NUMBER: _ClassVar[int]
    CENTER_Z_FIELD_NUMBER: _ClassVar[int]
    CUR_YEAR_FIELD_NUMBER: _ClassVar[int]
    CUR_YEAR_TICK_FIELD_NUMBER: _ClassVar[int]
    WORLD_POLES_FIELD_NUMBER: _ClassVar[int]
    RIVER_TILES_FIELD_NUMBER: _ClassVar[int]
    WATER_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    REGION_TILES_FIELD_NUMBER: _ClassVar[int]
    world_width: int
    world_height: int
    name: str
    name_english: str
    elevation: _containers.RepeatedScalarFieldContainer[int]
    rainfall: _containers.RepeatedScalarFieldContainer[int]
    vegetation: _containers.RepeatedScalarFieldContainer[int]
    temperature: _containers.RepeatedScalarFieldContainer[int]
    evilness: _containers.RepeatedScalarFieldContainer[int]
    drainage: _containers.RepeatedScalarFieldContainer[int]
    volcanism: _containers.RepeatedScalarFieldContainer[int]
    savagery: _containers.RepeatedScalarFieldContainer[int]
    clouds: _containers.RepeatedCompositeFieldContainer[Cloud]
    salinity: _containers.RepeatedScalarFieldContainer[int]
    map_x: int
    map_y: int
    center_x: int
    center_y: int
    center_z: int
    cur_year: int
    cur_year_tick: int
    world_poles: WorldPoles
    river_tiles: _containers.RepeatedCompositeFieldContainer[RiverTile]
    water_elevation: _containers.RepeatedScalarFieldContainer[int]
    region_tiles: _containers.RepeatedCompositeFieldContainer[RegionTile]
    def __init__(self, world_width: _Optional[int] = ..., world_height: _Optional[int] = ..., name: _Optional[str] = ..., name_english: _Optional[str] = ..., elevation: _Optional[_Iterable[int]] = ..., rainfall: _Optional[_Iterable[int]] = ..., vegetation: _Optional[_Iterable[int]] = ..., temperature: _Optional[_Iterable[int]] = ..., evilness: _Optional[_Iterable[int]] = ..., drainage: _Optional[_Iterable[int]] = ..., volcanism: _Optional[_Iterable[int]] = ..., savagery: _Optional[_Iterable[int]] = ..., clouds: _Optional[_Iterable[_Union[Cloud, _Mapping]]] = ..., salinity: _Optional[_Iterable[int]] = ..., map_x: _Optional[int] = ..., map_y: _Optional[int] = ..., center_x: _Optional[int] = ..., center_y: _Optional[int] = ..., center_z: _Optional[int] = ..., cur_year: _Optional[int] = ..., cur_year_tick: _Optional[int] = ..., world_poles: _Optional[_Union[WorldPoles, str]] = ..., river_tiles: _Optional[_Iterable[_Union[RiverTile, _Mapping]]] = ..., water_elevation: _Optional[_Iterable[int]] = ..., region_tiles: _Optional[_Iterable[_Union[RegionTile, _Mapping]]] = ...) -> None: ...

class SiteRealizationBuildingWall(_message.Message):
    __slots__ = ("start_x", "start_y", "start_z", "end_x", "end_y", "end_z")
    START_X_FIELD_NUMBER: _ClassVar[int]
    START_Y_FIELD_NUMBER: _ClassVar[int]
    START_Z_FIELD_NUMBER: _ClassVar[int]
    END_X_FIELD_NUMBER: _ClassVar[int]
    END_Y_FIELD_NUMBER: _ClassVar[int]
    END_Z_FIELD_NUMBER: _ClassVar[int]
    start_x: int
    start_y: int
    start_z: int
    end_x: int
    end_y: int
    end_z: int
    def __init__(self, start_x: _Optional[int] = ..., start_y: _Optional[int] = ..., start_z: _Optional[int] = ..., end_x: _Optional[int] = ..., end_y: _Optional[int] = ..., end_z: _Optional[int] = ...) -> None: ...

class SiteRealizationBuildingTower(_message.Message):
    __slots__ = ("roof_z", "round", "goblin")
    ROOF_Z_FIELD_NUMBER: _ClassVar[int]
    ROUND_FIELD_NUMBER: _ClassVar[int]
    GOBLIN_FIELD_NUMBER: _ClassVar[int]
    roof_z: int
    round: bool
    goblin: bool
    def __init__(self, roof_z: _Optional[int] = ..., round: _Optional[bool] = ..., goblin: _Optional[bool] = ...) -> None: ...

class TrenchSpoke(_message.Message):
    __slots__ = ("mound_start", "trench_start", "trench_end", "mound_end")
    MOUND_START_FIELD_NUMBER: _ClassVar[int]
    TRENCH_START_FIELD_NUMBER: _ClassVar[int]
    TRENCH_END_FIELD_NUMBER: _ClassVar[int]
    MOUND_END_FIELD_NUMBER: _ClassVar[int]
    mound_start: int
    trench_start: int
    trench_end: int
    mound_end: int
    def __init__(self, mound_start: _Optional[int] = ..., trench_start: _Optional[int] = ..., trench_end: _Optional[int] = ..., mound_end: _Optional[int] = ...) -> None: ...

class SiteRealizationBuildingTrenches(_message.Message):
    __slots__ = ("spokes",)
    SPOKES_FIELD_NUMBER: _ClassVar[int]
    spokes: _containers.RepeatedCompositeFieldContainer[TrenchSpoke]
    def __init__(self, spokes: _Optional[_Iterable[_Union[TrenchSpoke, _Mapping]]] = ...) -> None: ...

class SiteRealizationBuilding(_message.Message):
    __slots__ = ("id", "min_x", "min_y", "max_x", "max_y", "material", "wall_info", "tower_info", "trench_info", "type")
    ID_FIELD_NUMBER: _ClassVar[int]
    MIN_X_FIELD_NUMBER: _ClassVar[int]
    MIN_Y_FIELD_NUMBER: _ClassVar[int]
    MAX_X_FIELD_NUMBER: _ClassVar[int]
    MAX_Y_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    WALL_INFO_FIELD_NUMBER: _ClassVar[int]
    TOWER_INFO_FIELD_NUMBER: _ClassVar[int]
    TRENCH_INFO_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    id: int
    min_x: int
    min_y: int
    max_x: int
    max_y: int
    material: MatPair
    wall_info: SiteRealizationBuildingWall
    tower_info: SiteRealizationBuildingTower
    trench_info: SiteRealizationBuildingTrenches
    type: int
    def __init__(self, id: _Optional[int] = ..., min_x: _Optional[int] = ..., min_y: _Optional[int] = ..., max_x: _Optional[int] = ..., max_y: _Optional[int] = ..., material: _Optional[_Union[MatPair, _Mapping]] = ..., wall_info: _Optional[_Union[SiteRealizationBuildingWall, _Mapping]] = ..., tower_info: _Optional[_Union[SiteRealizationBuildingTower, _Mapping]] = ..., trench_info: _Optional[_Union[SiteRealizationBuildingTrenches, _Mapping]] = ..., type: _Optional[int] = ...) -> None: ...

class RegionTile(_message.Message):
    __slots__ = ("elevation", "rainfall", "vegetation", "temperature", "evilness", "drainage", "volcanism", "savagery", "salinity", "river_tiles", "water_elevation", "surface_material", "plant_materials", "buildings", "stone_materials", "tree_materials", "snow")
    ELEVATION_FIELD_NUMBER: _ClassVar[int]
    RAINFALL_FIELD_NUMBER: _ClassVar[int]
    VEGETATION_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    EVILNESS_FIELD_NUMBER: _ClassVar[int]
    DRAINAGE_FIELD_NUMBER: _ClassVar[int]
    VOLCANISM_FIELD_NUMBER: _ClassVar[int]
    SAVAGERY_FIELD_NUMBER: _ClassVar[int]
    SALINITY_FIELD_NUMBER: _ClassVar[int]
    RIVER_TILES_FIELD_NUMBER: _ClassVar[int]
    WATER_ELEVATION_FIELD_NUMBER: _ClassVar[int]
    SURFACE_MATERIAL_FIELD_NUMBER: _ClassVar[int]
    PLANT_MATERIALS_FIELD_NUMBER: _ClassVar[int]
    BUILDINGS_FIELD_NUMBER: _ClassVar[int]
    STONE_MATERIALS_FIELD_NUMBER: _ClassVar[int]
    TREE_MATERIALS_FIELD_NUMBER: _ClassVar[int]
    SNOW_FIELD_NUMBER: _ClassVar[int]
    elevation: int
    rainfall: int
    vegetation: int
    temperature: int
    evilness: int
    drainage: int
    volcanism: int
    savagery: int
    salinity: int
    river_tiles: RiverTile
    water_elevation: int
    surface_material: MatPair
    plant_materials: _containers.RepeatedCompositeFieldContainer[MatPair]
    buildings: _containers.RepeatedCompositeFieldContainer[SiteRealizationBuilding]
    stone_materials: _containers.RepeatedCompositeFieldContainer[MatPair]
    tree_materials: _containers.RepeatedCompositeFieldContainer[MatPair]
    snow: int
    def __init__(self, elevation: _Optional[int] = ..., rainfall: _Optional[int] = ..., vegetation: _Optional[int] = ..., temperature: _Optional[int] = ..., evilness: _Optional[int] = ..., drainage: _Optional[int] = ..., volcanism: _Optional[int] = ..., savagery: _Optional[int] = ..., salinity: _Optional[int] = ..., river_tiles: _Optional[_Union[RiverTile, _Mapping]] = ..., water_elevation: _Optional[int] = ..., surface_material: _Optional[_Union[MatPair, _Mapping]] = ..., plant_materials: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., buildings: _Optional[_Iterable[_Union[SiteRealizationBuilding, _Mapping]]] = ..., stone_materials: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., tree_materials: _Optional[_Iterable[_Union[MatPair, _Mapping]]] = ..., snow: _Optional[int] = ...) -> None: ...

class RegionMap(_message.Message):
    __slots__ = ("map_x", "map_y", "name", "name_english", "tiles")
    MAP_X_FIELD_NUMBER: _ClassVar[int]
    MAP_Y_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    NAME_ENGLISH_FIELD_NUMBER: _ClassVar[int]
    TILES_FIELD_NUMBER: _ClassVar[int]
    map_x: int
    map_y: int
    name: str
    name_english: str
    tiles: _containers.RepeatedCompositeFieldContainer[RegionTile]
    def __init__(self, map_x: _Optional[int] = ..., map_y: _Optional[int] = ..., name: _Optional[str] = ..., name_english: _Optional[str] = ..., tiles: _Optional[_Iterable[_Union[RegionTile, _Mapping]]] = ...) -> None: ...

class RegionMaps(_message.Message):
    __slots__ = ("world_maps", "region_maps")
    WORLD_MAPS_FIELD_NUMBER: _ClassVar[int]
    REGION_MAPS_FIELD_NUMBER: _ClassVar[int]
    world_maps: _containers.RepeatedCompositeFieldContainer[WorldMap]
    region_maps: _containers.RepeatedCompositeFieldContainer[RegionMap]
    def __init__(self, world_maps: _Optional[_Iterable[_Union[WorldMap, _Mapping]]] = ..., region_maps: _Optional[_Iterable[_Union[RegionMap, _Mapping]]] = ...) -> None: ...

class PatternDescriptor(_message.Message):
    __slots__ = ("id", "colors", "pattern")
    ID_FIELD_NUMBER: _ClassVar[int]
    COLORS_FIELD_NUMBER: _ClassVar[int]
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    id: str
    colors: _containers.RepeatedCompositeFieldContainer[ColorDefinition]
    pattern: PatternType
    def __init__(self, id: _Optional[str] = ..., colors: _Optional[_Iterable[_Union[ColorDefinition, _Mapping]]] = ..., pattern: _Optional[_Union[PatternType, str]] = ...) -> None: ...

class ColorModifierRaw(_message.Message):
    __slots__ = ("patterns", "body_part_id", "tissue_layer_id", "start_date", "end_date", "part")
    PATTERNS_FIELD_NUMBER: _ClassVar[int]
    BODY_PART_ID_FIELD_NUMBER: _ClassVar[int]
    TISSUE_LAYER_ID_FIELD_NUMBER: _ClassVar[int]
    START_DATE_FIELD_NUMBER: _ClassVar[int]
    END_DATE_FIELD_NUMBER: _ClassVar[int]
    PART_FIELD_NUMBER: _ClassVar[int]
    patterns: _containers.RepeatedCompositeFieldContainer[PatternDescriptor]
    body_part_id: _containers.RepeatedScalarFieldContainer[int]
    tissue_layer_id: _containers.RepeatedScalarFieldContainer[int]
    start_date: int
    end_date: int
    part: str
    def __init__(self, patterns: _Optional[_Iterable[_Union[PatternDescriptor, _Mapping]]] = ..., body_part_id: _Optional[_Iterable[int]] = ..., tissue_layer_id: _Optional[_Iterable[int]] = ..., start_date: _Optional[int] = ..., end_date: _Optional[int] = ..., part: _Optional[str] = ...) -> None: ...

class BodyPartLayerRaw(_message.Message):
    __slots__ = ("layer_name", "tissue_id", "layer_depth", "bp_modifiers")
    LAYER_NAME_FIELD_NUMBER: _ClassVar[int]
    TISSUE_ID_FIELD_NUMBER: _ClassVar[int]
    LAYER_DEPTH_FIELD_NUMBER: _ClassVar[int]
    BP_MODIFIERS_FIELD_NUMBER: _ClassVar[int]
    layer_name: str
    tissue_id: int
    layer_depth: int
    bp_modifiers: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, layer_name: _Optional[str] = ..., tissue_id: _Optional[int] = ..., layer_depth: _Optional[int] = ..., bp_modifiers: _Optional[_Iterable[int]] = ...) -> None: ...

class BodyPartRaw(_message.Message):
    __slots__ = ("token", "category", "parent", "flags", "layers", "relsize")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    PARENT_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    LAYERS_FIELD_NUMBER: _ClassVar[int]
    RELSIZE_FIELD_NUMBER: _ClassVar[int]
    token: str
    category: str
    parent: int
    flags: _containers.RepeatedScalarFieldContainer[bool]
    layers: _containers.RepeatedCompositeFieldContainer[BodyPartLayerRaw]
    relsize: int
    def __init__(self, token: _Optional[str] = ..., category: _Optional[str] = ..., parent: _Optional[int] = ..., flags: _Optional[_Iterable[bool]] = ..., layers: _Optional[_Iterable[_Union[BodyPartLayerRaw, _Mapping]]] = ..., relsize: _Optional[int] = ...) -> None: ...

class BpAppearanceModifier(_message.Message):
    __slots__ = ("type", "mod_min", "mod_max")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    MOD_MIN_FIELD_NUMBER: _ClassVar[int]
    MOD_MAX_FIELD_NUMBER: _ClassVar[int]
    type: str
    mod_min: int
    mod_max: int
    def __init__(self, type: _Optional[str] = ..., mod_min: _Optional[int] = ..., mod_max: _Optional[int] = ...) -> None: ...

class TissueRaw(_message.Message):
    __slots__ = ("id", "name", "material", "subordinate_to_tissue")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    SUBORDINATE_TO_TISSUE_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    material: MatPair
    subordinate_to_tissue: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., material: _Optional[_Union[MatPair, _Mapping]] = ..., subordinate_to_tissue: _Optional[str] = ...) -> None: ...

class CasteRaw(_message.Message):
    __slots__ = ("index", "caste_id", "caste_name", "baby_name", "child_name", "gender", "body_parts", "total_relsize", "modifiers", "modifier_idx", "part_idx", "layer_idx", "body_appearance_modifiers", "color_modifiers", "description", "adult_size")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    CASTE_ID_FIELD_NUMBER: _ClassVar[int]
    CASTE_NAME_FIELD_NUMBER: _ClassVar[int]
    BABY_NAME_FIELD_NUMBER: _ClassVar[int]
    CHILD_NAME_FIELD_NUMBER: _ClassVar[int]
    GENDER_FIELD_NUMBER: _ClassVar[int]
    BODY_PARTS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_RELSIZE_FIELD_NUMBER: _ClassVar[int]
    MODIFIERS_FIELD_NUMBER: _ClassVar[int]
    MODIFIER_IDX_FIELD_NUMBER: _ClassVar[int]
    PART_IDX_FIELD_NUMBER: _ClassVar[int]
    LAYER_IDX_FIELD_NUMBER: _ClassVar[int]
    BODY_APPEARANCE_MODIFIERS_FIELD_NUMBER: _ClassVar[int]
    COLOR_MODIFIERS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ADULT_SIZE_FIELD_NUMBER: _ClassVar[int]
    index: int
    caste_id: str
    caste_name: _containers.RepeatedScalarFieldContainer[str]
    baby_name: _containers.RepeatedScalarFieldContainer[str]
    child_name: _containers.RepeatedScalarFieldContainer[str]
    gender: int
    body_parts: _containers.RepeatedCompositeFieldContainer[BodyPartRaw]
    total_relsize: int
    modifiers: _containers.RepeatedCompositeFieldContainer[BpAppearanceModifier]
    modifier_idx: _containers.RepeatedScalarFieldContainer[int]
    part_idx: _containers.RepeatedScalarFieldContainer[int]
    layer_idx: _containers.RepeatedScalarFieldContainer[int]
    body_appearance_modifiers: _containers.RepeatedCompositeFieldContainer[BpAppearanceModifier]
    color_modifiers: _containers.RepeatedCompositeFieldContainer[ColorModifierRaw]
    description: str
    adult_size: int
    def __init__(self, index: _Optional[int] = ..., caste_id: _Optional[str] = ..., caste_name: _Optional[_Iterable[str]] = ..., baby_name: _Optional[_Iterable[str]] = ..., child_name: _Optional[_Iterable[str]] = ..., gender: _Optional[int] = ..., body_parts: _Optional[_Iterable[_Union[BodyPartRaw, _Mapping]]] = ..., total_relsize: _Optional[int] = ..., modifiers: _Optional[_Iterable[_Union[BpAppearanceModifier, _Mapping]]] = ..., modifier_idx: _Optional[_Iterable[int]] = ..., part_idx: _Optional[_Iterable[int]] = ..., layer_idx: _Optional[_Iterable[int]] = ..., body_appearance_modifiers: _Optional[_Iterable[_Union[BpAppearanceModifier, _Mapping]]] = ..., color_modifiers: _Optional[_Iterable[_Union[ColorModifierRaw, _Mapping]]] = ..., description: _Optional[str] = ..., adult_size: _Optional[int] = ...) -> None: ...

class CreatureRaw(_message.Message):
    __slots__ = ("index", "creature_id", "name", "general_baby_name", "general_child_name", "creature_tile", "creature_soldier_tile", "color", "adultsize", "caste", "tissues", "flags")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    CREATURE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    GENERAL_BABY_NAME_FIELD_NUMBER: _ClassVar[int]
    GENERAL_CHILD_NAME_FIELD_NUMBER: _ClassVar[int]
    CREATURE_TILE_FIELD_NUMBER: _ClassVar[int]
    CREATURE_SOLDIER_TILE_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    ADULTSIZE_FIELD_NUMBER: _ClassVar[int]
    CASTE_FIELD_NUMBER: _ClassVar[int]
    TISSUES_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    index: int
    creature_id: str
    name: _containers.RepeatedScalarFieldContainer[str]
    general_baby_name: _containers.RepeatedScalarFieldContainer[str]
    general_child_name: _containers.RepeatedScalarFieldContainer[str]
    creature_tile: int
    creature_soldier_tile: int
    color: ColorDefinition
    adultsize: int
    caste: _containers.RepeatedCompositeFieldContainer[CasteRaw]
    tissues: _containers.RepeatedCompositeFieldContainer[TissueRaw]
    flags: _containers.RepeatedScalarFieldContainer[bool]
    def __init__(self, index: _Optional[int] = ..., creature_id: _Optional[str] = ..., name: _Optional[_Iterable[str]] = ..., general_baby_name: _Optional[_Iterable[str]] = ..., general_child_name: _Optional[_Iterable[str]] = ..., creature_tile: _Optional[int] = ..., creature_soldier_tile: _Optional[int] = ..., color: _Optional[_Union[ColorDefinition, _Mapping]] = ..., adultsize: _Optional[int] = ..., caste: _Optional[_Iterable[_Union[CasteRaw, _Mapping]]] = ..., tissues: _Optional[_Iterable[_Union[TissueRaw, _Mapping]]] = ..., flags: _Optional[_Iterable[bool]] = ...) -> None: ...

class CreatureRawList(_message.Message):
    __slots__ = ("creature_raws",)
    CREATURE_RAWS_FIELD_NUMBER: _ClassVar[int]
    creature_raws: _containers.RepeatedCompositeFieldContainer[CreatureRaw]
    def __init__(self, creature_raws: _Optional[_Iterable[_Union[CreatureRaw, _Mapping]]] = ...) -> None: ...

class Army(_message.Message):
    __slots__ = ("id", "pos_x", "pos_y", "pos_z", "leader", "members", "flags")
    ID_FIELD_NUMBER: _ClassVar[int]
    POS_X_FIELD_NUMBER: _ClassVar[int]
    POS_Y_FIELD_NUMBER: _ClassVar[int]
    POS_Z_FIELD_NUMBER: _ClassVar[int]
    LEADER_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    id: int
    pos_x: int
    pos_y: int
    pos_z: int
    leader: UnitDefinition
    members: _containers.RepeatedCompositeFieldContainer[UnitDefinition]
    flags: int
    def __init__(self, id: _Optional[int] = ..., pos_x: _Optional[int] = ..., pos_y: _Optional[int] = ..., pos_z: _Optional[int] = ..., leader: _Optional[_Union[UnitDefinition, _Mapping]] = ..., members: _Optional[_Iterable[_Union[UnitDefinition, _Mapping]]] = ..., flags: _Optional[int] = ...) -> None: ...

class ArmyList(_message.Message):
    __slots__ = ("armies",)
    ARMIES_FIELD_NUMBER: _ClassVar[int]
    armies: _containers.RepeatedCompositeFieldContainer[Army]
    def __init__(self, armies: _Optional[_Iterable[_Union[Army, _Mapping]]] = ...) -> None: ...

class GrowthPrint(_message.Message):
    __slots__ = ("priority", "color", "timing_start", "timing_end", "tile")
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    TIMING_START_FIELD_NUMBER: _ClassVar[int]
    TIMING_END_FIELD_NUMBER: _ClassVar[int]
    TILE_FIELD_NUMBER: _ClassVar[int]
    priority: int
    color: int
    timing_start: int
    timing_end: int
    tile: int
    def __init__(self, priority: _Optional[int] = ..., color: _Optional[int] = ..., timing_start: _Optional[int] = ..., timing_end: _Optional[int] = ..., tile: _Optional[int] = ...) -> None: ...

class TreeGrowth(_message.Message):
    __slots__ = ("index", "id", "name", "mat", "prints", "timing_start", "timing_end", "twigs", "light_branches", "heavy_branches", "trunk", "roots", "cap", "sapling", "trunk_height_start", "trunk_height_end")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MAT_FIELD_NUMBER: _ClassVar[int]
    PRINTS_FIELD_NUMBER: _ClassVar[int]
    TIMING_START_FIELD_NUMBER: _ClassVar[int]
    TIMING_END_FIELD_NUMBER: _ClassVar[int]
    TWIGS_FIELD_NUMBER: _ClassVar[int]
    LIGHT_BRANCHES_FIELD_NUMBER: _ClassVar[int]
    HEAVY_BRANCHES_FIELD_NUMBER: _ClassVar[int]
    TRUNK_FIELD_NUMBER: _ClassVar[int]
    ROOTS_FIELD_NUMBER: _ClassVar[int]
    CAP_FIELD_NUMBER: _ClassVar[int]
    SAPLING_FIELD_NUMBER: _ClassVar[int]
    TRUNK_HEIGHT_START_FIELD_NUMBER: _ClassVar[int]
    TRUNK_HEIGHT_END_FIELD_NUMBER: _ClassVar[int]
    index: int
    id: str
    name: str
    mat: MatPair
    prints: _containers.RepeatedCompositeFieldContainer[GrowthPrint]
    timing_start: int
    timing_end: int
    twigs: bool
    light_branches: bool
    heavy_branches: bool
    trunk: bool
    roots: bool
    cap: bool
    sapling: bool
    trunk_height_start: int
    trunk_height_end: int
    def __init__(self, index: _Optional[int] = ..., id: _Optional[str] = ..., name: _Optional[str] = ..., mat: _Optional[_Union[MatPair, _Mapping]] = ..., prints: _Optional[_Iterable[_Union[GrowthPrint, _Mapping]]] = ..., timing_start: _Optional[int] = ..., timing_end: _Optional[int] = ..., twigs: _Optional[bool] = ..., light_branches: _Optional[bool] = ..., heavy_branches: _Optional[bool] = ..., trunk: _Optional[bool] = ..., roots: _Optional[bool] = ..., cap: _Optional[bool] = ..., sapling: _Optional[bool] = ..., trunk_height_start: _Optional[int] = ..., trunk_height_end: _Optional[int] = ...) -> None: ...

class PlantRaw(_message.Message):
    __slots__ = ("index", "id", "name", "growths", "tile")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    GROWTHS_FIELD_NUMBER: _ClassVar[int]
    TILE_FIELD_NUMBER: _ClassVar[int]
    index: int
    id: str
    name: str
    growths: _containers.RepeatedCompositeFieldContainer[TreeGrowth]
    tile: int
    def __init__(self, index: _Optional[int] = ..., id: _Optional[str] = ..., name: _Optional[str] = ..., growths: _Optional[_Iterable[_Union[TreeGrowth, _Mapping]]] = ..., tile: _Optional[int] = ...) -> None: ...

class PlantRawList(_message.Message):
    __slots__ = ("plant_raws",)
    PLANT_RAWS_FIELD_NUMBER: _ClassVar[int]
    plant_raws: _containers.RepeatedCompositeFieldContainer[PlantRaw]
    def __init__(self, plant_raws: _Optional[_Iterable[_Union[PlantRaw, _Mapping]]] = ...) -> None: ...

class ScreenTile(_message.Message):
    __slots__ = ("character", "foreground", "background")
    CHARACTER_FIELD_NUMBER: _ClassVar[int]
    FOREGROUND_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    character: int
    foreground: int
    background: int
    def __init__(self, character: _Optional[int] = ..., foreground: _Optional[int] = ..., background: _Optional[int] = ...) -> None: ...

class ScreenCapture(_message.Message):
    __slots__ = ("width", "height", "tiles")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    TILES_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    tiles: _containers.RepeatedCompositeFieldContainer[ScreenTile]
    def __init__(self, width: _Optional[int] = ..., height: _Optional[int] = ..., tiles: _Optional[_Iterable[_Union[ScreenTile, _Mapping]]] = ...) -> None: ...

class KeyboardEvent(_message.Message):
    __slots__ = ("type", "which", "state", "scancode", "sym", "mod", "unicode")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    WHICH_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    SCANCODE_FIELD_NUMBER: _ClassVar[int]
    SYM_FIELD_NUMBER: _ClassVar[int]
    MOD_FIELD_NUMBER: _ClassVar[int]
    UNICODE_FIELD_NUMBER: _ClassVar[int]
    type: int
    which: int
    state: int
    scancode: int
    sym: int
    mod: int
    unicode: int
    def __init__(self, type: _Optional[int] = ..., which: _Optional[int] = ..., state: _Optional[int] = ..., scancode: _Optional[int] = ..., sym: _Optional[int] = ..., mod: _Optional[int] = ..., unicode: _Optional[int] = ...) -> None: ...

class DigCommand(_message.Message):
    __slots__ = ("designation", "locations")
    DESIGNATION_FIELD_NUMBER: _ClassVar[int]
    LOCATIONS_FIELD_NUMBER: _ClassVar[int]
    designation: TileDigDesignation
    locations: _containers.RepeatedCompositeFieldContainer[Coord]
    def __init__(self, designation: _Optional[_Union[TileDigDesignation, str]] = ..., locations: _Optional[_Iterable[_Union[Coord, _Mapping]]] = ...) -> None: ...

class SingleBool(_message.Message):
    __slots__ = ("Value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    Value: bool
    def __init__(self, Value: _Optional[bool] = ...) -> None: ...

class VersionInfo(_message.Message):
    __slots__ = ("dwarf_fortress_version", "dfhack_version", "remote_fortress_reader_version")
    DWARF_FORTRESS_VERSION_FIELD_NUMBER: _ClassVar[int]
    DFHACK_VERSION_FIELD_NUMBER: _ClassVar[int]
    REMOTE_FORTRESS_READER_VERSION_FIELD_NUMBER: _ClassVar[int]
    dwarf_fortress_version: str
    dfhack_version: str
    remote_fortress_reader_version: str
    def __init__(self, dwarf_fortress_version: _Optional[str] = ..., dfhack_version: _Optional[str] = ..., remote_fortress_reader_version: _Optional[str] = ...) -> None: ...

class ListRequest(_message.Message):
    __slots__ = ("list_start", "list_end")
    LIST_START_FIELD_NUMBER: _ClassVar[int]
    LIST_END_FIELD_NUMBER: _ClassVar[int]
    list_start: int
    list_end: int
    def __init__(self, list_start: _Optional[int] = ..., list_end: _Optional[int] = ...) -> None: ...

class Report(_message.Message):
    __slots__ = ("type", "text", "color", "duration", "continuation", "unconscious", "announcement", "repeat_count", "pos", "id", "year", "time")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    CONTINUATION_FIELD_NUMBER: _ClassVar[int]
    UNCONSCIOUS_FIELD_NUMBER: _ClassVar[int]
    ANNOUNCEMENT_FIELD_NUMBER: _ClassVar[int]
    REPEAT_COUNT_FIELD_NUMBER: _ClassVar[int]
    POS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    YEAR_FIELD_NUMBER: _ClassVar[int]
    TIME_FIELD_NUMBER: _ClassVar[int]
    type: int
    text: str
    color: ColorDefinition
    duration: int
    continuation: bool
    unconscious: bool
    announcement: bool
    repeat_count: int
    pos: Coord
    id: int
    year: int
    time: int
    def __init__(self, type: _Optional[int] = ..., text: _Optional[str] = ..., color: _Optional[_Union[ColorDefinition, _Mapping]] = ..., duration: _Optional[int] = ..., continuation: _Optional[bool] = ..., unconscious: _Optional[bool] = ..., announcement: _Optional[bool] = ..., repeat_count: _Optional[int] = ..., pos: _Optional[_Union[Coord, _Mapping]] = ..., id: _Optional[int] = ..., year: _Optional[int] = ..., time: _Optional[int] = ...) -> None: ...

class Status(_message.Message):
    __slots__ = ("reports",)
    REPORTS_FIELD_NUMBER: _ClassVar[int]
    reports: _containers.RepeatedCompositeFieldContainer[Report]
    def __init__(self, reports: _Optional[_Iterable[_Union[Report, _Mapping]]] = ...) -> None: ...

class ShapeDescriptior(_message.Message):
    __slots__ = ("id", "tile")
    ID_FIELD_NUMBER: _ClassVar[int]
    TILE_FIELD_NUMBER: _ClassVar[int]
    id: str
    tile: int
    def __init__(self, id: _Optional[str] = ..., tile: _Optional[int] = ...) -> None: ...

class Language(_message.Message):
    __slots__ = ("shapes",)
    SHAPES_FIELD_NUMBER: _ClassVar[int]
    shapes: _containers.RepeatedCompositeFieldContainer[ShapeDescriptior]
    def __init__(self, shapes: _Optional[_Iterable[_Union[ShapeDescriptior, _Mapping]]] = ...) -> None: ...

class ItemImprovement(_message.Message):
    __slots__ = ("material", "shape", "specific_type", "image", "type")
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    SHAPE_FIELD_NUMBER: _ClassVar[int]
    SPECIFIC_TYPE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    material: MatPair
    shape: int
    specific_type: int
    image: ArtImage
    type: int
    def __init__(self, material: _Optional[_Union[MatPair, _Mapping]] = ..., shape: _Optional[int] = ..., specific_type: _Optional[int] = ..., image: _Optional[_Union[ArtImage, _Mapping]] = ..., type: _Optional[int] = ...) -> None: ...

class ArtImageElement(_message.Message):
    __slots__ = ("count", "type", "creature_item", "material", "id")
    COUNT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CREATURE_ITEM_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    count: int
    type: ArtImageElementType
    creature_item: MatPair
    material: MatPair
    id: int
    def __init__(self, count: _Optional[int] = ..., type: _Optional[_Union[ArtImageElementType, str]] = ..., creature_item: _Optional[_Union[MatPair, _Mapping]] = ..., material: _Optional[_Union[MatPair, _Mapping]] = ..., id: _Optional[int] = ...) -> None: ...

class ArtImageProperty(_message.Message):
    __slots__ = ("subject", "object", "verb", "type")
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    OBJECT_FIELD_NUMBER: _ClassVar[int]
    VERB_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    subject: int
    object: int
    verb: ArtImageVerb
    type: ArtImagePropertyType
    def __init__(self, subject: _Optional[int] = ..., object: _Optional[int] = ..., verb: _Optional[_Union[ArtImageVerb, str]] = ..., type: _Optional[_Union[ArtImagePropertyType, str]] = ...) -> None: ...

class ArtImage(_message.Message):
    __slots__ = ("elements", "id", "properties")
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    elements: _containers.RepeatedCompositeFieldContainer[ArtImageElement]
    id: MatPair
    properties: _containers.RepeatedCompositeFieldContainer[ArtImageProperty]
    def __init__(self, elements: _Optional[_Iterable[_Union[ArtImageElement, _Mapping]]] = ..., id: _Optional[_Union[MatPair, _Mapping]] = ..., properties: _Optional[_Iterable[_Union[ArtImageProperty, _Mapping]]] = ...) -> None: ...

class Engraving(_message.Message):
    __slots__ = ("pos", "quality", "tile", "image", "floor", "west", "east", "north", "south", "hidden", "northwest", "northeast", "southwest", "southeast")
    POS_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    TILE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    FLOOR_FIELD_NUMBER: _ClassVar[int]
    WEST_FIELD_NUMBER: _ClassVar[int]
    EAST_FIELD_NUMBER: _ClassVar[int]
    NORTH_FIELD_NUMBER: _ClassVar[int]
    SOUTH_FIELD_NUMBER: _ClassVar[int]
    HIDDEN_FIELD_NUMBER: _ClassVar[int]
    NORTHWEST_FIELD_NUMBER: _ClassVar[int]
    NORTHEAST_FIELD_NUMBER: _ClassVar[int]
    SOUTHWEST_FIELD_NUMBER: _ClassVar[int]
    SOUTHEAST_FIELD_NUMBER: _ClassVar[int]
    pos: Coord
    quality: int
    tile: int
    image: ArtImage
    floor: bool
    west: bool
    east: bool
    north: bool
    south: bool
    hidden: bool
    northwest: bool
    northeast: bool
    southwest: bool
    southeast: bool
    def __init__(self, pos: _Optional[_Union[Coord, _Mapping]] = ..., quality: _Optional[int] = ..., tile: _Optional[int] = ..., image: _Optional[_Union[ArtImage, _Mapping]] = ..., floor: _Optional[bool] = ..., west: _Optional[bool] = ..., east: _Optional[bool] = ..., north: _Optional[bool] = ..., south: _Optional[bool] = ..., hidden: _Optional[bool] = ..., northwest: _Optional[bool] = ..., northeast: _Optional[bool] = ..., southwest: _Optional[bool] = ..., southeast: _Optional[bool] = ...) -> None: ...

class FlowInfo(_message.Message):
    __slots__ = ("index", "type", "density", "pos", "dest", "expanding", "reuse", "guide_id", "material", "item", "dead", "fast", "creeping")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    DENSITY_FIELD_NUMBER: _ClassVar[int]
    POS_FIELD_NUMBER: _ClassVar[int]
    DEST_FIELD_NUMBER: _ClassVar[int]
    EXPANDING_FIELD_NUMBER: _ClassVar[int]
    REUSE_FIELD_NUMBER: _ClassVar[int]
    GUIDE_ID_FIELD_NUMBER: _ClassVar[int]
    MATERIAL_FIELD_NUMBER: _ClassVar[int]
    ITEM_FIELD_NUMBER: _ClassVar[int]
    DEAD_FIELD_NUMBER: _ClassVar[int]
    FAST_FIELD_NUMBER: _ClassVar[int]
    CREEPING_FIELD_NUMBER: _ClassVar[int]
    index: int
    type: FlowType
    density: int
    pos: Coord
    dest: Coord
    expanding: bool
    reuse: bool
    guide_id: int
    material: MatPair
    item: MatPair
    dead: bool
    fast: bool
    creeping: bool
    def __init__(self, index: _Optional[int] = ..., type: _Optional[_Union[FlowType, str]] = ..., density: _Optional[int] = ..., pos: _Optional[_Union[Coord, _Mapping]] = ..., dest: _Optional[_Union[Coord, _Mapping]] = ..., expanding: _Optional[bool] = ..., reuse: _Optional[bool] = ..., guide_id: _Optional[int] = ..., material: _Optional[_Union[MatPair, _Mapping]] = ..., item: _Optional[_Union[MatPair, _Mapping]] = ..., dead: _Optional[bool] = ..., fast: _Optional[bool] = ..., creeping: _Optional[bool] = ...) -> None: ...

class Wave(_message.Message):
    __slots__ = ("dest", "pos")
    DEST_FIELD_NUMBER: _ClassVar[int]
    POS_FIELD_NUMBER: _ClassVar[int]
    dest: Coord
    pos: Coord
    def __init__(self, dest: _Optional[_Union[Coord, _Mapping]] = ..., pos: _Optional[_Union[Coord, _Mapping]] = ...) -> None: ...
