# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf(state, local_t2p_l13132_6deb32e5e6_0, local_t2p_l13133_670e9cfd7e_1, local_t2p_l13134_2900d94a4f_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf = True
    with state._heap.frame(state, (local_t2p_l13132_6deb32e5e6_0, local_t2p_l13133_670e9cfd7e_1, local_t2p_l13134_2900d94a4f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97(state, local_t2p_l13193_0d18b27595_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97 = True
    with state._heap.frame(state, (local_t2p_l13193_0d18b27595_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l13193_0d18b27595_0.get()
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_5, value_8], 2))
                        local_t2p_l13194_6c047c8d5c_9 = _roots.bind(_Cell(value_9))
                    value_11 = _roots.keep(local_t2p_l13194_6c047c8d5c_9)
                    value_12 = _roots.keep(value_11)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("enabled")
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(True)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l13195_1bc94c67c7_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l13195_1bc94c67c7_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005(state, local_t2p_l13227_b7a7907d29_0, local_t2p_l13228_ce70971479_1, local_t2p_l13229_9bbb925d93_2, local_t2p_l13230_3abcc724cb_3, local_t2p_l13231_2f2b838de3_4):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005, unit_51fda80c043a, unit_628c875e6a60, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b1f6539e7382, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005 = True
    with state._heap.frame(state, (local_t2p_l13227_b7a7907d29_0, local_t2p_l13228_ce70971479_1, local_t2p_l13229_9bbb925d93_2, local_t2p_l13230_3abcc724cb_3, local_t2p_l13231_2f2b838de3_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l13227_b7a7907d29_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l13228_ce70971479_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("role")
                _roots.operands[-1].append(value_11)
                value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_7, value_13)
                value_15 = _roots.keep(not (value_14))
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l13228_ce70971479_1.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell("type")
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell("checkbox")
                    _roots.operands[-1].append(value_23)
                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_22, value_25)
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l13228_ce70971479_1.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("type")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell("radio")
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_33, value_36)
                        value_27 = value_37
                    value_16 = value_27
                if value_16:
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l13228_ce70971479_1.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell("checked")
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l13228_ce70971479_1.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell("checked")
                        _roots.operands[-1].append(value_45)
                        value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_44, value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_47)
                        value_49 = _roots.keep(not (value_48))
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_40, value_41, value_52)
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l13228_ce70971479_1.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = _Cell("role")
                _roots.operands[-1].append(value_57)
                value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_56, value_57)
                _roots.operands[-1].append(value_58)
                local_t2p_l13232_909b64ac32_58 = _roots.bind(_Cell(value_58))
            with _roots.heap.statement_context:
                value_60 = local_t2p_l13227_b7a7907d29_0.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = local_t2p_l13232_909b64ac32_58.get()
                _roots.operands[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l13231_2f2b838de3_4.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(1.0)
                _roots.operands[-1].append(value_67)
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_66, value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = local_t2p_l13231_2f2b838de3_4.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(2.0)
                _roots.operands[-1].append(value_72)
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_71, value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9(state, value_61, value_64, value_69, value_74)
                value_76 = _roots.keep(not (value_75))
                if value_76:
                    with _roots.heap.statement_context:
                        value_77 = local_t2p_l13229_9bbb925d93_2.get()
                        _roots.operands[-1].append(value_77)
                        value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_79)
                        value_81 = value_80 == "function"
                        if value_81:
                            with _roots.heap.statement_context:
                                value_82 = local_t2p_l13229_9bbb925d93_2.get()
                                _roots.operands[-1].append(value_82)
                                value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                _roots.operands[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _roots.operands[-1].append(value_86)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_87 = local_t2p_l13228_ce70971479_1.get()
                                        _roots.operands[-1].append(value_87)
                                        value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                                        _roots.operands[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _roots.operands[-1].append(value_89)
                                        value_90 = local_t2p_l13231_2f2b838de3_4.get()
                                        _roots.operands[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _roots.operands[-1].append(value_91)
                                        value_92 = _Cell(1.0)
                                        _roots.operands[-1].append(value_92)
                                        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_91, value_92)
                                        _roots.operands[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _roots.operands[-1].append(value_94)
                                        value_95 = local_t2p_l13231_2f2b838de3_4.get()
                                        _roots.operands[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _roots.operands[-1].append(value_96)
                                        value_97 = _Cell(0.0)
                                        _roots.operands[-1].append(value_97)
                                        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_96, value_97)
                                        _roots.operands[-1].append(value_98)
                                        value_99 = _Cell(value_98)
                                        _roots.operands[-1].append(value_99)
                                        value_100 = _roots.keep(_Vector([value_89, value_94, value_99], 3))
                                        local_t2p_l13233_a41fdb0da5_100 = _roots.bind(_Cell(value_100))
                                    value_102 = _roots.keep(local_t2p_l13233_a41fdb0da5_100)
                                    value_103 = _roots.keep(value_102)
                                value_104 = _Cell(value_103)
                                _roots.operands[-1].append(value_104)
                                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_84, value_86, value_104)
                                _roots.operands[-1].append(value_105)
                        else:
                            with _roots.heap.statement_context:
                                value_106 = local_t2p_l13228_ce70971479_1.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                _roots.operands[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _roots.operands[-1].append(value_108)
                                value_109 = _Cell("selector")
                                _roots.operands[-1].append(value_109)
                                value_110 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_108, value_109)
                                _roots.operands[-1].append(value_110)
                                value_111 = value_110.tag
                                value_112 = value_111 == 4
                                if value_112:
                                    with _roots.heap.statement_context:
                                        value_113 = local_t2p_l13227_b7a7907d29_0.get()
                                        _roots.operands[-1].append(value_113)
                                        if value_113 is None:
                                            raise PortableFault(1, None)
                                        value_114 = value_113.get()
                                        _roots.operands[-1].append(value_114)
                                        value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                                        _roots.operands[-1].append(value_115)
                                        value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                                        _roots.operands[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _roots.operands[-1].append(value_117)
                                        value_118 = _Cell("sendActionToFirstResponder")
                                        _roots.operands[-1].append(value_118)
                                        value_119 = local_t2p_l13228_ce70971479_1.get()
                                        _roots.operands[-1].append(value_119)
                                        value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                        _roots.operands[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _roots.operands[-1].append(value_121)
                                        def value_122(capture0):
                                            def invoke():
                                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f(state, capture0)
                                            def clone():
                                                value_123 = capture0.get()
                                                value_124 = _storage._copy_37f69ecb266d05(value_123, True)
                                                value_125 = _Cell(value_124)
                                                return value_122(value_125)
                                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f), (state, capture0,))
                                        value_126 = _roots.keep(value_122(value_121))
                                        value_127 = _Cell(value_126)
                                        _roots.operands[-1].append(value_127)
                                        value_128 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_117, value_118, value_127)
                                        _roots.operands[-1].append(value_128)
                                else:
                                    pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_129 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_129)
                _roots.operands[0].append(value_129)
                return value_129
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l13234_161ca6ffb9_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l13234_161ca6ffb9_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020(state, local_t2p_l13306_a5ab9b28d9_0, local_t2p_l13307_bdc7ec1e51_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020 = True
    with state._heap.frame(state, (local_t2p_l13306_a5ab9b28d9_0, local_t2p_l13307_bdc7ec1e51_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea(state, local_t2p_l13339_f61e359e87_0, local_t2p_l13340_d78f4320df_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea, unit_7d7329cf44ae, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea = True
    with state._heap.frame(state, (local_t2p_l13339_f61e359e87_0, local_t2p_l13340_d78f4320df_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13339_f61e359e87_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13340_d78f4320df_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13340_d78f4320df_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(1.0)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd(state, value_5, value_10, value_15)
            with _roots.heap.statement_context:
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7(state, local_t2p_l13370_67ee39135d_0, local_t2p_l13371_074155f37b_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_628c875e6a60, unit_8bbb157562b1, unit_978244ecfe9e, unit_b1f6539e7382, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7 = True
    with state._heap.frame(state, (local_t2p_l13370_67ee39135d_0, local_t2p_l13371_074155f37b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13370_67ee39135d_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("items")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l13372_de5461f482_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l13371_074155f37b_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l13373_458f983916_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l13372_de5461f482_7.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("find")
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l13373_458f983916_12.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0):
                    def invoke():
                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160(state, capture0)
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_21(value_24)
                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160), (state, capture0,))
                value_25 = _roots.keep(value_21(value_20))
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_16, value_17, value_26)
                _roots.operands[-1].append(value_27)
                local_t2p_l13374_fa684bf0a2_27 = _roots.bind(_Cell(value_27))
            with _roots.heap.statement_context:
                value_29 = local_t2p_l13374_fa684bf0a2_27.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_31)
                value_33 = _roots.keep(not (value_32))
                if value_33:
                    with _roots.heap.statement_context:
                        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_34)
                        local_t2p_l13374_fa684bf0a2_27.value = _storage._store_37f69ecb266d05(local_t2p_l13374_fa684bf0a2_27.value, value_34)
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l13375_bfcd0284a3_34 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l13374_fa684bf0a2_27.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_38)
                            value_40 = _roots.keep(not (value_39))
                            value_41 = value_40
                            if value_40:
                                value_42 = local_t2p_l13375_bfcd0284a3_34
                                value_43 = local_t2p_l13372_de5461f482_7.get()
                                _roots.operands[-1].append(value_43)
                                value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell("length")
                                _roots.operands[-1].append(value_46)
                                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_45, value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_48)
                                value_50 = value_42 < value_49
                                value_41 = value_50
                            value_51 = value_41
                        if not value_51:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_52 = local_t2p_l13372_de5461f482_7.get()
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _roots.operands[-1].append(value_54)
                                    value_55 = local_t2p_l13375_bfcd0284a3_34
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_54, value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell("submenu")
                                    _roots.operands[-1].append(value_59)
                                    value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_58, value_59)
                                    _roots.operands[-1].append(value_60)
                                    local_t2p_l13376_ebd42b4047_60 = _roots.bind(_Cell(value_60))
                                with _roots.heap.statement_context:
                                    value_62 = local_t2p_l13376_ebd42b4047_60.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_64)
                                    if value_65:
                                        def value_66():
                                            nonlocal local_t2p_l13375_bfcd0284a3_34
                                            with _roots.heap.statement_context:
                                                value_67 = local_t2p_l13376_ebd42b4047_60.get()
                                                _roots.operands[-1].append(value_67)
                                                value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                                _roots.operands[-1].append(value_68)
                                                value_69 = _Cell(value_68)
                                                _roots.operands[-1].append(value_69)
                                                value_70 = _Cell("getMenuItemById")
                                                _roots.operands[-1].append(value_70)
                                                value_71 = local_t2p_l13373_458f983916_12.get()
                                                _roots.operands[-1].append(value_71)
                                                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                                _roots.operands[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _roots.operands[-1].append(value_73)
                                                def value_74(capture0):
                                                    def invoke():
                                                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a(state, capture0)
                                                    def clone():
                                                        value_75 = capture0.get()
                                                        value_76 = _storage._copy_37f69ecb266d05(value_75, True)
                                                        value_77 = _Cell(value_76)
                                                        return value_74(value_77)
                                                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a), (state, capture0,))
                                                value_78 = _roots.keep(value_74(value_73))
                                                value_79 = _Cell(value_78)
                                                _roots.operands[-1].append(value_79)
                                                value_80 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_69, value_70, value_79)
                                                _roots.operands[-1].append(value_80)
                                                local_t2p_l13374_fa684bf0a2_27.value = _storage._store_37f69ecb266d05(local_t2p_l13374_fa684bf0a2_27.value, value_80)
                                        value_66()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_81 = local_t2p_l13375_bfcd0284a3_34
                                value_82 = value_81 + 1.0
                                local_t2p_l13375_bfcd0284a3_34 = value_82
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_83 = local_t2p_l13374_fa684bf0a2_27.get()
                value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64(state, local_t2p_l13392_bb800b76de_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64"
    with state._heap.frame(state, (local_t2p_l13392_bb800b76de_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l13392_bb800b76de_0.get()
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l13393_0eb8497d49_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l13393_0eb8497d49_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4(state, local_t2p_l13395_6b79a8ead4_0) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4, unit_0b1c3bff8510, unit_628c875e6a60, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4 = True
    with state._heap.frame(state, (local_t2p_l13395_6b79a8ead4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l13395_6b79a8ead4_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("submenu")
                _roots.operands[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l13395_6b79a8ead4_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("submenu")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("_callMenuWillShow")
                        _roots.operands[-1].append(value_15)
                        def value_16():
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5(state)
                            def clone():
                                return value_16()
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5), (state, ))
                        value_17 = _roots.keep(value_16())
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_14, value_15, value_18)
                        _roots.operands[-1].append(value_19)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35(state, local_t2p_l13420_c425cf8044_0, local_t2p_l13421_8b81adda01_1, local_t2p_l13422_9621824403_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l13420_c425cf8044_0.get()
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
            value_7 = _storage._copy_37f69ecb266d05(value_6, False)
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l13420_c425cf8044_0, local_t2p_l13421_8b81adda01_1, local_t2p_l13422_9621824403_2, _leaf_result))

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l13436_0f005266be_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l13436_0f005266be_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value
