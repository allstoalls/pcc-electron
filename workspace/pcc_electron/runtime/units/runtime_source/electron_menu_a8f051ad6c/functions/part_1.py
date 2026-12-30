# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05 = False
def fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05"
    global _linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05 = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Menu requires its native desktop host", True)
        return value_1
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50(state, local_t2p_l177_6943ff4e80_0) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50"
    try:
        value_2 = fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945"
    try:
        value_1 = fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465"
    try:
        value_4 = fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788"
    if not _by_value:
        local_t2p_l202_29620d5fd4_0 = local_t2p_l202_29620d5fd4_0._value if not local_t2p_l202_29620d5fd4_0._state else local_t2p_l202_29620d5fd4_0.get()
        local_t2p_l203_4e0e49947a_1 = local_t2p_l203_4e0e49947a_1._value if not local_t2p_l203_4e0e49947a_1._state else local_t2p_l203_4e0e49947a_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788, unit_3d0c4d3b503e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788 = True
    try:
        value_3 = local_t2p_l202_29620d5fd4_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
        value_6 = local_t2p_l203_4e0e49947a_1
        value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_5, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "checked", True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_8, value_10], 2)
        local_t2p_l204_5d2babe075_11 = _Cell(value_11)
        value_13 = local_t2p_l204_5d2babe075_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea(state, local_t2p_l212_c44a312e45_0, local_t2p_l213_82c75efeee_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea"
    if not _by_value:
        local_t2p_l212_c44a312e45_0 = local_t2p_l212_c44a312e45_0._value if not local_t2p_l212_c44a312e45_0._state else local_t2p_l212_c44a312e45_0.get()
        local_t2p_l213_82c75efeee_1 = local_t2p_l213_82c75efeee_1._value if not local_t2p_l213_82c75efeee_1._state else local_t2p_l213_82c75efeee_1.get()
    try:
        value_3 = local_t2p_l212_c44a312e45_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l213_82c75efeee_1
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_4, value_6], 2)
        local_t2p_l214_0cab2ba1c0_7 = _Cell(value_7)
        value_9 = local_t2p_l214_0cab2ba1c0_7
        value_10 = value_9
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73(state, local_t2p_l299_75376850f1_0, local_t2p_l300_5837fcac6d_1, local_t2p_l301_ffbfeb1fe0_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73"
    if not _by_value:
        local_t2p_l299_75376850f1_0 = local_t2p_l299_75376850f1_0._value if not local_t2p_l299_75376850f1_0._state else local_t2p_l299_75376850f1_0.get()
        local_t2p_l300_5837fcac6d_1 = local_t2p_l300_5837fcac6d_1._value if not local_t2p_l300_5837fcac6d_1._state else local_t2p_l300_5837fcac6d_1.get()
        local_t2p_l301_ffbfeb1fe0_2 = local_t2p_l301_ffbfeb1fe0_2._value if not local_t2p_l301_ffbfeb1fe0_2._state else local_t2p_l301_ffbfeb1fe0_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73, unit_42844f8c6129, unit_628c875e6a60, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73 = True
    try:
        value_4 = local_t2p_l301_ffbfeb1fe0_2
        value_5 = local_t2p_l300_5837fcac6d_1
        value_6 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_4, value_5, True)
        value_7 = not (value_6)
        if value_7:
            value_8 = local_t2p_l299_75376850f1_0
            if value_8 is None:
                raise PortableFault(1, None)
            value_9 = value_8._value if not value_8._state else value_8.get()
            value_10 = (value_9._fields[8].get() if value_9._addressed & (1 << 8) else value_9._fields[8])
            value_11 = local_t2p_l301_ffbfeb1fe0_2
            value_12 = _Cell(value_11)
            def value_13(capture0):
                def invoke():
                    return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39(state, capture0)
                def clone():
                    value_14 = capture0._value if not capture0._state else capture0.get()
                    value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                    value_16 = _Cell(value_15)
                    return value_13(value_16)
                return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39), (state, capture0,))
            value_17 = value_13(value_12)
            value_18 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_10, "set", value_17, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4(state, local_t2p_l312_ab6f8b126c_0, local_t2p_l313_f74b5ddcdd_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4"
    if not _by_value:
        local_t2p_l312_ab6f8b126c_0 = local_t2p_l312_ab6f8b126c_0._value if not local_t2p_l312_ab6f8b126c_0._state else local_t2p_l312_ab6f8b126c_0.get()
        local_t2p_l313_f74b5ddcdd_1 = local_t2p_l313_f74b5ddcdd_1._value if not local_t2p_l313_f74b5ddcdd_1._state else local_t2p_l313_f74b5ddcdd_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4 = True
    try:
        value_3 = local_t2p_l312_ab6f8b126c_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l313_f74b5ddcdd_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "commandId", True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l313_f74b5ddcdd_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "label", True)
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l313_f74b5ddcdd_1
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "submenu", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_4, value_7, value_10, value_13], 4)
        local_t2p_l314_1c638b37ab_14 = _Cell(value_14)
        value_16 = local_t2p_l314_1c638b37ab_14
        value_17 = value_16
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160(state, local_t2p_l412_d6f2a82f83_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160"
    if not _by_value:
        local_t2p_l412_d6f2a82f83_0 = local_t2p_l412_d6f2a82f83_0._value if not local_t2p_l412_d6f2a82f83_0._state else local_t2p_l412_d6f2a82f83_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160, unit_0b1c3bff8510, unit_6d494b0c8e2e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160 = True
    try:
        value_2 = local_t2p_l412_d6f2a82f83_0
        value_3 = _Cell(value_2)
        def value_4(capture0):
            def invoke(argument1, argument2):
                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_5 = capture0._value if not capture0._state else capture0.get()
                value_6 = _storage._copy_e18b50ad06c684(value_5, True)
                value_7 = _Cell(value_6)
                return value_4(value_7)
            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95), (state, capture0,))
        value_8 = value_4(value_3)
        value_9 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, "", 1.0, "t=>t.id===e", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l413_db0194291d_11 = _Cell(value_11)
        value_13 = local_t2p_l413_db0194291d_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10(state, local_t2p_l428_bb839307d8_0, local_t2p_l429_566fb868c4_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10"
    if not _by_value:
        local_t2p_l428_bb839307d8_0 = local_t2p_l428_bb839307d8_0._value if not local_t2p_l428_bb839307d8_0._state else local_t2p_l428_bb839307d8_0.get()
        local_t2p_l429_566fb868c4_1 = local_t2p_l429_566fb868c4_1._value if not local_t2p_l429_566fb868c4_1._state else local_t2p_l429_566fb868c4_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10 = True
    try:
        value_3 = local_t2p_l428_bb839307d8_0
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "groupsMap", True)
        value_5 = local_t2p_l429_566fb868c4_1
        value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_4, value_5, True)
        value_7 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_8, value_10], 2)
        local_t2p_l430_688a88d892_11 = _Cell(value_11)
        value_13 = local_t2p_l430_688a88d892_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94(state, local_t2p_l462_8dbc4a143e_0, local_t2p_l463_04970c883d_1, local_t2p_l464_06b95a23fa_2, local_t2p_l465_674f3ec0aa_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94"
    if not _by_value:
        local_t2p_l462_8dbc4a143e_0 = local_t2p_l462_8dbc4a143e_0._value if not local_t2p_l462_8dbc4a143e_0._state else local_t2p_l462_8dbc4a143e_0.get()
        local_t2p_l463_04970c883d_1 = local_t2p_l463_04970c883d_1._value if not local_t2p_l463_04970c883d_1._state else local_t2p_l463_04970c883d_1.get()
        local_t2p_l464_06b95a23fa_2 = local_t2p_l464_06b95a23fa_2._value if not local_t2p_l464_06b95a23fa_2._state else local_t2p_l464_06b95a23fa_2.get()
        local_t2p_l465_674f3ec0aa_3 = local_t2p_l465_674f3ec0aa_3._value if not local_t2p_l465_674f3ec0aa_3._state else local_t2p_l465_674f3ec0aa_3.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94, unit_94fcf8ebe408
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94 = True
    try:
        value_5 = local_t2p_l462_8dbc4a143e_0
        value_6 = local_t2p_l464_06b95a23fa_2
        value_7 = local_t2p_l463_04970c883d_1
        value_8 = local_t2p_l465_674f3ec0aa_3
        value_9 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3(state, value_5, value_6, value_7, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value
