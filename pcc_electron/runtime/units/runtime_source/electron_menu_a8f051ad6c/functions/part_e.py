# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5 = False
def fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, local_t2p_l12978_fd6d2d22cf_0, local_t2p_l12979_71a2d1f75d_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5"
    global _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5, unit_6d494b0c8e2e, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5 = True
    with state._heap.frame(state, (local_t2p_l12978_fd6d2d22cf_0, local_t2p_l12979_71a2d1f75d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12978_fd6d2d22cf_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l12979_71a2d1f75d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                if value_8:
                    value_10 = local_t2p_l12978_fd6d2d22cf_0.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = local_t2p_l12979_71a2d1f75d_1.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_14, value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell("accelerator")
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                    _roots.operands[-1].append(value_21)
                    value_9 = value_21
                else:
                    value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_22)
                    value_9 = value_22
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, local_t2p_l12987_b55b0fefe1_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197"
    with state._heap.frame(state, (local_t2p_l12987_b55b0fefe1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l12987_b55b0fefe1_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 != 4
                if value_4:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_5 = local_t2p_l12987_b55b0fefe1_0.get()
                if value_5.tag != 4:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                value_7 = value_6 == "forcereload"
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l12987_b55b0fefe1_0.get()
                    if value_9.tag != 4:
                        raise PortableFault(1, None)
                    value_10 = value_9._read(0)
                    value_11 = value_10 == "reload"
                    value_8 = value_11
                value_12 = value_8
                if not value_8:
                    value_13 = local_t2p_l12987_b55b0fefe1_0.get()
                    if value_13.tag != 4:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    value_15 = value_14 == "resetzoom"
                    value_12 = value_15
                value_16 = value_12
                if not value_12:
                    value_17 = local_t2p_l12987_b55b0fefe1_0.get()
                    if value_17.tag != 4:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    value_19 = value_18 == "toggledevtools"
                    value_16 = value_19
                value_20 = value_16
                if not value_16:
                    value_21 = local_t2p_l12987_b55b0fefe1_0.get()
                    if value_21.tag != 4:
                        raise PortableFault(1, None)
                    value_22 = value_21._read(0)
                    value_23 = value_22 == "zoomin"
                    value_20 = value_23
                value_24 = value_20
                if not value_20:
                    value_25 = local_t2p_l12987_b55b0fefe1_0.get()
                    if value_25.tag != 4:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    value_27 = value_26 == "zoomout"
                    value_24 = value_27
                value_28 = value_24
                if not value_24:
                    value_29 = local_t2p_l12987_b55b0fefe1_0.get()
                    if value_29.tag != 4:
                        raise PortableFault(1, None)
                    value_30 = value_29._read(0)
                    value_31 = value_30 == "togglespellchecker"
                    value_28 = value_31
                return value_28
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae(state, local_t2p_l13176_a02e977cc1_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae = True
    with state._heap.frame(state, (local_t2p_l13176_a02e977cc1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l13176_a02e977cc1_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("count")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l13177_d89291532e_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l13177_d89291532e_8)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("role")
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _roots.keep(_Vector([value_3], 1))
                        local_t2p_l13184_4d452b27ae_4 = _roots.bind(_Cell(value_4))
                    value_6 = _roots.keep(local_t2p_l13184_4d452b27ae_4)
                    value_7 = _roots.keep(value_6)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39(state, local_t2p_l13251_41253cb616_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39 = True
    with state._heap.frame(state, (local_t2p_l13251_41253cb616_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l13251_41253cb616_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(False)
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_4, value_7], 2))
                        local_t2p_l13252_7ba8aab399_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l13252_7ba8aab399_8)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955(state, local_t2p_l13275_2e4b88016f_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955 = True
    with state._heap.frame(state, (local_t2p_l13275_2e4b88016f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("menu")
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = local_t2p_l13275_2e4b88016f_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_4, value_7], 2))
                        local_t2p_l13276_e4b45f0a44_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l13276_e4b45f0a44_8)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8(state, local_t2p_l13351_6185d180db_0, local_t2p_l13352_1783dfb4a7_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8, unit_51fda80c043a, unit_8bbb157562b1, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8 = True
    with state._heap.frame(state, (local_t2p_l13351_6185d180db_0, local_t2p_l13352_1783dfb4a7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13351_6185d180db_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("commandsMap")
                _roots.operands[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_5, value_6, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l13351_6185d180db_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("groupsMap")
                _roots.operands[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_12, value_13, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l13351_6185d180db_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("items")
                _roots.operands[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l13353_36c7c9a082_21 = _roots.bind(_Cell(value_21))
                    finally:
                        _roots.heap.poll()
                    value_23 = _roots.keep(local_t2p_l13353_36c7c9a082_21)
                    value_24 = _roots.keep(value_23)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_19, value_20, value_27)
            with _roots.heap.statement_context:
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4(state, local_t2p_l13433_57fc612f03_0, local_t2p_l13434_e64cc71dd1_1, local_t2p_l13435_2bbcd79dcc_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4 = True
    with state._heap.frame(state, (local_t2p_l13433_57fc612f03_0, local_t2p_l13434_e64cc71dd1_1, local_t2p_l13435_2bbcd79dcc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13433_57fc612f03_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13435_2bbcd79dcc_2.get()
                _roots.operands[-1].append(value_10)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke("sendActionToFirstResponder", value_9, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value
