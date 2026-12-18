"""Auto-generated typed DFHack RPC stubs. Do not edit manually."""

from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property
from typing import Protocol, TypeVar

from google.protobuf.message import Message

from dfhack_remote.protocol import RpcReply

from .proto import AdventureControl_pb2
from .proto import BasicApi_pb2
from .proto import CoreProtocol_pb2
from .proto import DwarfControl_pb2
from .proto import RemoteFortressReader_pb2

DFHACK_PROTO_TAG = "53.17-r2"

_TMessage = TypeVar("_TMessage", bound=Message)


class _AsyncRpcCaller(Protocol):
    async def call(
        self,
        plugin: str,
        method: str,
        request: Message,
        response_cls: type[_TMessage],
        *,
        timeout: float | None = None,
    ) -> RpcReply[_TMessage]: ...


class _SyncRpcCaller(Protocol):
    def call(
        self,
        plugin: str,
        method: str,
        request: Message,
        response_cls: type[_TMessage],
        *,
        timeout: float | None = None,
    ) -> RpcReply[_TMessage]: ...


@dataclass(frozen=True, slots=True)
class RpcDescriptor:
    """Metadata describing a DFHack RPC endpoint."""

    plugin: str
    name: str
    input_type: str
    output_type: str


RPC_METHODS: tuple[RpcDescriptor, ...] = (
    RpcDescriptor(plugin="", name="BindMethod", input_type="dfproto.CoreBindRequest", output_type="dfproto.CoreBindReply"),
    RpcDescriptor(plugin="", name="CoreResume", input_type="dfproto.EmptyMessage", output_type="dfproto.IntMessage"),
    RpcDescriptor(plugin="", name="CoreSuspend", input_type="dfproto.EmptyMessage", output_type="dfproto.IntMessage"),
    RpcDescriptor(plugin="", name="GetDFVersion", input_type="dfproto.EmptyMessage", output_type="dfproto.StringMessage"),
    RpcDescriptor(plugin="", name="GetVersion", input_type="dfproto.EmptyMessage", output_type="dfproto.StringMessage"),
    RpcDescriptor(plugin="", name="GetWorldInfo", input_type="dfproto.EmptyMessage", output_type="dfproto.GetWorldInfoOut"),
    RpcDescriptor(plugin="", name="ListEnums", input_type="dfproto.EmptyMessage", output_type="dfproto.ListEnumsOut"),
    RpcDescriptor(plugin="", name="ListJobSkills", input_type="dfproto.EmptyMessage", output_type="dfproto.ListJobSkillsOut"),
    RpcDescriptor(plugin="", name="ListMaterials", input_type="dfproto.ListMaterialsIn", output_type="dfproto.ListMaterialsOut"),
    RpcDescriptor(plugin="", name="ListSquads", input_type="dfproto.ListSquadsIn", output_type="dfproto.ListSquadsOut"),
    RpcDescriptor(plugin="", name="ListUnits", input_type="dfproto.ListUnitsIn", output_type="dfproto.ListUnitsOut"),
    RpcDescriptor(plugin="", name="RunCommand", input_type="dfproto.CoreRunCommandRequest", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="", name="RunLua", input_type="dfproto.CoreRunLuaRequest", output_type="dfproto.StringListMessage"),
    RpcDescriptor(plugin="", name="SetUnitLabors", input_type="dfproto.SetUnitLaborsIn", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="CheckHashes", input_type="dfproto.EmptyMessage", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="CopyScreen", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.ScreenCapture"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetBlockList", input_type="RemoteFortressReader.BlockRequest", output_type="RemoteFortressReader.BlockList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetBuildingDefList", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.BuildingList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetCreatureRaws", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.CreatureRawList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetGameValidity", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.SingleBool"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetGrowthList", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.MaterialList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetItemList", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.MaterialList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetLanguage", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.Language"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetMapInfo", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.MapInfo"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetMaterialList", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.MaterialList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetPartialCreatureRaws", input_type="RemoteFortressReader.ListRequest", output_type="RemoteFortressReader.CreatureRawList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetPartialPlantRaws", input_type="RemoteFortressReader.ListRequest", output_type="RemoteFortressReader.PlantRawList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetPauseState", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.SingleBool"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetPlantList", input_type="RemoteFortressReader.BlockRequest", output_type="RemoteFortressReader.PlantList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetPlantRaws", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.PlantRawList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetRegionMaps", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.RegionMaps"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetRegionMapsNew", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.RegionMaps"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetReports", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.Status"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetSideMenu", input_type="dfproto.EmptyMessage", output_type="DwarfControl.SidebarState"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetTiletypeList", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.TiletypeList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetUnitList", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.UnitList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetUnitListInside", input_type="RemoteFortressReader.BlockRequest", output_type="RemoteFortressReader.UnitList"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetVersionInfo", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.VersionInfo"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetViewInfo", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.ViewInfo"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetWorldMap", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.WorldMap"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetWorldMapCenter", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.WorldMap"),
    RpcDescriptor(plugin="RemoteFortressReader", name="GetWorldMapNew", input_type="dfproto.EmptyMessage", output_type="RemoteFortressReader.WorldMap"),
    RpcDescriptor(plugin="RemoteFortressReader", name="JumpCommand", input_type="AdventureControl.MoveCommandParams", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="MenuQuery", input_type="dfproto.EmptyMessage", output_type="AdventureControl.MenuContents"),
    RpcDescriptor(plugin="RemoteFortressReader", name="MiscMoveCommand", input_type="AdventureControl.MiscMoveParams", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="MoveCommand", input_type="AdventureControl.MoveCommandParams", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="MovementSelectCommand", input_type="dfproto.IntMessage", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="PassKeyboardEvent", input_type="RemoteFortressReader.KeyboardEvent", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="ResetMapHashes", input_type="dfproto.EmptyMessage", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="SendDigCommand", input_type="RemoteFortressReader.DigCommand", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="SetPauseState", input_type="RemoteFortressReader.SingleBool", output_type="dfproto.EmptyMessage"),
    RpcDescriptor(plugin="RemoteFortressReader", name="SetSideMenu", input_type="DwarfControl.SidebarCommand", output_type="dfproto.EmptyMessage"),
)


class AsyncCoreStub:
    """Async RPC stub for DFHack plugin `core`."""

    def __init__(self, client: _AsyncRpcCaller) -> None:
        self._client = client

    async def bind_method(self, request: CoreProtocol_pb2.CoreBindRequest, *, timeout: float | None = None) -> RpcReply[CoreProtocol_pb2.CoreBindReply]:
        """RPC `core::BindMethod` (CoreBindRequest -> CoreBindReply)."""
        req = request
        raw = await self._client.call("", "BindMethod", req, CoreProtocol_pb2.CoreBindReply, timeout=timeout)
        return raw

    async def core_resume(self, *, timeout: float | None = None) -> RpcReply[int]:
        """RPC `core::CoreResume` (EmptyMessage -> IntMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("", "CoreResume", req, CoreProtocol_pb2.IntMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    async def core_suspend(self, *, timeout: float | None = None) -> RpcReply[int]:
        """RPC `core::CoreSuspend` (EmptyMessage -> IntMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("", "CoreSuspend", req, CoreProtocol_pb2.IntMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    async def get_df_version(self, *, timeout: float | None = None) -> RpcReply[str]:
        """RPC `core::GetDFVersion` (EmptyMessage -> StringMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("", "GetDFVersion", req, CoreProtocol_pb2.StringMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    async def get_version(self, *, timeout: float | None = None) -> RpcReply[str]:
        """RPC `core::GetVersion` (EmptyMessage -> StringMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("", "GetVersion", req, CoreProtocol_pb2.StringMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    async def get_world_info(self, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.GetWorldInfoOut]:
        """RPC `core::GetWorldInfo` (EmptyMessage -> GetWorldInfoOut)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("", "GetWorldInfo", req, BasicApi_pb2.GetWorldInfoOut, timeout=timeout)
        return raw

    async def list_enums(self, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListEnumsOut]:
        """RPC `core::ListEnums` (EmptyMessage -> ListEnumsOut)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("", "ListEnums", req, BasicApi_pb2.ListEnumsOut, timeout=timeout)
        return raw

    async def list_job_skills(self, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListJobSkillsOut]:
        """RPC `core::ListJobSkills` (EmptyMessage -> ListJobSkillsOut)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("", "ListJobSkills", req, BasicApi_pb2.ListJobSkillsOut, timeout=timeout)
        return raw

    async def list_materials(self, request: BasicApi_pb2.ListMaterialsIn | None = None, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListMaterialsOut]:
        """RPC `core::ListMaterials` (ListMaterialsIn -> ListMaterialsOut)."""
        req = request if request is not None else BasicApi_pb2.ListMaterialsIn()
        raw = await self._client.call("", "ListMaterials", req, BasicApi_pb2.ListMaterialsOut, timeout=timeout)
        return raw

    async def list_squads(self, request: BasicApi_pb2.ListSquadsIn | None = None, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListSquadsOut]:
        """RPC `core::ListSquads` (ListSquadsIn -> ListSquadsOut)."""
        req = request if request is not None else BasicApi_pb2.ListSquadsIn()
        raw = await self._client.call("", "ListSquads", req, BasicApi_pb2.ListSquadsOut, timeout=timeout)
        return raw

    async def list_units(self, request: BasicApi_pb2.ListUnitsIn | None = None, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListUnitsOut]:
        """RPC `core::ListUnits` (ListUnitsIn -> ListUnitsOut)."""
        req = request if request is not None else BasicApi_pb2.ListUnitsIn()
        raw = await self._client.call("", "ListUnits", req, BasicApi_pb2.ListUnitsOut, timeout=timeout)
        return raw

    async def run_command(self, request: CoreProtocol_pb2.CoreRunCommandRequest, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `core::RunCommand` (CoreRunCommandRequest -> EmptyMessage). Prefer `client.run_command(...)` for convenience."""
        req = request
        raw = await self._client.call("", "RunCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def run_lua(self, request: CoreProtocol_pb2.CoreRunLuaRequest, *, timeout: float | None = None) -> RpcReply[CoreProtocol_pb2.StringListMessage]:
        """RPC `core::RunLua` (CoreRunLuaRequest -> StringListMessage). Prefer `client.run_lua(...)` for convenience."""
        req = request
        raw = await self._client.call("", "RunLua", req, CoreProtocol_pb2.StringListMessage, timeout=timeout)
        return raw

    async def set_unit_labors(self, request: BasicApi_pb2.SetUnitLaborsIn | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `core::SetUnitLabors` (SetUnitLaborsIn -> EmptyMessage)."""
        req = request if request is not None else BasicApi_pb2.SetUnitLaborsIn()
        raw = await self._client.call("", "SetUnitLabors", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)


class AsyncRemoteFortressReaderStub:
    """Async RPC stub for DFHack plugin `RemoteFortressReader`."""

    def __init__(self, client: _AsyncRpcCaller) -> None:
        self._client = client

    async def check_hashes(self, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::CheckHashes` (EmptyMessage -> EmptyMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "CheckHashes", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def copy_screen(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.ScreenCapture]:
        """RPC `RemoteFortressReader::CopyScreen` (EmptyMessage -> ScreenCapture)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "CopyScreen", req, RemoteFortressReader_pb2.ScreenCapture, timeout=timeout)
        return raw

    async def get_block_list(self, request: RemoteFortressReader_pb2.BlockRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.BlockList]:
        """RPC `RemoteFortressReader::GetBlockList` (BlockRequest -> BlockList)."""
        req = request if request is not None else RemoteFortressReader_pb2.BlockRequest()
        raw = await self._client.call("RemoteFortressReader", "GetBlockList", req, RemoteFortressReader_pb2.BlockList, timeout=timeout)
        return raw

    async def get_building_def_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.BuildingList]:
        """RPC `RemoteFortressReader::GetBuildingDefList` (EmptyMessage -> BuildingList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetBuildingDefList", req, RemoteFortressReader_pb2.BuildingList, timeout=timeout)
        return raw

    async def get_creature_raws(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.CreatureRawList]:
        """RPC `RemoteFortressReader::GetCreatureRaws` (EmptyMessage -> CreatureRawList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetCreatureRaws", req, RemoteFortressReader_pb2.CreatureRawList, timeout=timeout)
        return raw

    async def get_game_validity(self, *, timeout: float | None = None) -> RpcReply[bool]:
        """RPC `RemoteFortressReader::GetGameValidity` (EmptyMessage -> SingleBool)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetGameValidity", req, RemoteFortressReader_pb2.SingleBool, timeout=timeout)
        return RpcReply(value=raw.value.Value, fragments=raw.fragments)

    async def get_growth_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MaterialList]:
        """RPC `RemoteFortressReader::GetGrowthList` (EmptyMessage -> MaterialList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetGrowthList", req, RemoteFortressReader_pb2.MaterialList, timeout=timeout)
        return raw

    async def get_item_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MaterialList]:
        """RPC `RemoteFortressReader::GetItemList` (EmptyMessage -> MaterialList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetItemList", req, RemoteFortressReader_pb2.MaterialList, timeout=timeout)
        return raw

    async def get_language(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.Language]:
        """RPC `RemoteFortressReader::GetLanguage` (EmptyMessage -> Language)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetLanguage", req, RemoteFortressReader_pb2.Language, timeout=timeout)
        return raw

    async def get_map_info(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MapInfo]:
        """RPC `RemoteFortressReader::GetMapInfo` (EmptyMessage -> MapInfo)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetMapInfo", req, RemoteFortressReader_pb2.MapInfo, timeout=timeout)
        return raw

    async def get_material_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MaterialList]:
        """RPC `RemoteFortressReader::GetMaterialList` (EmptyMessage -> MaterialList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetMaterialList", req, RemoteFortressReader_pb2.MaterialList, timeout=timeout)
        return raw

    async def get_partial_creature_raws(self, request: RemoteFortressReader_pb2.ListRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.CreatureRawList]:
        """RPC `RemoteFortressReader::GetPartialCreatureRaws` (ListRequest -> CreatureRawList)."""
        req = request if request is not None else RemoteFortressReader_pb2.ListRequest()
        raw = await self._client.call("RemoteFortressReader", "GetPartialCreatureRaws", req, RemoteFortressReader_pb2.CreatureRawList, timeout=timeout)
        return raw

    async def get_partial_plant_raws(self, request: RemoteFortressReader_pb2.ListRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.PlantRawList]:
        """RPC `RemoteFortressReader::GetPartialPlantRaws` (ListRequest -> PlantRawList)."""
        req = request if request is not None else RemoteFortressReader_pb2.ListRequest()
        raw = await self._client.call("RemoteFortressReader", "GetPartialPlantRaws", req, RemoteFortressReader_pb2.PlantRawList, timeout=timeout)
        return raw

    async def get_pause_state(self, *, timeout: float | None = None) -> RpcReply[bool]:
        """RPC `RemoteFortressReader::GetPauseState` (EmptyMessage -> SingleBool)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetPauseState", req, RemoteFortressReader_pb2.SingleBool, timeout=timeout)
        return RpcReply(value=raw.value.Value, fragments=raw.fragments)

    async def get_plant_list(self, request: RemoteFortressReader_pb2.BlockRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.PlantList]:
        """RPC `RemoteFortressReader::GetPlantList` (BlockRequest -> PlantList)."""
        req = request if request is not None else RemoteFortressReader_pb2.BlockRequest()
        raw = await self._client.call("RemoteFortressReader", "GetPlantList", req, RemoteFortressReader_pb2.PlantList, timeout=timeout)
        return raw

    async def get_plant_raws(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.PlantRawList]:
        """RPC `RemoteFortressReader::GetPlantRaws` (EmptyMessage -> PlantRawList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetPlantRaws", req, RemoteFortressReader_pb2.PlantRawList, timeout=timeout)
        return raw

    async def get_region_maps(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.RegionMaps]:
        """RPC `RemoteFortressReader::GetRegionMaps` (EmptyMessage -> RegionMaps)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetRegionMaps", req, RemoteFortressReader_pb2.RegionMaps, timeout=timeout)
        return raw

    async def get_region_maps_new(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.RegionMaps]:
        """RPC `RemoteFortressReader::GetRegionMapsNew` (EmptyMessage -> RegionMaps)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetRegionMapsNew", req, RemoteFortressReader_pb2.RegionMaps, timeout=timeout)
        return raw

    async def get_reports(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.Status]:
        """RPC `RemoteFortressReader::GetReports` (EmptyMessage -> Status)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetReports", req, RemoteFortressReader_pb2.Status, timeout=timeout)
        return raw

    async def get_side_menu(self, *, timeout: float | None = None) -> RpcReply[DwarfControl_pb2.SidebarState]:
        """RPC `RemoteFortressReader::GetSideMenu` (EmptyMessage -> SidebarState)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetSideMenu", req, DwarfControl_pb2.SidebarState, timeout=timeout)
        return raw

    async def get_tiletype_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.TiletypeList]:
        """RPC `RemoteFortressReader::GetTiletypeList` (EmptyMessage -> TiletypeList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetTiletypeList", req, RemoteFortressReader_pb2.TiletypeList, timeout=timeout)
        return raw

    async def get_unit_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.UnitList]:
        """RPC `RemoteFortressReader::GetUnitList` (EmptyMessage -> UnitList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetUnitList", req, RemoteFortressReader_pb2.UnitList, timeout=timeout)
        return raw

    async def get_unit_list_inside(self, request: RemoteFortressReader_pb2.BlockRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.UnitList]:
        """RPC `RemoteFortressReader::GetUnitListInside` (BlockRequest -> UnitList)."""
        req = request if request is not None else RemoteFortressReader_pb2.BlockRequest()
        raw = await self._client.call("RemoteFortressReader", "GetUnitListInside", req, RemoteFortressReader_pb2.UnitList, timeout=timeout)
        return raw

    async def get_version_info(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.VersionInfo]:
        """RPC `RemoteFortressReader::GetVersionInfo` (EmptyMessage -> VersionInfo)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetVersionInfo", req, RemoteFortressReader_pb2.VersionInfo, timeout=timeout)
        return raw

    async def get_view_info(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.ViewInfo]:
        """RPC `RemoteFortressReader::GetViewInfo` (EmptyMessage -> ViewInfo)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetViewInfo", req, RemoteFortressReader_pb2.ViewInfo, timeout=timeout)
        return raw

    async def get_world_map(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.WorldMap]:
        """RPC `RemoteFortressReader::GetWorldMap` (EmptyMessage -> WorldMap)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetWorldMap", req, RemoteFortressReader_pb2.WorldMap, timeout=timeout)
        return raw

    async def get_world_map_center(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.WorldMap]:
        """RPC `RemoteFortressReader::GetWorldMapCenter` (EmptyMessage -> WorldMap)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetWorldMapCenter", req, RemoteFortressReader_pb2.WorldMap, timeout=timeout)
        return raw

    async def get_world_map_new(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.WorldMap]:
        """RPC `RemoteFortressReader::GetWorldMapNew` (EmptyMessage -> WorldMap)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "GetWorldMapNew", req, RemoteFortressReader_pb2.WorldMap, timeout=timeout)
        return raw

    async def jump_command(self, request: AdventureControl_pb2.MoveCommandParams | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::JumpCommand` (MoveCommandParams -> EmptyMessage)."""
        req = request if request is not None else AdventureControl_pb2.MoveCommandParams()
        raw = await self._client.call("RemoteFortressReader", "JumpCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def menu_query(self, *, timeout: float | None = None) -> RpcReply[AdventureControl_pb2.MenuContents]:
        """RPC `RemoteFortressReader::MenuQuery` (EmptyMessage -> MenuContents)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "MenuQuery", req, AdventureControl_pb2.MenuContents, timeout=timeout)
        return raw

    async def misc_move_command(self, request: AdventureControl_pb2.MiscMoveParams | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::MiscMoveCommand` (MiscMoveParams -> EmptyMessage)."""
        req = request if request is not None else AdventureControl_pb2.MiscMoveParams()
        raw = await self._client.call("RemoteFortressReader", "MiscMoveCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def move_command(self, request: AdventureControl_pb2.MoveCommandParams | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::MoveCommand` (MoveCommandParams -> EmptyMessage)."""
        req = request if request is not None else AdventureControl_pb2.MoveCommandParams()
        raw = await self._client.call("RemoteFortressReader", "MoveCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def movement_select_command(self, value: int | CoreProtocol_pb2.IntMessage, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::MovementSelectCommand` (IntMessage -> EmptyMessage)."""
        req = CoreProtocol_pb2.IntMessage(value=value) if isinstance(value, int) else value
        raw = await self._client.call("RemoteFortressReader", "MovementSelectCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def pass_keyboard_event(self, request: RemoteFortressReader_pb2.KeyboardEvent | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::PassKeyboardEvent` (KeyboardEvent -> EmptyMessage)."""
        req = request if request is not None else RemoteFortressReader_pb2.KeyboardEvent()
        raw = await self._client.call("RemoteFortressReader", "PassKeyboardEvent", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def reset_map_hashes(self, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::ResetMapHashes` (EmptyMessage -> EmptyMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = await self._client.call("RemoteFortressReader", "ResetMapHashes", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def send_dig_command(self, request: RemoteFortressReader_pb2.DigCommand | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::SendDigCommand` (DigCommand -> EmptyMessage)."""
        req = request if request is not None else RemoteFortressReader_pb2.DigCommand()
        raw = await self._client.call("RemoteFortressReader", "SendDigCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def set_pause_state(self, value: bool | RemoteFortressReader_pb2.SingleBool, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::SetPauseState` (SingleBool -> EmptyMessage)."""
        req = RemoteFortressReader_pb2.SingleBool(Value=value) if isinstance(value, bool) else value
        raw = await self._client.call("RemoteFortressReader", "SetPauseState", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    async def set_side_menu(self, request: DwarfControl_pb2.SidebarCommand | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::SetSideMenu` (SidebarCommand -> EmptyMessage)."""
        req = request if request is not None else DwarfControl_pb2.SidebarCommand()
        raw = await self._client.call("RemoteFortressReader", "SetSideMenu", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)


class AsyncPluginStubsMixin:
    """Typed cached_property accessors for all generated async DFHack stubs."""

    @cached_property
    def core(self: _AsyncRpcCaller) -> AsyncCoreStub:
        """Stub for DFHack plugin `core`."""
        return AsyncCoreStub(self)

    @cached_property
    def remote_fortress_reader(self: _AsyncRpcCaller) -> AsyncRemoteFortressReaderStub:
        """Stub for DFHack plugin `RemoteFortressReader`."""
        return AsyncRemoteFortressReaderStub(self)


class SyncCoreStub:
    """Sync RPC stub for DFHack plugin `core`."""

    def __init__(self, client: _SyncRpcCaller) -> None:
        self._client = client

    def bind_method(self, request: CoreProtocol_pb2.CoreBindRequest, *, timeout: float | None = None) -> RpcReply[CoreProtocol_pb2.CoreBindReply]:
        """RPC `core::BindMethod` (CoreBindRequest -> CoreBindReply)."""
        req = request
        raw = self._client.call("", "BindMethod", req, CoreProtocol_pb2.CoreBindReply, timeout=timeout)
        return raw

    def core_resume(self, *, timeout: float | None = None) -> RpcReply[int]:
        """RPC `core::CoreResume` (EmptyMessage -> IntMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("", "CoreResume", req, CoreProtocol_pb2.IntMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    def core_suspend(self, *, timeout: float | None = None) -> RpcReply[int]:
        """RPC `core::CoreSuspend` (EmptyMessage -> IntMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("", "CoreSuspend", req, CoreProtocol_pb2.IntMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    def get_df_version(self, *, timeout: float | None = None) -> RpcReply[str]:
        """RPC `core::GetDFVersion` (EmptyMessage -> StringMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("", "GetDFVersion", req, CoreProtocol_pb2.StringMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    def get_version(self, *, timeout: float | None = None) -> RpcReply[str]:
        """RPC `core::GetVersion` (EmptyMessage -> StringMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("", "GetVersion", req, CoreProtocol_pb2.StringMessage, timeout=timeout)
        return RpcReply(value=raw.value.value, fragments=raw.fragments)

    def get_world_info(self, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.GetWorldInfoOut]:
        """RPC `core::GetWorldInfo` (EmptyMessage -> GetWorldInfoOut)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("", "GetWorldInfo", req, BasicApi_pb2.GetWorldInfoOut, timeout=timeout)
        return raw

    def list_enums(self, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListEnumsOut]:
        """RPC `core::ListEnums` (EmptyMessage -> ListEnumsOut)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("", "ListEnums", req, BasicApi_pb2.ListEnumsOut, timeout=timeout)
        return raw

    def list_job_skills(self, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListJobSkillsOut]:
        """RPC `core::ListJobSkills` (EmptyMessage -> ListJobSkillsOut)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("", "ListJobSkills", req, BasicApi_pb2.ListJobSkillsOut, timeout=timeout)
        return raw

    def list_materials(self, request: BasicApi_pb2.ListMaterialsIn | None = None, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListMaterialsOut]:
        """RPC `core::ListMaterials` (ListMaterialsIn -> ListMaterialsOut)."""
        req = request if request is not None else BasicApi_pb2.ListMaterialsIn()
        raw = self._client.call("", "ListMaterials", req, BasicApi_pb2.ListMaterialsOut, timeout=timeout)
        return raw

    def list_squads(self, request: BasicApi_pb2.ListSquadsIn | None = None, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListSquadsOut]:
        """RPC `core::ListSquads` (ListSquadsIn -> ListSquadsOut)."""
        req = request if request is not None else BasicApi_pb2.ListSquadsIn()
        raw = self._client.call("", "ListSquads", req, BasicApi_pb2.ListSquadsOut, timeout=timeout)
        return raw

    def list_units(self, request: BasicApi_pb2.ListUnitsIn | None = None, *, timeout: float | None = None) -> RpcReply[BasicApi_pb2.ListUnitsOut]:
        """RPC `core::ListUnits` (ListUnitsIn -> ListUnitsOut)."""
        req = request if request is not None else BasicApi_pb2.ListUnitsIn()
        raw = self._client.call("", "ListUnits", req, BasicApi_pb2.ListUnitsOut, timeout=timeout)
        return raw

    def run_command(self, request: CoreProtocol_pb2.CoreRunCommandRequest, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `core::RunCommand` (CoreRunCommandRequest -> EmptyMessage). Prefer `client.run_command(...)` for convenience."""
        req = request
        raw = self._client.call("", "RunCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def run_lua(self, request: CoreProtocol_pb2.CoreRunLuaRequest, *, timeout: float | None = None) -> RpcReply[CoreProtocol_pb2.StringListMessage]:
        """RPC `core::RunLua` (CoreRunLuaRequest -> StringListMessage). Prefer `client.run_lua(...)` for convenience."""
        req = request
        raw = self._client.call("", "RunLua", req, CoreProtocol_pb2.StringListMessage, timeout=timeout)
        return raw

    def set_unit_labors(self, request: BasicApi_pb2.SetUnitLaborsIn | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `core::SetUnitLabors` (SetUnitLaborsIn -> EmptyMessage)."""
        req = request if request is not None else BasicApi_pb2.SetUnitLaborsIn()
        raw = self._client.call("", "SetUnitLabors", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)


class SyncRemoteFortressReaderStub:
    """Sync RPC stub for DFHack plugin `RemoteFortressReader`."""

    def __init__(self, client: _SyncRpcCaller) -> None:
        self._client = client

    def check_hashes(self, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::CheckHashes` (EmptyMessage -> EmptyMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "CheckHashes", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def copy_screen(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.ScreenCapture]:
        """RPC `RemoteFortressReader::CopyScreen` (EmptyMessage -> ScreenCapture)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "CopyScreen", req, RemoteFortressReader_pb2.ScreenCapture, timeout=timeout)
        return raw

    def get_block_list(self, request: RemoteFortressReader_pb2.BlockRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.BlockList]:
        """RPC `RemoteFortressReader::GetBlockList` (BlockRequest -> BlockList)."""
        req = request if request is not None else RemoteFortressReader_pb2.BlockRequest()
        raw = self._client.call("RemoteFortressReader", "GetBlockList", req, RemoteFortressReader_pb2.BlockList, timeout=timeout)
        return raw

    def get_building_def_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.BuildingList]:
        """RPC `RemoteFortressReader::GetBuildingDefList` (EmptyMessage -> BuildingList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetBuildingDefList", req, RemoteFortressReader_pb2.BuildingList, timeout=timeout)
        return raw

    def get_creature_raws(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.CreatureRawList]:
        """RPC `RemoteFortressReader::GetCreatureRaws` (EmptyMessage -> CreatureRawList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetCreatureRaws", req, RemoteFortressReader_pb2.CreatureRawList, timeout=timeout)
        return raw

    def get_game_validity(self, *, timeout: float | None = None) -> RpcReply[bool]:
        """RPC `RemoteFortressReader::GetGameValidity` (EmptyMessage -> SingleBool)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetGameValidity", req, RemoteFortressReader_pb2.SingleBool, timeout=timeout)
        return RpcReply(value=raw.value.Value, fragments=raw.fragments)

    def get_growth_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MaterialList]:
        """RPC `RemoteFortressReader::GetGrowthList` (EmptyMessage -> MaterialList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetGrowthList", req, RemoteFortressReader_pb2.MaterialList, timeout=timeout)
        return raw

    def get_item_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MaterialList]:
        """RPC `RemoteFortressReader::GetItemList` (EmptyMessage -> MaterialList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetItemList", req, RemoteFortressReader_pb2.MaterialList, timeout=timeout)
        return raw

    def get_language(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.Language]:
        """RPC `RemoteFortressReader::GetLanguage` (EmptyMessage -> Language)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetLanguage", req, RemoteFortressReader_pb2.Language, timeout=timeout)
        return raw

    def get_map_info(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MapInfo]:
        """RPC `RemoteFortressReader::GetMapInfo` (EmptyMessage -> MapInfo)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetMapInfo", req, RemoteFortressReader_pb2.MapInfo, timeout=timeout)
        return raw

    def get_material_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.MaterialList]:
        """RPC `RemoteFortressReader::GetMaterialList` (EmptyMessage -> MaterialList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetMaterialList", req, RemoteFortressReader_pb2.MaterialList, timeout=timeout)
        return raw

    def get_partial_creature_raws(self, request: RemoteFortressReader_pb2.ListRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.CreatureRawList]:
        """RPC `RemoteFortressReader::GetPartialCreatureRaws` (ListRequest -> CreatureRawList)."""
        req = request if request is not None else RemoteFortressReader_pb2.ListRequest()
        raw = self._client.call("RemoteFortressReader", "GetPartialCreatureRaws", req, RemoteFortressReader_pb2.CreatureRawList, timeout=timeout)
        return raw

    def get_partial_plant_raws(self, request: RemoteFortressReader_pb2.ListRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.PlantRawList]:
        """RPC `RemoteFortressReader::GetPartialPlantRaws` (ListRequest -> PlantRawList)."""
        req = request if request is not None else RemoteFortressReader_pb2.ListRequest()
        raw = self._client.call("RemoteFortressReader", "GetPartialPlantRaws", req, RemoteFortressReader_pb2.PlantRawList, timeout=timeout)
        return raw

    def get_pause_state(self, *, timeout: float | None = None) -> RpcReply[bool]:
        """RPC `RemoteFortressReader::GetPauseState` (EmptyMessage -> SingleBool)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetPauseState", req, RemoteFortressReader_pb2.SingleBool, timeout=timeout)
        return RpcReply(value=raw.value.Value, fragments=raw.fragments)

    def get_plant_list(self, request: RemoteFortressReader_pb2.BlockRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.PlantList]:
        """RPC `RemoteFortressReader::GetPlantList` (BlockRequest -> PlantList)."""
        req = request if request is not None else RemoteFortressReader_pb2.BlockRequest()
        raw = self._client.call("RemoteFortressReader", "GetPlantList", req, RemoteFortressReader_pb2.PlantList, timeout=timeout)
        return raw

    def get_plant_raws(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.PlantRawList]:
        """RPC `RemoteFortressReader::GetPlantRaws` (EmptyMessage -> PlantRawList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetPlantRaws", req, RemoteFortressReader_pb2.PlantRawList, timeout=timeout)
        return raw

    def get_region_maps(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.RegionMaps]:
        """RPC `RemoteFortressReader::GetRegionMaps` (EmptyMessage -> RegionMaps)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetRegionMaps", req, RemoteFortressReader_pb2.RegionMaps, timeout=timeout)
        return raw

    def get_region_maps_new(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.RegionMaps]:
        """RPC `RemoteFortressReader::GetRegionMapsNew` (EmptyMessage -> RegionMaps)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetRegionMapsNew", req, RemoteFortressReader_pb2.RegionMaps, timeout=timeout)
        return raw

    def get_reports(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.Status]:
        """RPC `RemoteFortressReader::GetReports` (EmptyMessage -> Status)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetReports", req, RemoteFortressReader_pb2.Status, timeout=timeout)
        return raw

    def get_side_menu(self, *, timeout: float | None = None) -> RpcReply[DwarfControl_pb2.SidebarState]:
        """RPC `RemoteFortressReader::GetSideMenu` (EmptyMessage -> SidebarState)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetSideMenu", req, DwarfControl_pb2.SidebarState, timeout=timeout)
        return raw

    def get_tiletype_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.TiletypeList]:
        """RPC `RemoteFortressReader::GetTiletypeList` (EmptyMessage -> TiletypeList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetTiletypeList", req, RemoteFortressReader_pb2.TiletypeList, timeout=timeout)
        return raw

    def get_unit_list(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.UnitList]:
        """RPC `RemoteFortressReader::GetUnitList` (EmptyMessage -> UnitList)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetUnitList", req, RemoteFortressReader_pb2.UnitList, timeout=timeout)
        return raw

    def get_unit_list_inside(self, request: RemoteFortressReader_pb2.BlockRequest | None = None, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.UnitList]:
        """RPC `RemoteFortressReader::GetUnitListInside` (BlockRequest -> UnitList)."""
        req = request if request is not None else RemoteFortressReader_pb2.BlockRequest()
        raw = self._client.call("RemoteFortressReader", "GetUnitListInside", req, RemoteFortressReader_pb2.UnitList, timeout=timeout)
        return raw

    def get_version_info(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.VersionInfo]:
        """RPC `RemoteFortressReader::GetVersionInfo` (EmptyMessage -> VersionInfo)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetVersionInfo", req, RemoteFortressReader_pb2.VersionInfo, timeout=timeout)
        return raw

    def get_view_info(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.ViewInfo]:
        """RPC `RemoteFortressReader::GetViewInfo` (EmptyMessage -> ViewInfo)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetViewInfo", req, RemoteFortressReader_pb2.ViewInfo, timeout=timeout)
        return raw

    def get_world_map(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.WorldMap]:
        """RPC `RemoteFortressReader::GetWorldMap` (EmptyMessage -> WorldMap)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetWorldMap", req, RemoteFortressReader_pb2.WorldMap, timeout=timeout)
        return raw

    def get_world_map_center(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.WorldMap]:
        """RPC `RemoteFortressReader::GetWorldMapCenter` (EmptyMessage -> WorldMap)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetWorldMapCenter", req, RemoteFortressReader_pb2.WorldMap, timeout=timeout)
        return raw

    def get_world_map_new(self, *, timeout: float | None = None) -> RpcReply[RemoteFortressReader_pb2.WorldMap]:
        """RPC `RemoteFortressReader::GetWorldMapNew` (EmptyMessage -> WorldMap)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "GetWorldMapNew", req, RemoteFortressReader_pb2.WorldMap, timeout=timeout)
        return raw

    def jump_command(self, request: AdventureControl_pb2.MoveCommandParams | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::JumpCommand` (MoveCommandParams -> EmptyMessage)."""
        req = request if request is not None else AdventureControl_pb2.MoveCommandParams()
        raw = self._client.call("RemoteFortressReader", "JumpCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def menu_query(self, *, timeout: float | None = None) -> RpcReply[AdventureControl_pb2.MenuContents]:
        """RPC `RemoteFortressReader::MenuQuery` (EmptyMessage -> MenuContents)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "MenuQuery", req, AdventureControl_pb2.MenuContents, timeout=timeout)
        return raw

    def misc_move_command(self, request: AdventureControl_pb2.MiscMoveParams | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::MiscMoveCommand` (MiscMoveParams -> EmptyMessage)."""
        req = request if request is not None else AdventureControl_pb2.MiscMoveParams()
        raw = self._client.call("RemoteFortressReader", "MiscMoveCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def move_command(self, request: AdventureControl_pb2.MoveCommandParams | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::MoveCommand` (MoveCommandParams -> EmptyMessage)."""
        req = request if request is not None else AdventureControl_pb2.MoveCommandParams()
        raw = self._client.call("RemoteFortressReader", "MoveCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def movement_select_command(self, value: int | CoreProtocol_pb2.IntMessage, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::MovementSelectCommand` (IntMessage -> EmptyMessage)."""
        req = CoreProtocol_pb2.IntMessage(value=value) if isinstance(value, int) else value
        raw = self._client.call("RemoteFortressReader", "MovementSelectCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def pass_keyboard_event(self, request: RemoteFortressReader_pb2.KeyboardEvent | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::PassKeyboardEvent` (KeyboardEvent -> EmptyMessage)."""
        req = request if request is not None else RemoteFortressReader_pb2.KeyboardEvent()
        raw = self._client.call("RemoteFortressReader", "PassKeyboardEvent", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def reset_map_hashes(self, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::ResetMapHashes` (EmptyMessage -> EmptyMessage)."""
        req = CoreProtocol_pb2.EmptyMessage()
        raw = self._client.call("RemoteFortressReader", "ResetMapHashes", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def send_dig_command(self, request: RemoteFortressReader_pb2.DigCommand | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::SendDigCommand` (DigCommand -> EmptyMessage)."""
        req = request if request is not None else RemoteFortressReader_pb2.DigCommand()
        raw = self._client.call("RemoteFortressReader", "SendDigCommand", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def set_pause_state(self, value: bool | RemoteFortressReader_pb2.SingleBool, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::SetPauseState` (SingleBool -> EmptyMessage)."""
        req = RemoteFortressReader_pb2.SingleBool(Value=value) if isinstance(value, bool) else value
        raw = self._client.call("RemoteFortressReader", "SetPauseState", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)

    def set_side_menu(self, request: DwarfControl_pb2.SidebarCommand | None = None, *, timeout: float | None = None) -> RpcReply[None]:
        """RPC `RemoteFortressReader::SetSideMenu` (SidebarCommand -> EmptyMessage)."""
        req = request if request is not None else DwarfControl_pb2.SidebarCommand()
        raw = self._client.call("RemoteFortressReader", "SetSideMenu", req, CoreProtocol_pb2.EmptyMessage, timeout=timeout)
        return RpcReply(value=None, fragments=raw.fragments)


class SyncPluginStubsMixin:
    """Typed cached_property accessors for all generated sync DFHack stubs."""

    @cached_property
    def core(self: _SyncRpcCaller) -> SyncCoreStub:
        """Stub for DFHack plugin `core`."""
        return SyncCoreStub(self)

    @cached_property
    def remote_fortress_reader(self: _SyncRpcCaller) -> SyncRemoteFortressReaderStub:
        """Stub for DFHack plugin `RemoteFortressReader`."""
        return SyncRemoteFortressReaderStub(self)
