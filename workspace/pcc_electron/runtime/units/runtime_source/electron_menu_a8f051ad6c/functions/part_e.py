# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5 = False
def fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5"
    if not _by_value:
        local_t2p_l24_80c640f929_0 = local_t2p_l24_80c640f929_0._value if not local_t2p_l24_80c640f929_0._state else local_t2p_l24_80c640f929_0.get()
        local_t2p_l25_e68f9c066f_1 = local_t2p_l25_e68f9c066f_1._value if not local_t2p_l25_e68f9c066f_1._state else local_t2p_l25_e68f9c066f_1.get()
    global _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5 = True
    try:
        value_3 = local_t2p_l24_80c640f929_0
        value_4 = local_t2p_l25_e68f9c066f_1
        value_5 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_3, value_4, True)
        if value_5:
            value_7 = local_t2p_l24_80c640f929_0
            if value_7 is None:
                raise PortableFault(1, None)
            value_8 = value_7._value if not value_7._state else value_7.get()
            value_9 = (value_8._fields[10].get() if value_8._addressed & (1 << 10) else value_8._fields[10])
            value_10 = local_t2p_l25_e68f9c066f_1
            value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_10, True)
            value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "accelerator", True)
            value_6 = value_12
        else:
            value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_6 = value_13
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, local_t2p_l33_2273933e52_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197"
    if not _by_value:
        local_t2p_l33_2273933e52_0 = local_t2p_l33_2273933e52_0._value if not local_t2p_l33_2273933e52_0._state else local_t2p_l33_2273933e52_0.get()
    try:
        value_2 = local_t2p_l33_2273933e52_0
        value_3 = value_2.tag
        value_4 = value_3 != 4
        if value_4:
            return False
        else:
            pass
        value_5 = local_t2p_l33_2273933e52_0
        if value_5.tag != 4:
            raise PortableFault(1, None)
        value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
        value_7 = value_6 == "forcereload"
        value_8 = value_7
        if not value_7:
            value_9 = local_t2p_l33_2273933e52_0
            if value_9.tag != 4:
                raise PortableFault(1, None)
            value_10 = (value_9._payload[0] if type(value_9._payload) is tuple else value_9._payload[0].get())
            value_11 = value_10 == "reload"
            value_8 = value_11
        value_12 = value_8
        if not value_8:
            value_13 = local_t2p_l33_2273933e52_0
            if value_13.tag != 4:
                raise PortableFault(1, None)
            value_14 = (value_13._payload[0] if type(value_13._payload) is tuple else value_13._payload[0].get())
            value_15 = value_14 == "resetzoom"
            value_12 = value_15
        value_16 = value_12
        if not value_12:
            value_17 = local_t2p_l33_2273933e52_0
            if value_17.tag != 4:
                raise PortableFault(1, None)
            value_18 = (value_17._payload[0] if type(value_17._payload) is tuple else value_17._payload[0].get())
            value_19 = value_18 == "toggledevtools"
            value_16 = value_19
        value_20 = value_16
        if not value_16:
            value_21 = local_t2p_l33_2273933e52_0
            if value_21.tag != 4:
                raise PortableFault(1, None)
            value_22 = (value_21._payload[0] if type(value_21._payload) is tuple else value_21._payload[0].get())
            value_23 = value_22 == "zoomin"
            value_20 = value_23
        value_24 = value_20
        if not value_20:
            value_25 = local_t2p_l33_2273933e52_0
            if value_25.tag != 4:
                raise PortableFault(1, None)
            value_26 = (value_25._payload[0] if type(value_25._payload) is tuple else value_25._payload[0].get())
            value_27 = value_26 == "zoomout"
            value_24 = value_27
        value_28 = value_24
        if not value_24:
            value_29 = local_t2p_l33_2273933e52_0
            if value_29.tag != 4:
                raise PortableFault(1, None)
            value_30 = (value_29._payload[0] if type(value_29._payload) is tuple else value_29._payload[0].get())
            value_31 = value_30 == "togglespellchecker"
            value_28 = value_31
        return value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae(state, local_t2p_l222_6f0d581dde_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae"
    if not _by_value:
        local_t2p_l222_6f0d581dde_0 = local_t2p_l222_6f0d581dde_0._value if not local_t2p_l222_6f0d581dde_0._state else local_t2p_l222_6f0d581dde_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae = True
    try:
        value_2 = local_t2p_l222_6f0d581dde_0
        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_2, "count", True)
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_4], 1)
        local_t2p_l223_5ab93ccfa9_5 = _Cell(value_5)
        value_7 = local_t2p_l223_5ab93ccfa9_5
        value_8 = value_7
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08 = True
    try:
        value_1 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "role", True)
        value_2 = _Cell(value_1)
        value_3 = _Vector([value_2], 1)
        local_t2p_l230_8e22a7c75d_3 = _Cell(value_3)
        value_5 = local_t2p_l230_8e22a7c75d_3
        value_6 = value_5
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39(state, local_t2p_l297_2848b409cc_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39"
    if not _by_value:
        local_t2p_l297_2848b409cc_0 = local_t2p_l297_2848b409cc_0._value if not local_t2p_l297_2848b409cc_0._state else local_t2p_l297_2848b409cc_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39 = True
    try:
        value_2 = local_t2p_l297_2848b409cc_0
        value_3 = _Cell(value_2)
        value_4 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, False, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_3, value_5], 2)
        local_t2p_l298_485020c907_6 = _Cell(value_6)
        value_8 = local_t2p_l298_485020c907_6
        value_9 = value_8
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955(state, local_t2p_l321_fbd27d887b_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955"
    if not _by_value:
        local_t2p_l321_fbd27d887b_0 = local_t2p_l321_fbd27d887b_0._value if not local_t2p_l321_fbd27d887b_0._state else local_t2p_l321_fbd27d887b_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955 = True
    try:
        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "menu", True)
        value_3 = _Cell(value_2)
        value_4 = local_t2p_l321_fbd27d887b_0
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_3, value_5], 2)
        local_t2p_l322_de35ee4485_6 = _Cell(value_6)
        value_8 = local_t2p_l322_de35ee4485_6
        value_9 = value_8
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8(state, local_t2p_l397_42544d1d8d_0, local_t2p_l398_6356d2a8f4_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8"
    if not _by_value:
        local_t2p_l397_42544d1d8d_0 = local_t2p_l397_42544d1d8d_0._value if not local_t2p_l397_42544d1d8d_0._state else local_t2p_l397_42544d1d8d_0.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8 = True
    try:
        value_3 = local_t2p_l397_42544d1d8d_0
        value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_3, "commandsMap", value_4, True)
        value_6 = local_t2p_l397_42544d1d8d_0
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_6, "groupsMap", value_7, True)
        value_9 = local_t2p_l397_42544d1d8d_0
        value_10 = _Vector([], 0)
        local_t2p_l399_3667e9a70a_10 = _Cell(value_10)
        value_12 = local_t2p_l399_3667e9a70a_10
        value_13 = value_12
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
        value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_9, "items", value_14, True)
        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_16
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1, local_t2p_l481_b96326ab50_2, _by_value=False):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4"
    if not _by_value:
        local_t2p_l479_05409d6a8c_0 = local_t2p_l479_05409d6a8c_0._value if not local_t2p_l479_05409d6a8c_0._state else local_t2p_l479_05409d6a8c_0.get()
        local_t2p_l481_b96326ab50_2 = local_t2p_l481_b96326ab50_2._value if not local_t2p_l481_b96326ab50_2._state else local_t2p_l481_b96326ab50_2.get()
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4 = True
    try:
        value_4 = local_t2p_l479_05409d6a8c_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_10 = local_t2p_l481_b96326ab50_2
        if value_8 is None:
            raise PortableFault(1, None)
        value_11 = value_8.invoke("sendActionToFirstResponder", value_9, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value
