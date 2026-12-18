from . import RemoteFortressReader_pb2 as _RemoteFortressReader_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AdvmodeMenu(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    Default: _ClassVar[AdvmodeMenu]
    Look: _ClassVar[AdvmodeMenu]
    ConversationAddress: _ClassVar[AdvmodeMenu]
    ConversationSelect: _ClassVar[AdvmodeMenu]
    ConversationSpeak: _ClassVar[AdvmodeMenu]
    Inventory: _ClassVar[AdvmodeMenu]
    Drop: _ClassVar[AdvmodeMenu]
    ThrowItem: _ClassVar[AdvmodeMenu]
    Wear: _ClassVar[AdvmodeMenu]
    Remove: _ClassVar[AdvmodeMenu]
    Interact: _ClassVar[AdvmodeMenu]
    Put: _ClassVar[AdvmodeMenu]
    PutContainer: _ClassVar[AdvmodeMenu]
    Eat: _ClassVar[AdvmodeMenu]
    ThrowAim: _ClassVar[AdvmodeMenu]
    Fire: _ClassVar[AdvmodeMenu]
    Get: _ClassVar[AdvmodeMenu]
    Unk17: _ClassVar[AdvmodeMenu]
    CombatPrefs: _ClassVar[AdvmodeMenu]
    Companions: _ClassVar[AdvmodeMenu]
    MovementPrefs: _ClassVar[AdvmodeMenu]
    SpeedPrefs: _ClassVar[AdvmodeMenu]
    InteractAction: _ClassVar[AdvmodeMenu]
    MoveCarefully: _ClassVar[AdvmodeMenu]
    Announcements: _ClassVar[AdvmodeMenu]
    UseBuilding: _ClassVar[AdvmodeMenu]
    Travel: _ClassVar[AdvmodeMenu]
    Unk27: _ClassVar[AdvmodeMenu]
    Unk28: _ClassVar[AdvmodeMenu]
    SleepConfirm: _ClassVar[AdvmodeMenu]
    SelectInteractionTarget: _ClassVar[AdvmodeMenu]
    Unk31: _ClassVar[AdvmodeMenu]
    Unk32: _ClassVar[AdvmodeMenu]
    FallAction: _ClassVar[AdvmodeMenu]
    ViewTracks: _ClassVar[AdvmodeMenu]
    Jump: _ClassVar[AdvmodeMenu]
    Unk36: _ClassVar[AdvmodeMenu]
    AttackConfirm: _ClassVar[AdvmodeMenu]
    AttackType: _ClassVar[AdvmodeMenu]
    AttackBodypart: _ClassVar[AdvmodeMenu]
    AttackStrike: _ClassVar[AdvmodeMenu]
    Unk41: _ClassVar[AdvmodeMenu]
    Unk42: _ClassVar[AdvmodeMenu]
    DodgeDirection: _ClassVar[AdvmodeMenu]
    Unk44: _ClassVar[AdvmodeMenu]
    Unk45: _ClassVar[AdvmodeMenu]
    Build: _ClassVar[AdvmodeMenu]

class CarefulMovementType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEFAULT_MOVEMENT: _ClassVar[CarefulMovementType]
    RELEASE_ITEM_HOLD: _ClassVar[CarefulMovementType]
    RELEASE_TILE_HOLD: _ClassVar[CarefulMovementType]
    ATTACK_CREATURE: _ClassVar[CarefulMovementType]
    HOLD_TILE: _ClassVar[CarefulMovementType]
    MOVE: _ClassVar[CarefulMovementType]
    CLIMB: _ClassVar[CarefulMovementType]
    HOLD_ITEM: _ClassVar[CarefulMovementType]
    BUILDING_INTERACT: _ClassVar[CarefulMovementType]
    ITEM_INTERACT: _ClassVar[CarefulMovementType]
    ITEM_INTERACT_GUIDE: _ClassVar[CarefulMovementType]
    ITEM_INTERACT_RIDE: _ClassVar[CarefulMovementType]
    ITEM_INTERACT_PUSH: _ClassVar[CarefulMovementType]

class MiscMoveType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SET_CLIMB: _ClassVar[MiscMoveType]
    SET_STAND: _ClassVar[MiscMoveType]
    SET_CANCEL: _ClassVar[MiscMoveType]
Default: AdvmodeMenu
Look: AdvmodeMenu
ConversationAddress: AdvmodeMenu
ConversationSelect: AdvmodeMenu
ConversationSpeak: AdvmodeMenu
Inventory: AdvmodeMenu
Drop: AdvmodeMenu
ThrowItem: AdvmodeMenu
Wear: AdvmodeMenu
Remove: AdvmodeMenu
Interact: AdvmodeMenu
Put: AdvmodeMenu
PutContainer: AdvmodeMenu
Eat: AdvmodeMenu
ThrowAim: AdvmodeMenu
Fire: AdvmodeMenu
Get: AdvmodeMenu
Unk17: AdvmodeMenu
CombatPrefs: AdvmodeMenu
Companions: AdvmodeMenu
MovementPrefs: AdvmodeMenu
SpeedPrefs: AdvmodeMenu
InteractAction: AdvmodeMenu
MoveCarefully: AdvmodeMenu
Announcements: AdvmodeMenu
UseBuilding: AdvmodeMenu
Travel: AdvmodeMenu
Unk27: AdvmodeMenu
Unk28: AdvmodeMenu
SleepConfirm: AdvmodeMenu
SelectInteractionTarget: AdvmodeMenu
Unk31: AdvmodeMenu
Unk32: AdvmodeMenu
FallAction: AdvmodeMenu
ViewTracks: AdvmodeMenu
Jump: AdvmodeMenu
Unk36: AdvmodeMenu
AttackConfirm: AdvmodeMenu
AttackType: AdvmodeMenu
AttackBodypart: AdvmodeMenu
AttackStrike: AdvmodeMenu
Unk41: AdvmodeMenu
Unk42: AdvmodeMenu
DodgeDirection: AdvmodeMenu
Unk44: AdvmodeMenu
Unk45: AdvmodeMenu
Build: AdvmodeMenu
DEFAULT_MOVEMENT: CarefulMovementType
RELEASE_ITEM_HOLD: CarefulMovementType
RELEASE_TILE_HOLD: CarefulMovementType
ATTACK_CREATURE: CarefulMovementType
HOLD_TILE: CarefulMovementType
MOVE: CarefulMovementType
CLIMB: CarefulMovementType
HOLD_ITEM: CarefulMovementType
BUILDING_INTERACT: CarefulMovementType
ITEM_INTERACT: CarefulMovementType
ITEM_INTERACT_GUIDE: CarefulMovementType
ITEM_INTERACT_RIDE: CarefulMovementType
ITEM_INTERACT_PUSH: CarefulMovementType
SET_CLIMB: MiscMoveType
SET_STAND: MiscMoveType
SET_CANCEL: MiscMoveType

class MoveCommandParams(_message.Message):
    __slots__ = ("direction",)
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    direction: _RemoteFortressReader_pb2.Coord
    def __init__(self, direction: _Optional[_Union[_RemoteFortressReader_pb2.Coord, _Mapping]] = ...) -> None: ...

class MovementOption(_message.Message):
    __slots__ = ("dest", "source", "grab", "movement_type")
    DEST_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    GRAB_FIELD_NUMBER: _ClassVar[int]
    MOVEMENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    dest: _RemoteFortressReader_pb2.Coord
    source: _RemoteFortressReader_pb2.Coord
    grab: _RemoteFortressReader_pb2.Coord
    movement_type: CarefulMovementType
    def __init__(self, dest: _Optional[_Union[_RemoteFortressReader_pb2.Coord, _Mapping]] = ..., source: _Optional[_Union[_RemoteFortressReader_pb2.Coord, _Mapping]] = ..., grab: _Optional[_Union[_RemoteFortressReader_pb2.Coord, _Mapping]] = ..., movement_type: _Optional[_Union[CarefulMovementType, str]] = ...) -> None: ...

class MenuContents(_message.Message):
    __slots__ = ("current_menu", "movements")
    CURRENT_MENU_FIELD_NUMBER: _ClassVar[int]
    MOVEMENTS_FIELD_NUMBER: _ClassVar[int]
    current_menu: AdvmodeMenu
    movements: _containers.RepeatedCompositeFieldContainer[MovementOption]
    def __init__(self, current_menu: _Optional[_Union[AdvmodeMenu, str]] = ..., movements: _Optional[_Iterable[_Union[MovementOption, _Mapping]]] = ...) -> None: ...

class MiscMoveParams(_message.Message):
    __slots__ = ("type",)
    TYPE_FIELD_NUMBER: _ClassVar[int]
    type: MiscMoveType
    def __init__(self, type: _Optional[_Union[MiscMoveType, str]] = ...) -> None: ...
