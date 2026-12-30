# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2 = False
def fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
        local_t2p_l14_1e0578a88a_2 = local_t2p_l14_1e0578a88a_2._value if not local_t2p_l14_1e0578a88a_2._state else local_t2p_l14_1e0578a88a_2.get()
        local_t2p_l15_c11a0aeb31_3 = local_t2p_l15_c11a0aeb31_3._value if not local_t2p_l15_c11a0aeb31_3._state else local_t2p_l15_c11a0aeb31_3.get()
    global _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2, unit_0b1c3bff8510, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2 = True
    try:
        value_5 = local_t2p_l12_ce5cecb714_0
        value_6 = local_t2p_l13_7c5e0b83ce_1
        value_7 = local_t2p_l14_1e0578a88a_2
        value_8 = local_t2p_l15_c11a0aeb31_3
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = value_11.clone() if value_11 is not None else None
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_5, value_6, value_7, False, True, value_14, True)
        return value_15
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999 = False
def fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999, unit_628c875e6a60, unit_a3f5c78ce292, unit_bc6881a8b4aa, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999 = True
    try:
        value_3 = local_t2p_l22_ac72df1520_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_7 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_5, value_6, True)
        value_8 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
        value_9 = local_t2p_l22_ac72df1520_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l23_70c7383ef8_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke():
                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce(state, capture0, capture1)
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                return value_13(value_15, value_18)
            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_8, "hasOwn", value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        return value_21
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966(state, local_t2p_l343_a5205c3b57_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966"
    if not _by_value:
        local_t2p_l343_a5205c3b57_0 = local_t2p_l343_a5205c3b57_0._value if not local_t2p_l343_a5205c3b57_0._state else local_t2p_l343_a5205c3b57_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966 = True
    try:
        value_2 = local_t2p_l343_a5205c3b57_0
        value_3 = _Cell(value_2)
        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "role", True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_3, value_5], 2)
        local_t2p_l344_14dfc5db96_6 = _Cell(value_6)
        value_8 = local_t2p_l344_14dfc5db96_6
        value_9 = value_8
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f(state, local_t2p_l393_684f42a4bb_0, local_t2p_l394_ee865972b1_1, local_t2p_l395_a63f6b0a08_2, local_t2p_l396_9ca710b6bd_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f"
    if not _by_value:
        local_t2p_l393_684f42a4bb_0 = local_t2p_l393_684f42a4bb_0._value if not local_t2p_l393_684f42a4bb_0._state else local_t2p_l393_684f42a4bb_0.get()
        local_t2p_l394_ee865972b1_1 = local_t2p_l394_ee865972b1_1._value if not local_t2p_l394_ee865972b1_1._state else local_t2p_l394_ee865972b1_1.get()
        local_t2p_l395_a63f6b0a08_2 = local_t2p_l395_a63f6b0a08_2._value if not local_t2p_l395_a63f6b0a08_2._state else local_t2p_l395_a63f6b0a08_2.get()
        local_t2p_l396_9ca710b6bd_3 = local_t2p_l396_9ca710b6bd_3._value if not local_t2p_l396_9ca710b6bd_3._state else local_t2p_l396_9ca710b6bd_3.get()
    try:
        value_5 = local_t2p_l393_684f42a4bb_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = local_t2p_l394_ee865972b1_1
        value_11 = local_t2p_l395_a63f6b0a08_2
        value_12 = local_t2p_l396_9ca710b6bd_3
        if value_9 is None:
            raise PortableFault(1, None)
        value_13 = value_9.invoke(value_10, value_11, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value
