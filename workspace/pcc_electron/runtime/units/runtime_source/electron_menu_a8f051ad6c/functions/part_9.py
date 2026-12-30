# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "acceleratorWorksWhenHidden", True)
        value_2 = _Cell(value_1)
        value_3 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, True, True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l244_a1c0e986e2_5 = _Cell(value_5)
        value_7 = local_t2p_l244_a1c0e986e2_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded"
    if not _by_value:
        local_t2p_l309_1a90556cb8_0 = local_t2p_l309_1a90556cb8_0._value if not local_t2p_l309_1a90556cb8_0._state else local_t2p_l309_1a90556cb8_0.get()
        local_t2p_l310_3975a271aa_1 = local_t2p_l310_3975a271aa_1._value if not local_t2p_l310_3975a271aa_1._state else local_t2p_l310_3975a271aa_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded = True
    try:
        value_3 = local_t2p_l309_1a90556cb8_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l310_3975a271aa_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "commandId", True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l310_3975a271aa_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "label", True)
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l310_3975a271aa_1
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "groupId", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_4, value_7, value_10, value_13], 4)
        local_t2p_l311_53ad2dc0e0_14 = _Cell(value_14)
        value_16 = local_t2p_l311_53ad2dc0e0_14
        value_17 = value_16
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d(state, local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d"
    if not _by_value:
        local_t2p_l318_9016ab678c_0 = local_t2p_l318_9016ab678c_0._value if not local_t2p_l318_9016ab678c_0._state else local_t2p_l318_9016ab678c_0.get()
        local_t2p_l319_55f9447d0a_1 = local_t2p_l319_55f9447d0a_1._value if not local_t2p_l319_55f9447d0a_1._state else local_t2p_l319_55f9447d0a_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d = True
    try:
        value_3 = local_t2p_l318_9016ab678c_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l319_55f9447d0a_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "commandId", True)
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l319_55f9447d0a_1
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "label", True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_4, value_7, value_10], 3)
        local_t2p_l320_011cf9de93_11 = _Cell(value_11)
        value_13 = local_t2p_l320_011cf9de93_11
        value_14 = value_13
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77"
    if not _by_value:
        local_t2p_l329_66e44cccec_0 = local_t2p_l329_66e44cccec_0._value if not local_t2p_l329_66e44cccec_0._state else local_t2p_l329_66e44cccec_0.get()
        local_t2p_l330_a7a556d2e6_1 = local_t2p_l330_a7a556d2e6_1._value if not local_t2p_l330_a7a556d2e6_1._state else local_t2p_l330_a7a556d2e6_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77 = True
    try:
        value_3 = local_t2p_l329_66e44cccec_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l330_a7a556d2e6_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "icon", True)
        value_7 = _Cell(value_6)
        value_8 = _Vector([value_4, value_7], 2)
        local_t2p_l331_04a0b96ad3_8 = _Cell(value_8)
        value_10 = local_t2p_l331_04a0b96ad3_8
        value_11 = value_10
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376"
    if not _by_value:
        local_t2p_l365_dc11485d25_0 = local_t2p_l365_dc11485d25_0._value if not local_t2p_l365_dc11485d25_0._state else local_t2p_l365_dc11485d25_0.get()
        local_t2p_l366_a68c10f84e_1 = local_t2p_l366_a68c10f84e_1._value if not local_t2p_l366_a68c10f84e_1._state else local_t2p_l366_a68c10f84e_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376, unit_51fda80c043a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376 = True
    try:
        value_5 = local_t2p_l365_dc11485d25_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
        if value_9 is None:
            raise PortableFault(1, None)
        value_10 = value_9.invoke()
        local_t2p_l369_94f30f14f9_10 = value_10
        value_12 = local_t2p_l366_a68c10f84e_1
        value_13 = value_12 == "appmenu"
        if value_13:
            value_14 = local_t2p_l369_94f30f14f9_10
            return value_14
        else:
            pass
        value_15 = local_t2p_l366_a68c10f84e_1
        value_16 = value_15 == "about"
        if value_16:
            value_17 = "About "
        else:
            value_18 = local_t2p_l366_a68c10f84e_1
            value_19 = value_18 == "hide"
            if value_19:
                value_20 = "Hide "
            else:
                value_20 = "Quit "
            value_17 = value_20
        value_21 = local_t2p_l369_94f30f14f9_10
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_21, True)
        value_23 = value_17 + value_22
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_23, True)
        return value_24
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f(state, local_t2p_l457_5c93c63624_0, local_t2p_l458_738c2d6f83_1, local_t2p_l459_f025a8fe43_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f"
    if not _by_value:
        local_t2p_l457_5c93c63624_0 = local_t2p_l457_5c93c63624_0._value if not local_t2p_l457_5c93c63624_0._state else local_t2p_l457_5c93c63624_0.get()
        local_t2p_l458_738c2d6f83_1 = local_t2p_l458_738c2d6f83_1._value if not local_t2p_l458_738c2d6f83_1._state else local_t2p_l458_738c2d6f83_1.get()
        local_t2p_l459_f025a8fe43_2 = local_t2p_l459_f025a8fe43_2._value if not local_t2p_l459_f025a8fe43_2._state else local_t2p_l459_f025a8fe43_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f, unit_3d0c4d3b503e, unit_51fda80c043a, unit_628c875e6a60, unit_7d7329cf44ae, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f = True
    try:
        value_4 = local_t2p_l458_738c2d6f83_1
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "commandsMap", True)
        value_6 = local_t2p_l459_f025a8fe43_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 1.0, True)
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_5, value_7, True)
        local_t2p_l460_9b507ad7c4_8 = value_8
        value_10 = local_t2p_l460_9b507ad7c4_8
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_12 = local_t2p_l457_5c93c63624_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16.invoke()
            local_t2p_l461_2459c399db_17 = value_17
            value_19 = local_t2p_l460_9b507ad7c4_8
            value_20 = local_t2p_l457_5c93c63624_0
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l459_f025a8fe43_2
            value_23 = _Cell(value_22)
            value_24 = local_t2p_l461_2459c399db_17
            value_25 = _Cell(value_24)
            def value_26(capture0, capture1, capture2):
                def invoke():
                    return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece(state, capture0, capture1, capture2)
                def clone():
                    value_27 = capture0._value if not capture0._state else capture0.get()
                    value_28 = _Cell(value_27)
                    value_29 = capture1._value if not capture1._state else capture1.get()
                    value_30 = _Cell(value_29)
                    value_31 = capture2._value if not capture2._state else capture2.get()
                    value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                    value_33 = _Cell(value_32)
                    return value_26(value_28, value_30, value_33)
                return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece), (state, capture0, capture1, capture2,))
            value_34 = value_26(value_21, value_23, value_25)
            value_35 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_19, "click", value_34, True)
        else:
            pass
        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_36
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
