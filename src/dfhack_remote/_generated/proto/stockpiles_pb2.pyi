from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StockpileSettings(_message.Message):
    __slots__ = ("max_barrels", "max_bins", "max_wheelbarrows", "use_links_only", "allow_organic", "allow_inorganic", "ammo", "animals", "armor", "barsblocks", "cloth", "coin", "finished_goods", "food", "furniture", "gems", "leather", "corpses_v50", "refuse", "sheet", "stone", "weapons", "wood", "corpses", "ore", "unknown1")
    class AnimalsSet(_message.Message):
        __slots__ = ("all", "empty_cages", "empty_traps", "enabled")
        ALL_FIELD_NUMBER: _ClassVar[int]
        EMPTY_CAGES_FIELD_NUMBER: _ClassVar[int]
        EMPTY_TRAPS_FIELD_NUMBER: _ClassVar[int]
        ENABLED_FIELD_NUMBER: _ClassVar[int]
        all: bool
        empty_cages: bool
        empty_traps: bool
        enabled: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., empty_cages: _Optional[bool] = ..., empty_traps: _Optional[bool] = ..., enabled: _Optional[_Iterable[str]] = ...) -> None: ...
    class FoodSet(_message.Message):
        __slots__ = ("all", "meat", "fish", "unprepared_fish", "egg", "plants", "drink_plant", "drink_animal", "cheese_plant", "cheese_animal", "seeds", "leaves", "powder_plant", "powder_creature", "glob", "glob_paste", "glob_pressed", "liquid_plant", "liquid_animal", "liquid_misc", "prepared_meals")
        ALL_FIELD_NUMBER: _ClassVar[int]
        MEAT_FIELD_NUMBER: _ClassVar[int]
        FISH_FIELD_NUMBER: _ClassVar[int]
        UNPREPARED_FISH_FIELD_NUMBER: _ClassVar[int]
        EGG_FIELD_NUMBER: _ClassVar[int]
        PLANTS_FIELD_NUMBER: _ClassVar[int]
        DRINK_PLANT_FIELD_NUMBER: _ClassVar[int]
        DRINK_ANIMAL_FIELD_NUMBER: _ClassVar[int]
        CHEESE_PLANT_FIELD_NUMBER: _ClassVar[int]
        CHEESE_ANIMAL_FIELD_NUMBER: _ClassVar[int]
        SEEDS_FIELD_NUMBER: _ClassVar[int]
        LEAVES_FIELD_NUMBER: _ClassVar[int]
        POWDER_PLANT_FIELD_NUMBER: _ClassVar[int]
        POWDER_CREATURE_FIELD_NUMBER: _ClassVar[int]
        GLOB_FIELD_NUMBER: _ClassVar[int]
        GLOB_PASTE_FIELD_NUMBER: _ClassVar[int]
        GLOB_PRESSED_FIELD_NUMBER: _ClassVar[int]
        LIQUID_PLANT_FIELD_NUMBER: _ClassVar[int]
        LIQUID_ANIMAL_FIELD_NUMBER: _ClassVar[int]
        LIQUID_MISC_FIELD_NUMBER: _ClassVar[int]
        PREPARED_MEALS_FIELD_NUMBER: _ClassVar[int]
        all: bool
        meat: _containers.RepeatedScalarFieldContainer[str]
        fish: _containers.RepeatedScalarFieldContainer[str]
        unprepared_fish: _containers.RepeatedScalarFieldContainer[str]
        egg: _containers.RepeatedScalarFieldContainer[str]
        plants: _containers.RepeatedScalarFieldContainer[str]
        drink_plant: _containers.RepeatedScalarFieldContainer[str]
        drink_animal: _containers.RepeatedScalarFieldContainer[str]
        cheese_plant: _containers.RepeatedScalarFieldContainer[str]
        cheese_animal: _containers.RepeatedScalarFieldContainer[str]
        seeds: _containers.RepeatedScalarFieldContainer[str]
        leaves: _containers.RepeatedScalarFieldContainer[str]
        powder_plant: _containers.RepeatedScalarFieldContainer[str]
        powder_creature: _containers.RepeatedScalarFieldContainer[str]
        glob: _containers.RepeatedScalarFieldContainer[str]
        glob_paste: _containers.RepeatedScalarFieldContainer[str]
        glob_pressed: _containers.RepeatedScalarFieldContainer[str]
        liquid_plant: _containers.RepeatedScalarFieldContainer[str]
        liquid_animal: _containers.RepeatedScalarFieldContainer[str]
        liquid_misc: _containers.RepeatedScalarFieldContainer[str]
        prepared_meals: bool
        def __init__(self, all: _Optional[bool] = ..., meat: _Optional[_Iterable[str]] = ..., fish: _Optional[_Iterable[str]] = ..., unprepared_fish: _Optional[_Iterable[str]] = ..., egg: _Optional[_Iterable[str]] = ..., plants: _Optional[_Iterable[str]] = ..., drink_plant: _Optional[_Iterable[str]] = ..., drink_animal: _Optional[_Iterable[str]] = ..., cheese_plant: _Optional[_Iterable[str]] = ..., cheese_animal: _Optional[_Iterable[str]] = ..., seeds: _Optional[_Iterable[str]] = ..., leaves: _Optional[_Iterable[str]] = ..., powder_plant: _Optional[_Iterable[str]] = ..., powder_creature: _Optional[_Iterable[str]] = ..., glob: _Optional[_Iterable[str]] = ..., glob_paste: _Optional[_Iterable[str]] = ..., glob_pressed: _Optional[_Iterable[str]] = ..., liquid_plant: _Optional[_Iterable[str]] = ..., liquid_animal: _Optional[_Iterable[str]] = ..., liquid_misc: _Optional[_Iterable[str]] = ..., prepared_meals: _Optional[bool] = ...) -> None: ...
    class FurnitureSet(_message.Message):
        __slots__ = ("all", "type", "other_mats", "mats", "quality_core", "quality_total")
        ALL_FIELD_NUMBER: _ClassVar[int]
        TYPE_FIELD_NUMBER: _ClassVar[int]
        OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        QUALITY_CORE_FIELD_NUMBER: _ClassVar[int]
        QUALITY_TOTAL_FIELD_NUMBER: _ClassVar[int]
        all: bool
        type: _containers.RepeatedScalarFieldContainer[str]
        other_mats: _containers.RepeatedScalarFieldContainer[str]
        mats: _containers.RepeatedScalarFieldContainer[str]
        quality_core: _containers.RepeatedScalarFieldContainer[str]
        quality_total: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., type: _Optional[_Iterable[str]] = ..., other_mats: _Optional[_Iterable[str]] = ..., mats: _Optional[_Iterable[str]] = ..., quality_core: _Optional[_Iterable[str]] = ..., quality_total: _Optional[_Iterable[str]] = ...) -> None: ...
    class RefuseSet(_message.Message):
        __slots__ = ("all", "type", "corpses", "body_parts", "skulls", "bones", "hair", "shells", "teeth", "horns", "fresh_raw_hide", "rotten_raw_hide")
        ALL_FIELD_NUMBER: _ClassVar[int]
        TYPE_FIELD_NUMBER: _ClassVar[int]
        CORPSES_FIELD_NUMBER: _ClassVar[int]
        BODY_PARTS_FIELD_NUMBER: _ClassVar[int]
        SKULLS_FIELD_NUMBER: _ClassVar[int]
        BONES_FIELD_NUMBER: _ClassVar[int]
        HAIR_FIELD_NUMBER: _ClassVar[int]
        SHELLS_FIELD_NUMBER: _ClassVar[int]
        TEETH_FIELD_NUMBER: _ClassVar[int]
        HORNS_FIELD_NUMBER: _ClassVar[int]
        FRESH_RAW_HIDE_FIELD_NUMBER: _ClassVar[int]
        ROTTEN_RAW_HIDE_FIELD_NUMBER: _ClassVar[int]
        all: bool
        type: _containers.RepeatedScalarFieldContainer[str]
        corpses: _containers.RepeatedScalarFieldContainer[str]
        body_parts: _containers.RepeatedScalarFieldContainer[str]
        skulls: _containers.RepeatedScalarFieldContainer[str]
        bones: _containers.RepeatedScalarFieldContainer[str]
        hair: _containers.RepeatedScalarFieldContainer[str]
        shells: _containers.RepeatedScalarFieldContainer[str]
        teeth: _containers.RepeatedScalarFieldContainer[str]
        horns: _containers.RepeatedScalarFieldContainer[str]
        fresh_raw_hide: bool
        rotten_raw_hide: bool
        def __init__(self, all: _Optional[bool] = ..., type: _Optional[_Iterable[str]] = ..., corpses: _Optional[_Iterable[str]] = ..., body_parts: _Optional[_Iterable[str]] = ..., skulls: _Optional[_Iterable[str]] = ..., bones: _Optional[_Iterable[str]] = ..., hair: _Optional[_Iterable[str]] = ..., shells: _Optional[_Iterable[str]] = ..., teeth: _Optional[_Iterable[str]] = ..., horns: _Optional[_Iterable[str]] = ..., fresh_raw_hide: _Optional[bool] = ..., rotten_raw_hide: _Optional[bool] = ...) -> None: ...
    class StoneSet(_message.Message):
        __slots__ = ("all", "mats")
        ALL_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        all: bool
        mats: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., mats: _Optional[_Iterable[str]] = ...) -> None: ...
    class OreSet(_message.Message):
        __slots__ = ("mats",)
        MATS_FIELD_NUMBER: _ClassVar[int]
        mats: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, mats: _Optional[_Iterable[str]] = ...) -> None: ...
    class AmmoSet(_message.Message):
        __slots__ = ("all", "type", "other_mats", "mats", "quality_core", "quality_total")
        ALL_FIELD_NUMBER: _ClassVar[int]
        TYPE_FIELD_NUMBER: _ClassVar[int]
        OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        QUALITY_CORE_FIELD_NUMBER: _ClassVar[int]
        QUALITY_TOTAL_FIELD_NUMBER: _ClassVar[int]
        all: bool
        type: _containers.RepeatedScalarFieldContainer[str]
        other_mats: _containers.RepeatedScalarFieldContainer[str]
        mats: _containers.RepeatedScalarFieldContainer[str]
        quality_core: _containers.RepeatedScalarFieldContainer[str]
        quality_total: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., type: _Optional[_Iterable[str]] = ..., other_mats: _Optional[_Iterable[str]] = ..., mats: _Optional[_Iterable[str]] = ..., quality_core: _Optional[_Iterable[str]] = ..., quality_total: _Optional[_Iterable[str]] = ...) -> None: ...
    class CoinSet(_message.Message):
        __slots__ = ("all", "mats")
        ALL_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        all: bool
        mats: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., mats: _Optional[_Iterable[str]] = ...) -> None: ...
    class BarsBlocksSet(_message.Message):
        __slots__ = ("all", "bars_other_mats", "blocks_other_mats", "bars_mats", "blocks_mats")
        ALL_FIELD_NUMBER: _ClassVar[int]
        BARS_OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        BLOCKS_OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        BARS_MATS_FIELD_NUMBER: _ClassVar[int]
        BLOCKS_MATS_FIELD_NUMBER: _ClassVar[int]
        all: bool
        bars_other_mats: _containers.RepeatedScalarFieldContainer[str]
        blocks_other_mats: _containers.RepeatedScalarFieldContainer[str]
        bars_mats: _containers.RepeatedScalarFieldContainer[str]
        blocks_mats: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., bars_other_mats: _Optional[_Iterable[str]] = ..., blocks_other_mats: _Optional[_Iterable[str]] = ..., bars_mats: _Optional[_Iterable[str]] = ..., blocks_mats: _Optional[_Iterable[str]] = ...) -> None: ...
    class GemsSet(_message.Message):
        __slots__ = ("all", "rough_other_mats", "cut_other_mats", "rough_mats", "cut_mats")
        ALL_FIELD_NUMBER: _ClassVar[int]
        ROUGH_OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        CUT_OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        ROUGH_MATS_FIELD_NUMBER: _ClassVar[int]
        CUT_MATS_FIELD_NUMBER: _ClassVar[int]
        all: bool
        rough_other_mats: _containers.RepeatedScalarFieldContainer[str]
        cut_other_mats: _containers.RepeatedScalarFieldContainer[str]
        rough_mats: _containers.RepeatedScalarFieldContainer[str]
        cut_mats: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., rough_other_mats: _Optional[_Iterable[str]] = ..., cut_other_mats: _Optional[_Iterable[str]] = ..., rough_mats: _Optional[_Iterable[str]] = ..., cut_mats: _Optional[_Iterable[str]] = ...) -> None: ...
    class FinishedGoodsSet(_message.Message):
        __slots__ = ("all", "type", "other_mats", "mats", "quality_core", "quality_total", "dyed", "undyed", "color")
        ALL_FIELD_NUMBER: _ClassVar[int]
        TYPE_FIELD_NUMBER: _ClassVar[int]
        OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        QUALITY_CORE_FIELD_NUMBER: _ClassVar[int]
        QUALITY_TOTAL_FIELD_NUMBER: _ClassVar[int]
        DYED_FIELD_NUMBER: _ClassVar[int]
        UNDYED_FIELD_NUMBER: _ClassVar[int]
        COLOR_FIELD_NUMBER: _ClassVar[int]
        all: bool
        type: _containers.RepeatedScalarFieldContainer[str]
        other_mats: _containers.RepeatedScalarFieldContainer[str]
        mats: _containers.RepeatedScalarFieldContainer[str]
        quality_core: _containers.RepeatedScalarFieldContainer[str]
        quality_total: _containers.RepeatedScalarFieldContainer[str]
        dyed: bool
        undyed: bool
        color: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., type: _Optional[_Iterable[str]] = ..., other_mats: _Optional[_Iterable[str]] = ..., mats: _Optional[_Iterable[str]] = ..., quality_core: _Optional[_Iterable[str]] = ..., quality_total: _Optional[_Iterable[str]] = ..., dyed: _Optional[bool] = ..., undyed: _Optional[bool] = ..., color: _Optional[_Iterable[str]] = ...) -> None: ...
    class LeatherSet(_message.Message):
        __slots__ = ("all", "mats", "dyed", "undyed", "color")
        ALL_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        DYED_FIELD_NUMBER: _ClassVar[int]
        UNDYED_FIELD_NUMBER: _ClassVar[int]
        COLOR_FIELD_NUMBER: _ClassVar[int]
        all: bool
        mats: _containers.RepeatedScalarFieldContainer[str]
        dyed: bool
        undyed: bool
        color: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., mats: _Optional[_Iterable[str]] = ..., dyed: _Optional[bool] = ..., undyed: _Optional[bool] = ..., color: _Optional[_Iterable[str]] = ...) -> None: ...
    class ClothSet(_message.Message):
        __slots__ = ("all", "thread_silk", "thread_plant", "thread_yarn", "thread_metal", "cloth_silk", "cloth_plant", "cloth_yarn", "cloth_metal", "dyed", "undyed", "color")
        ALL_FIELD_NUMBER: _ClassVar[int]
        THREAD_SILK_FIELD_NUMBER: _ClassVar[int]
        THREAD_PLANT_FIELD_NUMBER: _ClassVar[int]
        THREAD_YARN_FIELD_NUMBER: _ClassVar[int]
        THREAD_METAL_FIELD_NUMBER: _ClassVar[int]
        CLOTH_SILK_FIELD_NUMBER: _ClassVar[int]
        CLOTH_PLANT_FIELD_NUMBER: _ClassVar[int]
        CLOTH_YARN_FIELD_NUMBER: _ClassVar[int]
        CLOTH_METAL_FIELD_NUMBER: _ClassVar[int]
        DYED_FIELD_NUMBER: _ClassVar[int]
        UNDYED_FIELD_NUMBER: _ClassVar[int]
        COLOR_FIELD_NUMBER: _ClassVar[int]
        all: bool
        thread_silk: _containers.RepeatedScalarFieldContainer[str]
        thread_plant: _containers.RepeatedScalarFieldContainer[str]
        thread_yarn: _containers.RepeatedScalarFieldContainer[str]
        thread_metal: _containers.RepeatedScalarFieldContainer[str]
        cloth_silk: _containers.RepeatedScalarFieldContainer[str]
        cloth_plant: _containers.RepeatedScalarFieldContainer[str]
        cloth_yarn: _containers.RepeatedScalarFieldContainer[str]
        cloth_metal: _containers.RepeatedScalarFieldContainer[str]
        dyed: bool
        undyed: bool
        color: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., thread_silk: _Optional[_Iterable[str]] = ..., thread_plant: _Optional[_Iterable[str]] = ..., thread_yarn: _Optional[_Iterable[str]] = ..., thread_metal: _Optional[_Iterable[str]] = ..., cloth_silk: _Optional[_Iterable[str]] = ..., cloth_plant: _Optional[_Iterable[str]] = ..., cloth_yarn: _Optional[_Iterable[str]] = ..., cloth_metal: _Optional[_Iterable[str]] = ..., dyed: _Optional[bool] = ..., undyed: _Optional[bool] = ..., color: _Optional[_Iterable[str]] = ...) -> None: ...
    class WoodSet(_message.Message):
        __slots__ = ("all", "mats")
        ALL_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        all: bool
        mats: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., mats: _Optional[_Iterable[str]] = ...) -> None: ...
    class WeaponsSet(_message.Message):
        __slots__ = ("all", "weapon_type", "trapcomp_type", "other_mats", "mats", "quality_core", "quality_total", "usable", "unusable")
        ALL_FIELD_NUMBER: _ClassVar[int]
        WEAPON_TYPE_FIELD_NUMBER: _ClassVar[int]
        TRAPCOMP_TYPE_FIELD_NUMBER: _ClassVar[int]
        OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        QUALITY_CORE_FIELD_NUMBER: _ClassVar[int]
        QUALITY_TOTAL_FIELD_NUMBER: _ClassVar[int]
        USABLE_FIELD_NUMBER: _ClassVar[int]
        UNUSABLE_FIELD_NUMBER: _ClassVar[int]
        all: bool
        weapon_type: _containers.RepeatedScalarFieldContainer[str]
        trapcomp_type: _containers.RepeatedScalarFieldContainer[str]
        other_mats: _containers.RepeatedScalarFieldContainer[str]
        mats: _containers.RepeatedScalarFieldContainer[str]
        quality_core: _containers.RepeatedScalarFieldContainer[str]
        quality_total: _containers.RepeatedScalarFieldContainer[str]
        usable: bool
        unusable: bool
        def __init__(self, all: _Optional[bool] = ..., weapon_type: _Optional[_Iterable[str]] = ..., trapcomp_type: _Optional[_Iterable[str]] = ..., other_mats: _Optional[_Iterable[str]] = ..., mats: _Optional[_Iterable[str]] = ..., quality_core: _Optional[_Iterable[str]] = ..., quality_total: _Optional[_Iterable[str]] = ..., usable: _Optional[bool] = ..., unusable: _Optional[bool] = ...) -> None: ...
    class ArmorSet(_message.Message):
        __slots__ = ("all", "body", "head", "feet", "hands", "legs", "shield", "other_mats", "mats", "quality_core", "quality_total", "usable", "unusable", "dyed", "undyed", "color")
        ALL_FIELD_NUMBER: _ClassVar[int]
        BODY_FIELD_NUMBER: _ClassVar[int]
        HEAD_FIELD_NUMBER: _ClassVar[int]
        FEET_FIELD_NUMBER: _ClassVar[int]
        HANDS_FIELD_NUMBER: _ClassVar[int]
        LEGS_FIELD_NUMBER: _ClassVar[int]
        SHIELD_FIELD_NUMBER: _ClassVar[int]
        OTHER_MATS_FIELD_NUMBER: _ClassVar[int]
        MATS_FIELD_NUMBER: _ClassVar[int]
        QUALITY_CORE_FIELD_NUMBER: _ClassVar[int]
        QUALITY_TOTAL_FIELD_NUMBER: _ClassVar[int]
        USABLE_FIELD_NUMBER: _ClassVar[int]
        UNUSABLE_FIELD_NUMBER: _ClassVar[int]
        DYED_FIELD_NUMBER: _ClassVar[int]
        UNDYED_FIELD_NUMBER: _ClassVar[int]
        COLOR_FIELD_NUMBER: _ClassVar[int]
        all: bool
        body: _containers.RepeatedScalarFieldContainer[str]
        head: _containers.RepeatedScalarFieldContainer[str]
        feet: _containers.RepeatedScalarFieldContainer[str]
        hands: _containers.RepeatedScalarFieldContainer[str]
        legs: _containers.RepeatedScalarFieldContainer[str]
        shield: _containers.RepeatedScalarFieldContainer[str]
        other_mats: _containers.RepeatedScalarFieldContainer[str]
        mats: _containers.RepeatedScalarFieldContainer[str]
        quality_core: _containers.RepeatedScalarFieldContainer[str]
        quality_total: _containers.RepeatedScalarFieldContainer[str]
        usable: bool
        unusable: bool
        dyed: bool
        undyed: bool
        color: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., body: _Optional[_Iterable[str]] = ..., head: _Optional[_Iterable[str]] = ..., feet: _Optional[_Iterable[str]] = ..., hands: _Optional[_Iterable[str]] = ..., legs: _Optional[_Iterable[str]] = ..., shield: _Optional[_Iterable[str]] = ..., other_mats: _Optional[_Iterable[str]] = ..., mats: _Optional[_Iterable[str]] = ..., quality_core: _Optional[_Iterable[str]] = ..., quality_total: _Optional[_Iterable[str]] = ..., usable: _Optional[bool] = ..., unusable: _Optional[bool] = ..., dyed: _Optional[bool] = ..., undyed: _Optional[bool] = ..., color: _Optional[_Iterable[str]] = ...) -> None: ...
    class CorpsesSet(_message.Message):
        __slots__ = ("all", "corpses")
        ALL_FIELD_NUMBER: _ClassVar[int]
        CORPSES_FIELD_NUMBER: _ClassVar[int]
        all: bool
        corpses: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., corpses: _Optional[_Iterable[str]] = ...) -> None: ...
    class SheetSet(_message.Message):
        __slots__ = ("all", "paper", "parchment")
        ALL_FIELD_NUMBER: _ClassVar[int]
        PAPER_FIELD_NUMBER: _ClassVar[int]
        PARCHMENT_FIELD_NUMBER: _ClassVar[int]
        all: bool
        paper: _containers.RepeatedScalarFieldContainer[str]
        parchment: _containers.RepeatedScalarFieldContainer[str]
        def __init__(self, all: _Optional[bool] = ..., paper: _Optional[_Iterable[str]] = ..., parchment: _Optional[_Iterable[str]] = ...) -> None: ...
    MAX_BARRELS_FIELD_NUMBER: _ClassVar[int]
    MAX_BINS_FIELD_NUMBER: _ClassVar[int]
    MAX_WHEELBARROWS_FIELD_NUMBER: _ClassVar[int]
    USE_LINKS_ONLY_FIELD_NUMBER: _ClassVar[int]
    ALLOW_ORGANIC_FIELD_NUMBER: _ClassVar[int]
    ALLOW_INORGANIC_FIELD_NUMBER: _ClassVar[int]
    AMMO_FIELD_NUMBER: _ClassVar[int]
    ANIMALS_FIELD_NUMBER: _ClassVar[int]
    ARMOR_FIELD_NUMBER: _ClassVar[int]
    BARSBLOCKS_FIELD_NUMBER: _ClassVar[int]
    CLOTH_FIELD_NUMBER: _ClassVar[int]
    COIN_FIELD_NUMBER: _ClassVar[int]
    FINISHED_GOODS_FIELD_NUMBER: _ClassVar[int]
    FOOD_FIELD_NUMBER: _ClassVar[int]
    FURNITURE_FIELD_NUMBER: _ClassVar[int]
    GEMS_FIELD_NUMBER: _ClassVar[int]
    LEATHER_FIELD_NUMBER: _ClassVar[int]
    CORPSES_V50_FIELD_NUMBER: _ClassVar[int]
    REFUSE_FIELD_NUMBER: _ClassVar[int]
    SHEET_FIELD_NUMBER: _ClassVar[int]
    STONE_FIELD_NUMBER: _ClassVar[int]
    WEAPONS_FIELD_NUMBER: _ClassVar[int]
    WOOD_FIELD_NUMBER: _ClassVar[int]
    CORPSES_FIELD_NUMBER: _ClassVar[int]
    ORE_FIELD_NUMBER: _ClassVar[int]
    UNKNOWN1_FIELD_NUMBER: _ClassVar[int]
    max_barrels: int
    max_bins: int
    max_wheelbarrows: int
    use_links_only: bool
    allow_organic: bool
    allow_inorganic: bool
    ammo: StockpileSettings.AmmoSet
    animals: StockpileSettings.AnimalsSet
    armor: StockpileSettings.ArmorSet
    barsblocks: StockpileSettings.BarsBlocksSet
    cloth: StockpileSettings.ClothSet
    coin: StockpileSettings.CoinSet
    finished_goods: StockpileSettings.FinishedGoodsSet
    food: StockpileSettings.FoodSet
    furniture: StockpileSettings.FurnitureSet
    gems: StockpileSettings.GemsSet
    leather: StockpileSettings.LeatherSet
    corpses_v50: StockpileSettings.CorpsesSet
    refuse: StockpileSettings.RefuseSet
    sheet: StockpileSettings.SheetSet
    stone: StockpileSettings.StoneSet
    weapons: StockpileSettings.WeaponsSet
    wood: StockpileSettings.WoodSet
    corpses: bool
    ore: StockpileSettings.OreSet
    unknown1: int
    def __init__(self, max_barrels: _Optional[int] = ..., max_bins: _Optional[int] = ..., max_wheelbarrows: _Optional[int] = ..., use_links_only: _Optional[bool] = ..., allow_organic: _Optional[bool] = ..., allow_inorganic: _Optional[bool] = ..., ammo: _Optional[_Union[StockpileSettings.AmmoSet, _Mapping]] = ..., animals: _Optional[_Union[StockpileSettings.AnimalsSet, _Mapping]] = ..., armor: _Optional[_Union[StockpileSettings.ArmorSet, _Mapping]] = ..., barsblocks: _Optional[_Union[StockpileSettings.BarsBlocksSet, _Mapping]] = ..., cloth: _Optional[_Union[StockpileSettings.ClothSet, _Mapping]] = ..., coin: _Optional[_Union[StockpileSettings.CoinSet, _Mapping]] = ..., finished_goods: _Optional[_Union[StockpileSettings.FinishedGoodsSet, _Mapping]] = ..., food: _Optional[_Union[StockpileSettings.FoodSet, _Mapping]] = ..., furniture: _Optional[_Union[StockpileSettings.FurnitureSet, _Mapping]] = ..., gems: _Optional[_Union[StockpileSettings.GemsSet, _Mapping]] = ..., leather: _Optional[_Union[StockpileSettings.LeatherSet, _Mapping]] = ..., corpses_v50: _Optional[_Union[StockpileSettings.CorpsesSet, _Mapping]] = ..., refuse: _Optional[_Union[StockpileSettings.RefuseSet, _Mapping]] = ..., sheet: _Optional[_Union[StockpileSettings.SheetSet, _Mapping]] = ..., stone: _Optional[_Union[StockpileSettings.StoneSet, _Mapping]] = ..., weapons: _Optional[_Union[StockpileSettings.WeaponsSet, _Mapping]] = ..., wood: _Optional[_Union[StockpileSettings.WoodSet, _Mapping]] = ..., corpses: _Optional[bool] = ..., ore: _Optional[_Union[StockpileSettings.OreSet, _Mapping]] = ..., unknown1: _Optional[int] = ...) -> None: ...
