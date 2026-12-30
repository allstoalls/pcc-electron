# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = False
def fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff(state, local_t2p_l24083_ab0e881fc1_0, local_t2p_l24084_c7a7e93580_1, local_t2p_l24085_6a6f440245_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff"
    global _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff, unit_3d0c4d3b503e, unit_94fcf8ebe408, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = True
    with state._heap.frame(state, (local_t2p_l24083_ab0e881fc1_0, local_t2p_l24084_c7a7e93580_1, local_t2p_l24085_6a6f440245_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24083_ab0e881fc1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24084_c7a7e93580_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l24083_ab0e881fc1_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l24084_c7a7e93580_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l24085_6a6f440245_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_21)
                        value_23 = value_22
                        if value_22:
                            value_24 = local_t2p_l24085_6a6f440245_2.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                            value_26 = value_25 == 0
                            value_23 = value_26
                        if value_23:
                            value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_28)
                            value_27 = value_28
                        else:
                            value_29 = local_t2p_l24085_6a6f440245_2.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _storage._copy_722c8d56560652(value_29, False)
                            _stmt_stack[-1].append(value_30)
                            value_27 = value_30
                        value_31 = _Cell(value_27)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_15, value_18, value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, local_t2p_l24359_c69e11a31a_0, local_t2p_l24360_53dfda953b_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f = True
    with state._heap.frame(state, (local_t2p_l24359_c69e11a31a_0, local_t2p_l24360_53dfda953b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24359_c69e11a31a_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24360_53dfda953b_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("toolTip")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l24361_99a54ab652_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l24361_99a54ab652_12)
                    value_15 = value_14
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_cea24f7cdb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24433_a14c502432_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24433_a14c502432_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d(state, local_t2p_l24437_0e854af940_0, local_t2p_l24438_45e95e8a3d_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d, unit_0b1c3bff8510, unit_628c875e6a60
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d = True
    with state._heap.frame(state, (local_t2p_l24437_0e854af940_0, local_t2p_l24438_45e95e8a3d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24437_0e854af940_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("insert")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24437_0e854af940_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24438_45e95e8a3d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _storage._copy_722c8d56560652(value_13, True)
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _Cell(value_16)
                        return value_12(value_15, value_17)
                    return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba), (state, capture0, capture1,))
                value_18 = _roots.keep(value_12(value_9, value_11))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
