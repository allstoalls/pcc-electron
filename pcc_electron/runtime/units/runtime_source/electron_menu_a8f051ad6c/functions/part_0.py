# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = False
def fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff(state, local_t2p_l13004_2002727960_0, local_t2p_l13005_93ec30e4f2_1, local_t2p_l13006_901a754aa3_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff"
    global _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff, unit_51fda80c043a, unit_94fcf8ebe408, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = True
    with state._heap.frame(state, (local_t2p_l13004_2002727960_0, local_t2p_l13005_93ec30e4f2_1, local_t2p_l13006_901a754aa3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13004_2002727960_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13005_93ec30e4f2_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_11)
                if value_12:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l13004_2002727960_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l13005_93ec30e4f2_1.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l13006_901a754aa3_2.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_21)
                        value_23 = value_22
                        if value_22:
                            value_24 = local_t2p_l13006_901a754aa3_2.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._read_tag_37f69ecb266d05(value_24, _roots.operands[-1])
                            value_26 = value_25 == 0
                            value_23 = value_26
                        if value_23:
                            value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_28)
                            value_27 = value_28
                        else:
                            value_29 = local_t2p_l13006_901a754aa3_2.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                            _roots.operands[-1].append(value_30)
                            value_27 = value_30
                        value_31 = _Cell(value_27)
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKey_255257____1013affaef(state, value_15, value_18, value_31)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, local_t2p_l13280_6115cbf18f_0, local_t2p_l13281_20e6e5217c_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f = True
    with state._heap.frame(state, (local_t2p_l13280_6115cbf18f_0, local_t2p_l13281_20e6e5217c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13280_6115cbf18f_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13281_20e6e5217c_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("toolTip")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l13282_5cfb8a55eb_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l13282_5cfb8a55eb_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l13354_8a16c11aa0_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l13354_8a16c11aa0_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d(state, local_t2p_l13358_d7bb6e2dee_0, local_t2p_l13359_d1e163a782_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d, unit_0b1c3bff8510, unit_628c875e6a60
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d = True
    with state._heap.frame(state, (local_t2p_l13358_d7bb6e2dee_0, local_t2p_l13359_d1e163a782_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13358_d7bb6e2dee_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("insert")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13358_d7bb6e2dee_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13359_d1e163a782_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _storage._copy_37f69ecb266d05(value_13, True)
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        return value_12(value_15, value_17)
                    return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba), (state, capture0, capture1,))
                value_18 = _roots.keep(value_12(value_9, value_11))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value
