# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde = False
def fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde"
    global _linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde, unit_0b1c3bff8510, unit_48c1dcfe8c6f, unit_5a475095fe6b, unit_7d7329cf44ae, unit_94fcf8ebe408, unit_be9386bb7eab
    if not _linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c import types as unit_be9386bb7eab
        _linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde = True
    try:
        def value_1():
            def invoke(argument0):
                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50), (state, ))
        value_2 = value_1()
        def value_3():
            def invoke(argument0, argument1, argument2):
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_3()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf), (state, ))
        value_4 = value_3()
        def value_5():
            def invoke():
                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134(state)
            def clone():
                return value_5()
            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134), (state, ))
        value_6 = value_5()
        def value_7():
            def invoke():
                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945(state)
            def clone():
                return value_7()
            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945), (state, ))
        value_8 = value_7()
        def value_9():
            def invoke():
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999(state)
            def clone():
                return value_9()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999), (state, ))
        value_10 = value_9()
        def value_11():
            def invoke(argument0):
                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e), (state, ))
        value_12 = value_11()
        def value_13():
            def invoke():
                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99(state)
            def clone():
                return value_13()
            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99), (state, ))
        value_14 = value_13()
        def value_15():
            def invoke(argument0):
                return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45(state, _Cell(argument0))
            def clone():
                return value_15()
            return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45), (state, ))
        value_16 = value_15()
        def value_17():
            def invoke(argument0, argument1, argument2):
                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
            def clone():
                return value_17()
            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465), (state, ))
        value_18 = value_17()
        value_19 = unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsMenuHost_1392__0af26c4fa5(value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18)
        local_t2p_l0_f2d30b3280_19 = _Cell(value_19)
        value_21 = local_t2p_l0_f2d30b3280_19
        value_22 = value_21
        return value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273 = False
def fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273 = True
    try:
        value_4 = local_t2p_l1_135d58562b_0
        value_5 = local_t2p_l2_2f5406a576_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5, True)
        local_t2p_l4_683efe3e44_6 = value_6
        value_8 = local_t2p_l4_683efe3e44_6
        value_9 = local_t2p_l1_135d58562b_0
        value_10 = local_t2p_l3_4724bf89c3_2
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10.invoke()
        value_12 = local_t2p_l2_2f5406a576_1
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_11, value_12, True, True)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135 = False
def fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, local_t2p_l6_67104717c4_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135 = True
    try:
        value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
        value_3 = local_t2p_l6_67104717c4_0
        value_4 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_2, value_3, True)
        value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_4, True)
        return value_5
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc = False
def fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_7d7329cf44ae, unit_a3f5c78ce292, unit_c88a2e835aed, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc = True
    try:
        value_3 = local_t2p_l34_ff37ecc8ca_0
        value_4 = local_t2p_l35_b2aa569bbd_1
        value_5 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_3, value_4, True)
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            return value_7
        else:
            pass
        value_8 = local_t2p_l34_ff37ecc8ca_0
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[10].get() if value_9._addressed & (1 << 10) else value_9._fields[10])
        value_11 = local_t2p_l35_b2aa569bbd_1
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_11, True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "submenu", True)
        local_t2p_l36_817f2a98e4_13 = value_13
        value_15 = local_t2p_l36_817f2a98e4_13
        value_16 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l36_817f2a98e4_13
            def value_19():
                def invoke():
                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643(state)
                def clone():
                    return value_19()
                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643), (state, ))
            value_20 = value_19()
            value_21 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_18, "filter", value_20, True)
            value_17 = value_21
        else:
            value_22 = local_t2p_l36_817f2a98e4_13
            value_17 = value_22
        return value_17
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9 = False
def fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9"
    if not _by_value:
        local_t2p_l39_f5e4bdac94_0 = local_t2p_l39_f5e4bdac94_0._value if not local_t2p_l39_f5e4bdac94_0._state else local_t2p_l39_f5e4bdac94_0.get()
        local_t2p_l40_8779ef86a9_1 = local_t2p_l40_8779ef86a9_1._value if not local_t2p_l40_8779ef86a9_1._state else local_t2p_l40_8779ef86a9_1.get()
        local_t2p_l41_2e65edf862_2 = local_t2p_l41_2e65edf862_2._value if not local_t2p_l41_2e65edf862_2._state else local_t2p_l41_2e65edf862_2.get()
        local_t2p_l42_cf6373f4d7_3 = local_t2p_l42_cf6373f4d7_3._value if not local_t2p_l42_cf6373f4d7_3._state else local_t2p_l42_cf6373f4d7_3.get()
    global _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9, unit_3d0c4d3b503e, unit_42844f8c6129, unit_6d494b0c8e2e, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9 = True
    try:
        value_5 = local_t2p_l39_f5e4bdac94_0
        value_6 = local_t2p_l40_8779ef86a9_1
        value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_5, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        if not value_8:
            value_10 = local_t2p_l39_f5e4bdac94_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
            value_13 = local_t2p_l40_8779ef86a9_1
            value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_12, value_13, True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "nonNativeMacOSRole", True)
            value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
            value_17 = not (value_16)
            value_9 = value_17
        if value_9:
            return False
        else:
            pass
        value_18 = local_t2p_l39_f5e4bdac94_0
        if value_18 is None:
            raise PortableFault(1, None)
        value_19 = value_18._value if not value_18._state else value_18.get()
        value_20 = (value_19._fields[10].get() if value_19._addressed & (1 << 10) else value_19._fields[10])
        value_21 = local_t2p_l40_8779ef86a9_1
        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
        local_t2p_l43_afdf41e8b9_22 = value_22
        local_t2p_l44_98e87f3811_23 = 0.0
        while True:
            value_25 = local_t2p_l44_98e87f3811_23
            value_26 = local_t2p_l39_f5e4bdac94_0
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[9].get() if value_27._addressed & (1 << 9) else value_27._fields[9])
            if value_28 is None:
                raise PortableFault(1, None)
            value_29 = value_28._value if not value_28._state else value_28.get()
            value_30 = len(value_29.cells)
            value_31 = int(value_30) & ((1 << 64) - 1)
            value_32 = float(value_31)
            value_33 = value_25 < value_32
            value_34 = value_33
            if not value_34:
                break
            try:
                value_35 = local_t2p_l39_f5e4bdac94_0
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35._value if not value_35._state else value_35.get()
                value_37 = (value_36._fields[9].get() if value_36._addressed & (1 << 9) else value_36._fields[9])
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37._value if not value_37._state else value_37.get()
                value_39 = local_t2p_l44_98e87f3811_23
                value_40 = value_39
                if math.isnan(value_40):
                    value_40 = 0
                elif math.isinf(value_40):
                    value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                else:
                    value_40 = int(value_40)
                value_41 = int(value_40) & ((1 << 64) - 1)
                if value_41 < 0 or value_41 >= len(value_38.cells):
                    raise PortableFault(1, None)
                value_42 = value_38.cells[value_41]
                value_42 = value_42._value if not value_42._state else value_42.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42._value if not value_42._state else value_42.get()
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                local_t2p_l45_43479e4ff3_44 = value_44
                value_46 = local_t2p_l43_afdf41e8b9_22
                value_47 = local_t2p_l39_f5e4bdac94_0
                if value_47 is None:
                    raise PortableFault(1, None)
                value_48 = value_47._value if not value_47._state else value_47.get()
                value_49 = (value_48._fields[10].get() if value_48._addressed & (1 << 10) else value_48._fields[10])
                value_50 = local_t2p_l45_43479e4ff3_44
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, value_52, True)
                value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_46, value_53, True)
                if value_54:
                    value_55 = local_t2p_l45_43479e4ff3_44
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55._value if not value_55._state else value_55.get()
                    value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                    local_t2p_l46_1d7e83e9bb_57 = value_57
                    value_59 = local_t2p_l46_1d7e83e9bb_57
                    value_60 = value_59 == "quit"
                    if value_60:
                        value_61 = local_t2p_l39_f5e4bdac94_0
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61._value if not value_61._state else value_61.get()
                        value_63 = (value_62._fields[4].get() if value_62._addressed & (1 << 4) else value_62._fields[4])
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63._value if not value_63._state else value_63.get()
                        value_65 = (value_64._fields[8].get() if value_64._addressed & (1 << 8) else value_64._fields[8])
                        value_66 = local_t2p_l46_1d7e83e9bb_57
                        value_67 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_66, True)
                        value_68 = local_t2p_l41_2e65edf862_2
                        value_69 = local_t2p_l42_cf6373f4d7_3
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_70 = value_65.invoke(value_67, value_68, value_69)
                        return value_70
                    else:
                        pass
                    value_71 = local_t2p_l46_1d7e83e9bb_57
                    value_72 = value_71 == "close"
                    value_73 = value_72
                    if not value_72:
                        value_74 = local_t2p_l46_1d7e83e9bb_57
                        value_75 = value_74 == "minimize"
                        value_73 = value_75
                    value_76 = value_73
                    if not value_73:
                        value_77 = local_t2p_l46_1d7e83e9bb_57
                        value_78 = value_77 == "togglefullscreen"
                        value_76 = value_78
                    if value_76:
                        value_79 = local_t2p_l41_2e65edf862_2
                        value_80 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_79, True)
                        value_81 = not (value_80)
                        value_82 = value_81
                        if value_81:
                            value_83 = local_t2p_l39_f5e4bdac94_0
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83._value if not value_83._state else value_83.get()
                            value_85 = (value_84._fields[4].get() if value_84._addressed & (1 << 4) else value_84._fields[4])
                            if value_85 is None:
                                raise PortableFault(1, None)
                            value_86 = value_85._value if not value_85._state else value_85.get()
                            value_87 = (value_86._fields[8].get() if value_86._addressed & (1 << 8) else value_86._fields[8])
                            value_88 = local_t2p_l46_1d7e83e9bb_57
                            value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_88, True)
                            value_90 = local_t2p_l41_2e65edf862_2
                            value_91 = local_t2p_l42_cf6373f4d7_3
                            if value_87 is None:
                                raise PortableFault(1, None)
                            value_92 = value_87.invoke(value_89, value_90, value_91)
                            value_82 = value_92
                        return value_82
                    else:
                        pass
                    value_93 = local_t2p_l46_1d7e83e9bb_57
                    value_94 = value_93 == "copy"
                    value_95 = value_94
                    if not value_94:
                        value_96 = local_t2p_l46_1d7e83e9bb_57
                        value_97 = value_96 == "cut"
                        value_95 = value_97
                    value_98 = value_95
                    if not value_95:
                        value_99 = local_t2p_l46_1d7e83e9bb_57
                        value_100 = value_99 == "delete"
                        value_98 = value_100
                    value_101 = value_98
                    if not value_98:
                        value_102 = local_t2p_l46_1d7e83e9bb_57
                        value_103 = value_102 == "paste"
                        value_101 = value_103
                    value_104 = value_101
                    if not value_101:
                        value_105 = local_t2p_l46_1d7e83e9bb_57
                        value_106 = value_105 == "pasteandmatchstyle"
                        value_104 = value_106
                    value_107 = value_104
                    if not value_104:
                        value_108 = local_t2p_l46_1d7e83e9bb_57
                        value_109 = value_108 == "redo"
                        value_107 = value_109
                    value_110 = value_107
                    if not value_107:
                        value_111 = local_t2p_l46_1d7e83e9bb_57
                        value_112 = value_111 == "selectall"
                        value_110 = value_112
                    value_113 = value_110
                    if not value_110:
                        value_114 = local_t2p_l46_1d7e83e9bb_57
                        value_115 = value_114 == "undo"
                        value_113 = value_115
                    value_116 = value_113
                    if not value_113:
                        value_117 = local_t2p_l46_1d7e83e9bb_57
                        value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_117, True)
                        value_119 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, value_118, True)
                        value_116 = value_119
                    if value_116:
                        value_120 = local_t2p_l42_cf6373f4d7_3
                        value_121 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_120, True)
                        value_122 = not (value_121)
                        value_123 = value_122
                        if value_122:
                            value_124 = local_t2p_l39_f5e4bdac94_0
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124._value if not value_124._state else value_124.get()
                            value_126 = (value_125._fields[4].get() if value_125._addressed & (1 << 4) else value_125._fields[4])
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_127 = value_126._value if not value_126._state else value_126.get()
                            value_128 = (value_127._fields[8].get() if value_127._addressed & (1 << 8) else value_127._fields[8])
                            value_129 = local_t2p_l46_1d7e83e9bb_57
                            value_130 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_129, True)
                            value_131 = local_t2p_l41_2e65edf862_2
                            value_132 = local_t2p_l42_cf6373f4d7_3
                            if value_128 is None:
                                raise PortableFault(1, None)
                            value_133 = value_128.invoke(value_130, value_131, value_132)
                            value_123 = value_133
                        return value_123
                    else:
                        pass
                    return False
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_134 = local_t2p_l44_98e87f3811_23
                value_135 = value_134 + 1.0
                local_t2p_l44_98e87f3811_23 = value_135
            except _Continue:
                continue
            except _Break:
                break
        return False
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7"
    if not _by_value:
        local_t2p_l172_329f1406cf_0 = local_t2p_l172_329f1406cf_0._value if not local_t2p_l172_329f1406cf_0._state else local_t2p_l172_329f1406cf_0.get()
        local_t2p_l173_06567c6827_1 = local_t2p_l173_06567c6827_1._value if not local_t2p_l173_06567c6827_1._state else local_t2p_l173_06567c6827_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7 = True
    try:
        value_3 = local_t2p_l172_329f1406cf_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron Menu owner has retired", True)
            return None
        else:
            pass
        value_8 = None
        try:
            value_10 = local_t2p_l172_329f1406cf_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_9 = value_11
        except PortableFault as value_12:
            value_8 = value_12
            value_9 = None
        value_13 = local_t2p_l173_06567c6827_1
        if value_8 is not None:
            raise value_8
        value_9._cell(4).value = value_13
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
    try:
        value_3 = local_t2p_l199_7c77063e68_0
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l200_41909c15b8_1
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_6, value_8], 2)
        local_t2p_l201_6cec617665_9 = _Cell(value_9)
        value_11 = local_t2p_l201_6cec617665_9
        value_12 = value_11
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634(state, local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634"
    if not _by_value:
        local_t2p_l206_5d7f623191_1 = local_t2p_l206_5d7f623191_1._value if not local_t2p_l206_5d7f623191_1._state else local_t2p_l206_5d7f623191_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634, unit_51fda80c043a, unit_94fcf8ebe408, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = True
    try:
        value_3 = local_t2p_l206_5d7f623191_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_4, True)
        value_6 = not (value_5)
        value_7 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073(state, local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073"
    if not _by_value:
        local_t2p_l256_f6bd75e590_0 = local_t2p_l256_f6bd75e590_0._value if not local_t2p_l256_f6bd75e590_0._state else local_t2p_l256_f6bd75e590_0.get()
        local_t2p_l257_5f50f1db47_1 = local_t2p_l257_5f50f1db47_1._value if not local_t2p_l257_5f50f1db47_1._state else local_t2p_l257_5f50f1db47_1.get()
        local_t2p_l259_a965fa378c_3 = local_t2p_l259_a965fa378c_3._value if not local_t2p_l259_a965fa378c_3._state else local_t2p_l259_a965fa378c_3.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073, unit_2d0000460530, unit_51fda80c043a, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_c88a2e835aed, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = True
    try:
        value_5 = local_t2p_l259_a965fa378c_3
        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, 0.0, True)
        local_t2p_l260_14554628c3_6 = value_6
        value_8 = local_t2p_l260_14554628c3_6
        value_9 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, value_8, True)
        value_10 = local_t2p_l257_5f50f1db47_1
        value_11 = local_t2p_l260_14554628c3_6
        value_12 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_11, True)
        if value_12:
            value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_13 = value_14
        else:
            value_15 = local_t2p_l260_14554628c3_6
            value_13 = value_15
        if value_10 is None:
            raise PortableFault(1, None)
        value_10._value = value_13
        value_10._state = 0
        value_16 = local_t2p_l256_f6bd75e590_0
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "menu", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = local_t2p_l256_f6bd75e590_0
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "menu", True)
            value_21 = local_t2p_l256_f6bd75e590_0
            value_22 = _Cell(value_21)
            def value_23(capture0):
                def invoke():
                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786(state, capture0)
                def clone():
                    value_24 = capture0._value if not capture0._state else capture0.get()
                    value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                    value_26 = _Cell(value_25)
                    return value_23(value_26)
                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786), (state, capture0,))
            value_27 = value_23(value_22)
            value_28 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_20, "getIndexOfCommandId", value_27, True)
            local_t2p_l261_2cf8e99793_28 = value_28
            value_30 = local_t2p_l261_2cf8e99793_28
            value_31 = -(1.0)
            value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_31, True)
            value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_32, True)
            value_34 = not (value_33)
            if value_34:
                value_35 = local_t2p_l256_f6bd75e590_0
                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "menu", True)
                value_37 = local_t2p_l257_5f50f1db47_1
                value_38 = _Cell(value_37)
                value_39 = local_t2p_l261_2cf8e99793_28
                value_40 = _Cell(value_39)
                def value_41(capture0, capture1):
                    def invoke():
                        return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, capture0, capture1)
                    def clone():
                        value_42 = capture0._value if not capture0._state else capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1._value if not capture1._state else capture1.get()
                        value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                        value_46 = _Cell(value_45)
                        return value_41(value_43, value_46)
                    return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4), (state, capture0, capture1,))
                value_47 = value_41(value_38, value_40)
                value_48 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_36, "setBadge", value_47, True)
            else:
                pass
        else:
            pass
        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_49
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034"
    if not _by_value:
        local_t2p_l268_7121389634_0 = local_t2p_l268_7121389634_0._value if not local_t2p_l268_7121389634_0._state else local_t2p_l268_7121389634_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034, unit_a3f5c78ce292, unit_b1f6539e7382, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034 = True
    try:
        value_4 = local_t2p_l268_7121389634_0
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "menu", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_8 = local_t2p_l268_7121389634_0
            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "menu", True)
            value_10 = local_t2p_l268_7121389634_0
            value_11 = _Cell(value_10)
            def value_12(capture0):
                def invoke():
                    return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8(state, capture0)
                def clone():
                    value_13 = capture0._value if not capture0._state else capture0.get()
                    value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                    value_15 = _Cell(value_14)
                    return value_12(value_15)
                return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8), (state, capture0,))
            value_16 = value_12(value_11)
            value_17 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_9, "_getUserAcceleratorAt", value_16, True)
            value_7 = value_17
        else:
            value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
            value_7 = value_18
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f(state, local_t2p_l271_bf8de92c10_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f"
    if not _by_value:
        local_t2p_l271_bf8de92c10_0 = local_t2p_l271_bf8de92c10_0._value if not local_t2p_l271_bf8de92c10_0._state else local_t2p_l271_bf8de92c10_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = True
    try:
        value_2 = local_t2p_l271_bf8de92c10_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "selector", True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l272_de3e04135b_5 = _Cell(value_5)
        value_7 = local_t2p_l272_de3e04135b_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, local_t2p_l287_01dde00aec_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7"
    if not _by_value:
        local_t2p_l287_01dde00aec_0 = local_t2p_l287_01dde00aec_0._value if not local_t2p_l287_01dde00aec_0._state else local_t2p_l287_01dde00aec_0.get()
    try:
        value_2 = local_t2p_l287_01dde00aec_0
        value_3 = _Cell(value_2)
        value_4 = _Vector([value_3], 1)
        local_t2p_l288_8122bdc4d3_4 = _Cell(value_4)
        value_6 = local_t2p_l288_8122bdc4d3_4
        value_7 = value_6
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, local_t2p_l296_e9b6d1fa5b_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76"
    if not _by_value:
        local_t2p_l293_f687b2b006_0 = local_t2p_l293_f687b2b006_0._value if not local_t2p_l293_f687b2b006_0._state else local_t2p_l293_f687b2b006_0.get()
        local_t2p_l294_45012bf809_1 = local_t2p_l294_45012bf809_1._value if not local_t2p_l294_45012bf809_1._state else local_t2p_l294_45012bf809_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, unit_94fcf8ebe408
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = True
    try:
        value_5 = local_t2p_l293_f687b2b006_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
        value_8 = local_t2p_l294_45012bf809_1
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke():
                return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59(state, capture0)
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_7, "get", value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, local_t2p_l332_2e8e5cea2c_0, local_t2p_l333_c4a0bbdee7_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203"
    if not _by_value:
        local_t2p_l332_2e8e5cea2c_0 = local_t2p_l332_2e8e5cea2c_0._value if not local_t2p_l332_2e8e5cea2c_0._state else local_t2p_l332_2e8e5cea2c_0.get()
        local_t2p_l333_c4a0bbdee7_1 = local_t2p_l333_c4a0bbdee7_1._value if not local_t2p_l333_c4a0bbdee7_1._state else local_t2p_l333_c4a0bbdee7_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = True
    try:
        value_3 = local_t2p_l332_2e8e5cea2c_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l333_c4a0bbdee7_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "role", True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_4, value_7], 2)
        local_t2p_l334_b526001ead_8 = _Cell(value_8)
        value_10 = local_t2p_l334_b526001ead_8
        value_11 = value_10
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849(state, local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1, local_t2p_l382_eec980ca0d_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849"
    if not _by_value:
        local_t2p_l380_2a14d53fa9_0 = local_t2p_l380_2a14d53fa9_0._value if not local_t2p_l380_2a14d53fa9_0._state else local_t2p_l380_2a14d53fa9_0.get()
        local_t2p_l381_1f63369ed3_1 = local_t2p_l381_1f63369ed3_1._value if not local_t2p_l381_1f63369ed3_1._state else local_t2p_l381_1f63369ed3_1.get()
        local_t2p_l382_eec980ca0d_2 = local_t2p_l382_eec980ca0d_2._value if not local_t2p_l382_eec980ca0d_2._state else local_t2p_l382_eec980ca0d_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849, unit_51fda80c043a, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = True
    try:
        value_4 = local_t2p_l380_2a14d53fa9_0
        value_5 = local_t2p_l381_1f63369ed3_1
        value_6 = local_t2p_l382_eec980ca0d_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_item_9053____e46407f470(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a(state, local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a"
    if not _by_value:
        local_t2p_l390_a7b6cdc305_0 = local_t2p_l390_a7b6cdc305_0._value if not local_t2p_l390_a7b6cdc305_0._state else local_t2p_l390_a7b6cdc305_0.get()
        local_t2p_l391_0a6d4143c5_1 = local_t2p_l391_0a6d4143c5_1._value if not local_t2p_l391_0a6d4143c5_1._state else local_t2p_l391_0a6d4143c5_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a, unit_2d0000460530, unit_a3f5c78ce292, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = True
    try:
        value_4 = local_t2p_l390_a7b6cdc305_0
        value_5 = local_t2p_l391_0a6d4143c5_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "role", True)
        value_7 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_4, value_6, True)
        if value_7:
            value_9 = local_t2p_l390_a7b6cdc305_0
            value_10 = local_t2p_l391_0a6d4143c5_1
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "role", True)
            value_12 = unit_2d0000460530.fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, value_9, value_11, True)
            value_8 = value_12
        else:
            value_13 = local_t2p_l391_0a6d4143c5_1
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "checked", True)
            value_8 = value_14
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9(state, local_t2p_l425_ecf64a3b95_0, local_t2p_l426_7af04a8f4d_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9"
    if not _by_value:
        local_t2p_l426_7af04a8f4d_1 = local_t2p_l426_7af04a8f4d_1._value if not local_t2p_l426_7af04a8f4d_1._state else local_t2p_l426_7af04a8f4d_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = True
    try:
        value_3 = local_t2p_l426_7af04a8f4d_1
        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_3, 0.0, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "checked", True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
