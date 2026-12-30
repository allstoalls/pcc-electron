# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_0f4d84ac92(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_0f4d84ac92"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0(state, local_t2p_l25243_736ea1547d_0, local_t2p_l25244_b8dca74a7c_1, local_t2p_l25245_15f9925804_2, local_t2p_l25246_9e3a09d5e2_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0, unit_26d83b3b3348, unit_41a0f735a912, unit_59bd8e19b0fc
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_f as unit_26d83b3b3348
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0 = True
    with state._heap.frame(state, (local_t2p_l25243_736ea1547d_0, local_t2p_l25244_b8dca74a7c_1, local_t2p_l25245_15f9925804_2, local_t2p_l25246_9e3a09d5e2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l25246_9e3a09d5e2_3.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l25244_b8dca74a7c_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l25246_9e3a09d5e2_3.get()
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        value_18 = (value_17._fields[6].get() if value_17._addressed & (1 << 6) else value_17._fields[6])
                        value_19 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_18)
                        local_t2p_l25247_d5d0bf4cec_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l25247_d5d0bf4cec_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_8b58d2ee2c(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_8b58d2ee2c, invoke, clone, state._function_code(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_8b58d2ee2c), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7(state, value_11, value_13, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l25248_2166672490_27 = value_27
                _roots.scopes[-1].append(local_t2p_l25248_2166672490_27)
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
                value_29 = local_t2p_l25245_15f9925804_2.get()
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l25248_2166672490_27
                value_32 = value_30.capacity
                try:
                    value_30.cells.append(_Cell(value_31))
                    value_33 = len(value_30.cells)
                    value_30.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                    if value_30.capacity != value_32:
                        value_30.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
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
                value_34 = local_t2p_l25248_2166672490_27
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l25243_736ea1547d_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3b77a23330(state, value_35, value_37)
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
                value_39 = _roots.keep("t2p-browser-replay: original preload initialization completed")
                sys.stdout.write(" ".join([value_39]) + "\n")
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
