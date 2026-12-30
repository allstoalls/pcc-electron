# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2 = False
def fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2"
    global _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2, unit_0b1c3bff8510, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2 = True
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l12_ce5cecb714_0.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l13_7c5e0b83ce_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14_1e0578a88a_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l15_c11a0aeb31_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = value_16.clone() if value_16 is not None else None
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_8, value_10, value_11, value_12, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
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

_linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999 = False
def fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999"
    global _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999, unit_4d89f1d7a209, unit_628c875e6a60, unit_978244ecfe9e, unit_bc6881a8b4aa
    if not _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999 = True
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_6, value_8)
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
            _stmt_stack.append([])
            try:
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("hasOwn")
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l23_70c7383ef8_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1):
                    def invoke():
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce(state, capture0, capture1)
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        return value_17(value_19, value_22)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce), (state, capture0, capture1,))
                value_23 = _roots.keep(value_17(value_14, value_16))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_11, value_12, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                return value_27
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
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966(state, local_t2p_l343_a5205c3b57_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966 = True
    with state._heap.frame(state, (local_t2p_l343_a5205c3b57_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l343_a5205c3b57_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("role")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l344_14dfc5db96_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l344_14dfc5db96_7)
                    value_10 = value_9
                _roots.operands[0].append(value_10)
                return value_10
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f(state, local_t2p_l393_684f42a4bb_0, local_t2p_l394_ee865972b1_1, local_t2p_l395_a63f6b0a08_2, local_t2p_l396_9ca710b6bd_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f"
    with state._heap.frame(state, (local_t2p_l393_684f42a4bb_0, local_t2p_l394_ee865972b1_1, local_t2p_l395_a63f6b0a08_2, local_t2p_l396_9ca710b6bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l393_684f42a4bb_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l394_ee865972b1_1.get()
                value_11 = local_t2p_l395_a63f6b0a08_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l396_9ca710b6bd_3.get()
                _stmt_stack[-1].append(value_12)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_13 = value_9.invoke(value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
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
