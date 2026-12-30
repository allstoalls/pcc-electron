# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = False
def fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff"
    global _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l50_a93244f920_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l51_495981ac44_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l50_a93244f920_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l51_495981ac44_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l52_4223434bf1_2.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_16)
                        value_18 = value_17
                        if value_17:
                            value_19 = local_t2p_l52_4223434bf1_2.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = value_19.tag
                            value_21 = value_20 == 0
                            value_18 = value_21
                        if value_18:
                            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_23)
                            value_22 = value_23
                        else:
                            value_24 = local_t2p_l52_4223434bf1_2.get()
                            _stmt_stack[-1].append(value_24)
                            value_22 = value_24
                        value_25 = _Cell(value_22)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSetKey_350698____68f7571244(state, value_12, value_14, value_25)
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_0d8d96bf2f = True
    with state._heap.frame(state, (local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l326_c078a6d1d4_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = local_t2p_l327_e6eb69a503_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("toolTip")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_4, value_9], 2))
                        local_t2p_l328_670452ffce_10 = _roots.bind(_Cell(value_10))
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
                    value_12 = _roots.keep(local_t2p_l328_670452ffce_10)
                    value_13 = value_12
                _roots.operands[0].append(value_13)
                return value_13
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
                        local_t2p_l400_502dc902b0_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l400_502dc902b0_1)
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d, unit_0b1c3bff8510, unit_628c875e6a60
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b752f3af8d = True
    with state._heap.frame(state, (local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l404_5f22ac6c13_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("insert")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l404_5f22ac6c13_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l405_1e5446f27f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke():
                        return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba(state, capture0, capture1)
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _Cell(value_14)
                        return value_10(value_13, value_15)
                    return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_2f3123c2ba), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_7, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_4, value_5, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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
