# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a = False
def fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a, unit_014c0c98be34, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2a8bed8a9b9
    if not _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a:
        from pcc_electron.runtime.units.runtime_source import electron_menu_metadata_11315281d0 as unit_014c0c98be34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a = True
    try:
        value_4 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c(state)
        local_t2p_l19_4c1a73dcb3_4 = value_4
        local_t2p_l20_414de710bd_5 = 0.0
        while True:
            value_7 = local_t2p_l20_414de710bd_5
            value_8 = local_t2p_l19_4c1a73dcb3_4
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = len(value_9.cells)
            value_11 = int(value_10) & ((1 << 64) - 1)
            value_12 = float(value_11)
            value_13 = value_7 < value_12
            value_14 = value_13
            if not value_14:
                break
            try:
                value_15 = local_t2p_l19_4c1a73dcb3_4
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = local_t2p_l20_414de710bd_5
                value_18 = value_17
                if math.isnan(value_18):
                    value_18 = 0
                elif math.isinf(value_18):
                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                else:
                    value_18 = int(value_18)
                value_19 = int(value_18) & ((1 << 64) - 1)
                if value_19 < 0 or value_19 >= len(value_16.cells):
                    raise PortableFault(1, None)
                value_20 = value_16.cells[value_19]
                value_20 = value_20._value if not value_20._state else value_20.get()
                local_t2p_l21_5df930dc86_20 = value_20
                value_22 = local_t2p_l21_5df930dc86_20
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22._value if not value_22._state else value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = local_t2p_l17_abcbcd630c_1
                value_26 = value_24 == value_25
                if value_26:
                    value_27 = local_t2p_l21_5df930dc86_20
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27._value if not value_27._state else value_27.get()
                    value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                    value_30 = local_t2p_l21_5df930dc86_20
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30._value if not value_30._state else value_30.get()
                    value_32 = (value_31._fields[5].get() if value_31._addressed & (1 << 5) else value_31._fields[5])
                    value_33 = local_t2p_l21_5df930dc86_20
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33._value if not value_33._state else value_33.get()
                    value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                    value_36 = local_t2p_l21_5df930dc86_20
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36._value if not value_36._state else value_36.get()
                    value_38 = (value_37._fields[7].get() if value_37._addressed & (1 << 7) else value_37._fields[7])
                    value_39 = local_t2p_l16_0ee134e0ea_0
                    value_40 = _Cell(value_39)
                    value_41 = local_t2p_l18_8601e4b9fd_2
                    value_42 = _Cell(value_41)
                    def value_43(capture0, capture1):
                        def invoke(argument2, argument3, argument4, argument5):
                            return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                        def clone():
                            value_44 = capture0._value if not capture0._state else capture0.get()
                            value_45 = _Cell(value_44)
                            value_46 = capture1._value if not capture1._state else capture1.get()
                            value_47 = value_46.clone() if value_46 is not None else None
                            value_48 = _Cell(value_47)
                            return value_43(value_45, value_48)
                        return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5), (state, capture0, capture1,))
                    value_49 = value_43(value_40, value_42)
                    value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_29, value_32, value_35, value_38, True, value_49, True)
                    return value_50
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_51 = local_t2p_l20_414de710bd_5
                value_52 = value_51 + 1.0
                local_t2p_l20_414de710bd_5 = value_52
            except _Continue:
                continue
            except _Break:
                break
        value_53 = local_t2p_l17_abcbcd630c_1
        value_54 = "t2p: missing original Menu callable metadata: " + value_53
        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_54, True)
        return value_55
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119 = False
def fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119 = True
    try:
        value_3 = local_t2p_l28_fa5f01525c_0
        value_4 = local_t2p_l29_4c5d1997b2_1
        value_5 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_3, value_4, True)
        value_6 = value_5
        if value_5:
            value_7 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
            value_8 = local_t2p_l28_fa5f01525c_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l29_4c5d1997b2_1
            value_11 = _Cell(value_10)
            def value_12(capture0, capture1):
                def invoke():
                    return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788(state, capture0, capture1)
                def clone():
                    value_13 = capture0._value if not capture0._state else capture0.get()
                    value_14 = _Cell(value_13)
                    value_15 = capture1._value if not capture1._state else capture1.get()
                    value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                    value_17 = _Cell(value_16)
                    return value_12(value_14, value_17)
                return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788), (state, capture0, capture1,))
            value_18 = value_12(value_9, value_11)
            value_19 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_7, "hasOwn", value_18, True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
            value_6 = value_20
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70(state, local_t2p_l231_a364d5672e_0, local_t2p_l232_30d45adcf1_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70"
    if not _by_value:
        local_t2p_l231_a364d5672e_0 = local_t2p_l231_a364d5672e_0._value if not local_t2p_l231_a364d5672e_0._state else local_t2p_l231_a364d5672e_0.get()
        local_t2p_l232_30d45adcf1_1 = local_t2p_l232_30d45adcf1_1._value if not local_t2p_l232_30d45adcf1_1._state else local_t2p_l232_30d45adcf1_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70, unit_42844f8c6129, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70 = True
    try:
        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "accelerator", True)
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l231_a364d5672e_0
        value_6 = local_t2p_l232_30d45adcf1_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "role", True)
        value_8 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, value_5, value_7, True)
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_4, value_9], 2)
        local_t2p_l233_e0ea624ee3_10 = _Cell(value_10)
        value_12 = local_t2p_l233_e0ea624ee3_10
        value_13 = value_12
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1 = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "visible", True)
        value_2 = _Cell(value_1)
        value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l242_b6edf2537f_5 = _Cell(value_5)
        value_7 = local_t2p_l242_b6edf2537f_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816"
    if not _by_value:
        local_t2p_l248_babe08786a_0 = local_t2p_l248_babe08786a_0._value if not local_t2p_l248_babe08786a_0._state else local_t2p_l248_babe08786a_0.get()
    _leaf_result = None
    value_4 = local_t2p_l248_babe08786a_0
    if value_4 is None:
        raise PortableFault(1, None)
    value_5 = value_4._value if not value_4._state else value_4.get()
    _leaf_result = value_5
    return _leaf_result

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8(state, local_t2p_l266_fee92970db_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8"
    if not _by_value:
        local_t2p_l266_fee92970db_0 = local_t2p_l266_fee92970db_0._value if not local_t2p_l266_fee92970db_0._state else local_t2p_l266_fee92970db_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8 = True
    try:
        value_2 = local_t2p_l266_fee92970db_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "commandId", True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l267_652bd99482_5 = _Cell(value_5)
        value_7 = local_t2p_l267_652bd99482_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256"
    if not _by_value:
        local_t2p_l315_124c45f2b1_0 = local_t2p_l315_124c45f2b1_0._value if not local_t2p_l315_124c45f2b1_0._state else local_t2p_l315_124c45f2b1_0.get()
        local_t2p_l316_152145f1e3_1 = local_t2p_l316_152145f1e3_1._value if not local_t2p_l316_152145f1e3_1._state else local_t2p_l316_152145f1e3_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256 = True
    try:
        value_3 = local_t2p_l315_124c45f2b1_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l316_152145f1e3_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "commandId", True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l316_152145f1e3_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "label", True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_4, value_7, value_10], 3)
        local_t2p_l317_421895d534_11 = _Cell(value_11)
        value_13 = local_t2p_l317_421895d534_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6"
    if not _by_value:
        local_t2p_l370_2b87c65c33_0 = local_t2p_l370_2b87c65c33_0._value if not local_t2p_l370_2b87c65c33_0._state else local_t2p_l370_2b87c65c33_0.get()
        local_t2p_l371_6ecd3c440e_1 = local_t2p_l371_6ecd3c440e_1._value if not local_t2p_l371_6ecd3c440e_1._state else local_t2p_l371_6ecd3c440e_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6 = True
    try:
        value_5 = local_t2p_l370_2b87c65c33_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
        value_10 = local_t2p_l371_6ecd3c440e_1
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_10, True)
        if value_9 is None:
            raise PortableFault(1, None)
        value_12 = value_9.invoke(value_11)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9(state, local_t2p_l377_3c3776ac74_0, local_t2p_l378_4cbf8bf8ea_1, local_t2p_l379_bc5cb47596_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9"
    if not _by_value:
        local_t2p_l377_3c3776ac74_0 = local_t2p_l377_3c3776ac74_0._value if not local_t2p_l377_3c3776ac74_0._state else local_t2p_l377_3c3776ac74_0.get()
        local_t2p_l378_4cbf8bf8ea_1 = local_t2p_l378_4cbf8bf8ea_1._value if not local_t2p_l378_4cbf8bf8ea_1._state else local_t2p_l378_4cbf8bf8ea_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9 = True
    try:
        value_4 = local_t2p_l377_3c3776ac74_0
        value_5 = local_t2p_l378_4cbf8bf8ea_1
        value_6 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0(state, local_t2p_l383_c3ad26a57c_0, local_t2p_l384_0b8bfe78f7_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0"
    if not _by_value:
        local_t2p_l383_c3ad26a57c_0 = local_t2p_l383_c3ad26a57c_0._value if not local_t2p_l383_c3ad26a57c_0._state else local_t2p_l383_c3ad26a57c_0.get()
        local_t2p_l384_0b8bfe78f7_1 = local_t2p_l384_0b8bfe78f7_1._value if not local_t2p_l384_0b8bfe78f7_1._state else local_t2p_l384_0b8bfe78f7_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0, unit_51fda80c043a, unit_63d147cc25ef, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0 = True
    try:
        value_3 = local_t2p_l383_c3ad26a57c_0
        value_4 = local_t2p_l384_0b8bfe78f7_1
        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, 0.0, True)
        value_6 = local_t2p_l384_0b8bfe78f7_1
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 1.0, True)
        value_8 = unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff(state, value_3, value_5, value_7, True)
        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a(state, local_t2p_l414_2e85eb511f_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a"
    if not _by_value:
        local_t2p_l414_2e85eb511f_0 = local_t2p_l414_2e85eb511f_0._value if not local_t2p_l414_2e85eb511f_0._state else local_t2p_l414_2e85eb511f_0.get()
    try:
        value_2 = local_t2p_l414_2e85eb511f_0
        value_3 = _Cell(value_2)
        value_4 = _Vector([value_3], 1)
        local_t2p_l415_301f0c8f2d_4 = _Cell(value_4)
        value_6 = local_t2p_l415_301f0c8f2d_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc"
    if not _by_value:
        local_t2p_l435_db9aa165d2_0 = local_t2p_l435_db9aa165d2_0._value if not local_t2p_l435_db9aa165d2_0._state else local_t2p_l435_db9aa165d2_0.get()
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc, unit_2d0000460530, unit_628c875e6a60, unit_bc6881a8b4aa, unit_c88a2e835aed, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc = True
    try:
        value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_5 = local_t2p_l436_f9299e6a57_1
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke():
                return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a(state, capture0)
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_4, "keys", value_11, True)
        value_13 = local_t2p_l435_db9aa165d2_0
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l436_f9299e6a57_1
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1):
            def invoke(argument2):
                return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                return value_17(value_19, value_22)
            return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979), (state, capture0, capture1,))
        value_23 = value_17(value_14, value_16)
        value_24 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_12, value_23, True)
        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27(state, local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27"
    if not _by_value:
        local_t2p_l444_0c7325cf67_0 = local_t2p_l444_0c7325cf67_0._value if not local_t2p_l444_0c7325cf67_0._state else local_t2p_l444_0c7325cf67_0.get()
        local_t2p_l445_8af2c7bced_1 = local_t2p_l445_8af2c7bced_1._value if not local_t2p_l445_8af2c7bced_1._state else local_t2p_l445_8af2c7bced_1.get()
        local_t2p_l446_a340583acc_2 = local_t2p_l446_a340583acc_2._value if not local_t2p_l446_a340583acc_2._state else local_t2p_l446_a340583acc_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27, unit_51fda80c043a, unit_7d7329cf44ae
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27 = True
    try:
        value_4 = local_t2p_l444_0c7325cf67_0
        value_5 = local_t2p_l445_8af2c7bced_1
        value_6 = local_t2p_l446_a340583acc_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42(state, value_4, value_5, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a(state, local_t2p_l476_ffeb3cef7b_0, local_t2p_l477_c38470c0d3_1, local_t2p_l478_ae37251f97_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a"
    if not _by_value:
        local_t2p_l476_ffeb3cef7b_0 = local_t2p_l476_ffeb3cef7b_0._value if not local_t2p_l476_ffeb3cef7b_0._state else local_t2p_l476_ffeb3cef7b_0.get()
        local_t2p_l478_ae37251f97_2 = local_t2p_l478_ae37251f97_2._value if not local_t2p_l478_ae37251f97_2._state else local_t2p_l478_ae37251f97_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a, unit_51fda80c043a, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a = True
    try:
        value_4 = local_t2p_l476_ffeb3cef7b_0
        value_5 = local_t2p_l478_ae37251f97_2
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        value_7 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b(state, value_4, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l484_6f79ce13b2_1 = _Cell(value_1)
        value_3 = local_t2p_l484_6f79ce13b2_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value
