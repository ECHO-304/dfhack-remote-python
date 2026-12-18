from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CoreTextFragment(_message.Message):
    __slots__ = ("text", "color")
    class Color(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        COLOR_BLACK: _ClassVar[CoreTextFragment.Color]
        COLOR_BLUE: _ClassVar[CoreTextFragment.Color]
        COLOR_GREEN: _ClassVar[CoreTextFragment.Color]
        COLOR_CYAN: _ClassVar[CoreTextFragment.Color]
        COLOR_RED: _ClassVar[CoreTextFragment.Color]
        COLOR_MAGENTA: _ClassVar[CoreTextFragment.Color]
        COLOR_BROWN: _ClassVar[CoreTextFragment.Color]
        COLOR_GREY: _ClassVar[CoreTextFragment.Color]
        COLOR_DARKGREY: _ClassVar[CoreTextFragment.Color]
        COLOR_LIGHTBLUE: _ClassVar[CoreTextFragment.Color]
        COLOR_LIGHTGREEN: _ClassVar[CoreTextFragment.Color]
        COLOR_LIGHTCYAN: _ClassVar[CoreTextFragment.Color]
        COLOR_LIGHTRED: _ClassVar[CoreTextFragment.Color]
        COLOR_LIGHTMAGENTA: _ClassVar[CoreTextFragment.Color]
        COLOR_YELLOW: _ClassVar[CoreTextFragment.Color]
        COLOR_WHITE: _ClassVar[CoreTextFragment.Color]
    COLOR_BLACK: CoreTextFragment.Color
    COLOR_BLUE: CoreTextFragment.Color
    COLOR_GREEN: CoreTextFragment.Color
    COLOR_CYAN: CoreTextFragment.Color
    COLOR_RED: CoreTextFragment.Color
    COLOR_MAGENTA: CoreTextFragment.Color
    COLOR_BROWN: CoreTextFragment.Color
    COLOR_GREY: CoreTextFragment.Color
    COLOR_DARKGREY: CoreTextFragment.Color
    COLOR_LIGHTBLUE: CoreTextFragment.Color
    COLOR_LIGHTGREEN: CoreTextFragment.Color
    COLOR_LIGHTCYAN: CoreTextFragment.Color
    COLOR_LIGHTRED: CoreTextFragment.Color
    COLOR_LIGHTMAGENTA: CoreTextFragment.Color
    COLOR_YELLOW: CoreTextFragment.Color
    COLOR_WHITE: CoreTextFragment.Color
    TEXT_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    text: str
    color: CoreTextFragment.Color
    def __init__(self, text: _Optional[str] = ..., color: _Optional[_Union[CoreTextFragment.Color, str]] = ...) -> None: ...

class CoreTextNotification(_message.Message):
    __slots__ = ("fragments",)
    FRAGMENTS_FIELD_NUMBER: _ClassVar[int]
    fragments: _containers.RepeatedCompositeFieldContainer[CoreTextFragment]
    def __init__(self, fragments: _Optional[_Iterable[_Union[CoreTextFragment, _Mapping]]] = ...) -> None: ...

class CoreErrorNotification(_message.Message):
    __slots__ = ("code",)
    class ErrorCode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        CR_LINK_FAILURE: _ClassVar[CoreErrorNotification.ErrorCode]
        CR_WOULD_BREAK: _ClassVar[CoreErrorNotification.ErrorCode]
        CR_NOT_IMPLEMENTED: _ClassVar[CoreErrorNotification.ErrorCode]
        CR_OK: _ClassVar[CoreErrorNotification.ErrorCode]
        CR_FAILURE: _ClassVar[CoreErrorNotification.ErrorCode]
        CR_WRONG_USAGE: _ClassVar[CoreErrorNotification.ErrorCode]
        CR_NOT_FOUND: _ClassVar[CoreErrorNotification.ErrorCode]
    CR_LINK_FAILURE: CoreErrorNotification.ErrorCode
    CR_WOULD_BREAK: CoreErrorNotification.ErrorCode
    CR_NOT_IMPLEMENTED: CoreErrorNotification.ErrorCode
    CR_OK: CoreErrorNotification.ErrorCode
    CR_FAILURE: CoreErrorNotification.ErrorCode
    CR_WRONG_USAGE: CoreErrorNotification.ErrorCode
    CR_NOT_FOUND: CoreErrorNotification.ErrorCode
    CODE_FIELD_NUMBER: _ClassVar[int]
    code: CoreErrorNotification.ErrorCode
    def __init__(self, code: _Optional[_Union[CoreErrorNotification.ErrorCode, str]] = ...) -> None: ...

class EmptyMessage(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class IntMessage(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: int
    def __init__(self, value: _Optional[int] = ...) -> None: ...

class IntListMessage(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, value: _Optional[_Iterable[int]] = ...) -> None: ...

class StringMessage(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: str
    def __init__(self, value: _Optional[str] = ...) -> None: ...

class StringListMessage(_message.Message):
    __slots__ = ("value",)
    VALUE_FIELD_NUMBER: _ClassVar[int]
    value: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, value: _Optional[_Iterable[str]] = ...) -> None: ...

class CoreBindRequest(_message.Message):
    __slots__ = ("method", "input_msg", "output_msg", "plugin")
    METHOD_FIELD_NUMBER: _ClassVar[int]
    INPUT_MSG_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_MSG_FIELD_NUMBER: _ClassVar[int]
    PLUGIN_FIELD_NUMBER: _ClassVar[int]
    method: str
    input_msg: str
    output_msg: str
    plugin: str
    def __init__(self, method: _Optional[str] = ..., input_msg: _Optional[str] = ..., output_msg: _Optional[str] = ..., plugin: _Optional[str] = ...) -> None: ...

class CoreBindReply(_message.Message):
    __slots__ = ("assigned_id",)
    ASSIGNED_ID_FIELD_NUMBER: _ClassVar[int]
    assigned_id: int
    def __init__(self, assigned_id: _Optional[int] = ...) -> None: ...

class CoreRunCommandRequest(_message.Message):
    __slots__ = ("command", "arguments")
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    ARGUMENTS_FIELD_NUMBER: _ClassVar[int]
    command: str
    arguments: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, command: _Optional[str] = ..., arguments: _Optional[_Iterable[str]] = ...) -> None: ...

class CoreRunLuaRequest(_message.Message):
    __slots__ = ("module", "function", "arguments")
    MODULE_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    ARGUMENTS_FIELD_NUMBER: _ClassVar[int]
    module: str
    function: str
    arguments: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, module: _Optional[str] = ..., function: _Optional[str] = ..., arguments: _Optional[_Iterable[str]] = ...) -> None: ...
