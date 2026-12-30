# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = False
def fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff"
    if not _by_value:
        local_t2p_l50_a93244f920_0 = local_t2p_l50_a93244f920_0._value if not local_t2p_l50_a93244f920_0._state else local_t2p_l50_a93244f920_0.get()
        local_t2p_l51_495981ac44_1 = local_t2p_l51_495981ac44_1._value if not local_t2p_l51_495981ac44_1._state else local_t2p_l51_495981ac44_1.get()
        local_t2p_l52_4223434bf1_2 = local_t2p_l52_4223434bf1_2._value if not local_t2p_l52_4223434bf1_2._state else local_t2p_l52_4223434bf1_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff, unit_3d0c4d3b503e, unit_94fcf8ebe408, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = True
    try:
        value_4 = local_t2p_l50_a93244f920_0
        value_5 = local_t2p_l51_495981ac44_1
        value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_4, value_5, True)
        value_7 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l50_a93244f920_0
            value_9 = local_t2p_l51_495981ac44_1
            value_10 = local_t2p_l52_4223434bf1_2
            value_11 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_10, True)
            value_12 = value_11
            if value_11:
                value_13 = local_t2p_l52_4223434bf1_2
                value_14 = value_13.tag
                value_15 = value_14 == 0
                value_12 = value_15
            if value_12:
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                value_16 = value_17
            else:
                value_18 = local_t2p_l52_4223434bf1_2
                value_16 = value_18
            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_8, value_9, value_16, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f"
    if not _by_value:
        local_t2p_l326_c078a6d1d4_0 = local_t2p_l326_c078a6d1d4_0._value if not local_t2p_l326_c078a6d1d4_0._state else local_t2p_l326_c078a6d1d4_0.get()
        local_t2p_l327_e6eb69a503_1 = local_t2p_l327_e6eb69a503_1._value if not local_t2p_l327_e6eb69a503_1._state else local_t2p_l327_e6eb69a503_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f = True
    try:
        value_3 = local_t2p_l326_c078a6d1d4_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l327_e6eb69a503_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "toolTip", True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_4, value_7], 2)
        local_t2p_l328_670452ffce_8 = _Cell(value_8)
        value_10 = local_t2p_l328_670452ffce_8
        value_11 = value_10
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l400_502dc902b0_1 = _Cell(value_1)
        value_3 = local_t2p_l400_502dc902b0_1
        value_4 = value_3
        return value_4
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d, unit_0b1c3bff8510, unit_628c875e6a60
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d = True
    try:
        value_3 = local_t2p_l404_5f22ac6c13_0
        value_4 = local_t2p_l404_5f22ac6c13_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l405_1e5446f27f_1
        value_7 = _Cell(value_6)
        def value_8(capture0, capture1):
            def invoke():
                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba(state, capture0, capture1)
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _storage._copy_e18b50ad06c684(value_9, True)
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_8(value_11, value_13)
            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba), (state, capture0, capture1,))
        value_14 = value_8(value_5, value_7)
        value_15 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_3, "insert", value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
