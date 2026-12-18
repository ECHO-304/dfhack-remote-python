from . import ui_sidebar_mode_pb2 as _ui_sidebar_mode_pb2
from . import RemoteFortressReader_pb2 as _RemoteFortressReader_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BuildCategory(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NotCategory: _ClassVar[BuildCategory]
    SiegeEngines: _ClassVar[BuildCategory]
    Traps: _ClassVar[BuildCategory]
    Workshops: _ClassVar[BuildCategory]
    Furnaces: _ClassVar[BuildCategory]
    Constructions: _ClassVar[BuildCategory]
    MachineComponents: _ClassVar[BuildCategory]
    Track: _ClassVar[BuildCategory]

class MenuAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MenuNone: _ClassVar[MenuAction]
    MenuSelect: _ClassVar[MenuAction]
    MenuCancel: _ClassVar[MenuAction]
    MenuSelectAll: _ClassVar[MenuAction]

class BuildSelectorStage(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    StageNoMat: _ClassVar[BuildSelectorStage]
    StagePlace: _ClassVar[BuildSelectorStage]
    StageItemSelect: _ClassVar[BuildSelectorStage]
NotCategory: BuildCategory
SiegeEngines: BuildCategory
Traps: BuildCategory
Workshops: BuildCategory
Furnaces: BuildCategory
Constructions: BuildCategory
MachineComponents: BuildCategory
Track: BuildCategory
MenuNone: MenuAction
MenuSelect: MenuAction
MenuCancel: MenuAction
MenuSelectAll: MenuAction
StageNoMat: BuildSelectorStage
StagePlace: BuildSelectorStage
StageItemSelect: BuildSelectorStage

class SidebarState(_message.Message):
    __slots__ = ("mode", "menu_items", "build_selector")
    MODE_FIELD_NUMBER: _ClassVar[int]
    MENU_ITEMS_FIELD_NUMBER: _ClassVar[int]
    BUILD_SELECTOR_FIELD_NUMBER: _ClassVar[int]
    mode: _ui_sidebar_mode_pb2.ui_sidebar_mode
    menu_items: _containers.RepeatedCompositeFieldContainer[MenuItem]
    build_selector: BuildSelector
    def __init__(self, mode: _Optional[_Union[_ui_sidebar_mode_pb2.ui_sidebar_mode, str]] = ..., menu_items: _Optional[_Iterable[_Union[MenuItem, _Mapping]]] = ..., build_selector: _Optional[_Union[BuildSelector, _Mapping]] = ...) -> None: ...

class MenuItem(_message.Message):
    __slots__ = ("building_type", "existing_count", "build_category")
    BUILDING_TYPE_FIELD_NUMBER: _ClassVar[int]
    EXISTING_COUNT_FIELD_NUMBER: _ClassVar[int]
    BUILD_CATEGORY_FIELD_NUMBER: _ClassVar[int]
    building_type: _RemoteFortressReader_pb2.BuildingType
    existing_count: int
    build_category: BuildCategory
    def __init__(self, building_type: _Optional[_Union[_RemoteFortressReader_pb2.BuildingType, _Mapping]] = ..., existing_count: _Optional[int] = ..., build_category: _Optional[_Union[BuildCategory, str]] = ...) -> None: ...

class SidebarCommand(_message.Message):
    __slots__ = ("mode", "menu_index", "action", "selection_coord")
    MODE_FIELD_NUMBER: _ClassVar[int]
    MENU_INDEX_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    SELECTION_COORD_FIELD_NUMBER: _ClassVar[int]
    mode: _ui_sidebar_mode_pb2.ui_sidebar_mode
    menu_index: int
    action: MenuAction
    selection_coord: _RemoteFortressReader_pb2.Coord
    def __init__(self, mode: _Optional[_Union[_ui_sidebar_mode_pb2.ui_sidebar_mode, str]] = ..., menu_index: _Optional[int] = ..., action: _Optional[_Union[MenuAction, str]] = ..., selection_coord: _Optional[_Union[_RemoteFortressReader_pb2.Coord, _Mapping]] = ...) -> None: ...

class BuiildReqChoice(_message.Message):
    __slots__ = ("distance", "name", "num_candidates", "used_count")
    DISTANCE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    NUM_CANDIDATES_FIELD_NUMBER: _ClassVar[int]
    USED_COUNT_FIELD_NUMBER: _ClassVar[int]
    distance: int
    name: str
    num_candidates: int
    used_count: int
    def __init__(self, distance: _Optional[int] = ..., name: _Optional[str] = ..., num_candidates: _Optional[int] = ..., used_count: _Optional[int] = ...) -> None: ...

class BuildItemReq(_message.Message):
    __slots__ = ("count_required", "count_max", "count_provided")
    COUNT_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    COUNT_MAX_FIELD_NUMBER: _ClassVar[int]
    COUNT_PROVIDED_FIELD_NUMBER: _ClassVar[int]
    count_required: int
    count_max: int
    count_provided: int
    def __init__(self, count_required: _Optional[int] = ..., count_max: _Optional[int] = ..., count_provided: _Optional[int] = ...) -> None: ...

class BuildSelector(_message.Message):
    __slots__ = ("building_type", "stage", "choices", "sel_index", "requirements", "req_index", "errors", "radius_x_low", "radius_y_low", "radius_x_high", "radius_y_high", "cursor", "tiles")
    BUILDING_TYPE_FIELD_NUMBER: _ClassVar[int]
    STAGE_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    SEL_INDEX_FIELD_NUMBER: _ClassVar[int]
    REQUIREMENTS_FIELD_NUMBER: _ClassVar[int]
    REQ_INDEX_FIELD_NUMBER: _ClassVar[int]
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    RADIUS_X_LOW_FIELD_NUMBER: _ClassVar[int]
    RADIUS_Y_LOW_FIELD_NUMBER: _ClassVar[int]
    RADIUS_X_HIGH_FIELD_NUMBER: _ClassVar[int]
    RADIUS_Y_HIGH_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    TILES_FIELD_NUMBER: _ClassVar[int]
    building_type: _RemoteFortressReader_pb2.BuildingType
    stage: BuildSelectorStage
    choices: _containers.RepeatedCompositeFieldContainer[BuiildReqChoice]
    sel_index: int
    requirements: _containers.RepeatedCompositeFieldContainer[BuildItemReq]
    req_index: int
    errors: _containers.RepeatedScalarFieldContainer[str]
    radius_x_low: int
    radius_y_low: int
    radius_x_high: int
    radius_y_high: int
    cursor: _RemoteFortressReader_pb2.Coord
    tiles: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, building_type: _Optional[_Union[_RemoteFortressReader_pb2.BuildingType, _Mapping]] = ..., stage: _Optional[_Union[BuildSelectorStage, str]] = ..., choices: _Optional[_Iterable[_Union[BuiildReqChoice, _Mapping]]] = ..., sel_index: _Optional[int] = ..., requirements: _Optional[_Iterable[_Union[BuildItemReq, _Mapping]]] = ..., req_index: _Optional[int] = ..., errors: _Optional[_Iterable[str]] = ..., radius_x_low: _Optional[int] = ..., radius_y_low: _Optional[int] = ..., radius_x_high: _Optional[int] = ..., radius_y_high: _Optional[int] = ..., cursor: _Optional[_Union[_RemoteFortressReader_pb2.Coord, _Mapping]] = ..., tiles: _Optional[_Iterable[int]] = ...) -> None: ...
