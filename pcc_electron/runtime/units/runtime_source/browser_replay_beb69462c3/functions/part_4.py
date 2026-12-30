# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_browser_replay_ts_jsBrowserClickS_a750d344c8(state, local_t2p_l24920_82533acbcf_0, local_t2p_l24921_d8135aedc5_1, local_t2p_l24922_cf5e4f8663_2, local_t2p_l24923_049a03a1ea_3):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserClickS_a750d344c8"
    with state._heap.frame(state, (local_t2p_l24920_82533acbcf_0, local_t2p_l24921_d8135aedc5_1, local_t2p_l24922_cf5e4f8663_2, local_t2p_l24923_049a03a1ea_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24922_cf5e4f8663_2.get()
                value_6 = value_5 != 0.0
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l24923_049a03a1ea_3.get()
                    value_9 = value_8 != 0.0
                    value_7 = value_9
                if value_7:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l24924_4c003b9621_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = _roots.keep(local_t2p_l24924_4c003b9621_10)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Cell(0.0)
                        value_15 = _Cell(0.0)
                        value_16 = _Vector([value_14, value_15], 2)
                        local_t2p_l24925_3215f7ba77_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l24925_3215f7ba77_16)
                    value_19 = value_18
                _roots.operands[0].append(value_19)
                return value_19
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f7e79a7ba3(state, local_t2p_l25347_c183e1d00c_0, local_t2p_l25348_f1b6f0d3ad_1, local_t2p_l25349_e8b5ddd178_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f7e79a7ba3"
    with state._heap.frame(state, (local_t2p_l25347_c183e1d00c_0, local_t2p_l25348_f1b6f0d3ad_1, local_t2p_l25349_e8b5ddd178_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l25347_c183e1d00c_0.get()
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = _roots.keep("t2p-browser-error:")
                        value_6 = local_t2p_l25348_f1b6f0d3ad_1.get()
                        value_7 = _roots.keep(value_6)
                        value_8 = local_t2p_l25349_e8b5ddd178_2.get()
                        value_9 = _roots.keep(value_8)
                        sys.stdout.write(" ".join([value_5, value_7, value_9]) + "\n")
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

_linked_fn_t2p_rt_browser_replay_ts_bindHostService_d24e3c8fe8 = False
def fn_t2p_rt_browser_replay_ts_bindHostService_d24e3c8fe8(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_bindHostService_d24e3c8fe8"
    global _linked_fn_t2p_rt_browser_replay_ts_bindHostService_d24e3c8fe8, unit_64879266731e
    if not _linked_fn_t2p_rt_browser_replay_ts_bindHostService_d24e3c8fe8:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_7 as unit_64879266731e
        _linked_fn_t2p_rt_browser_replay_ts_bindHostService_d24e3c8fe8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c4eb3a87b(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c4eb3a87b, invoke, clone, state._function_code(unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c4eb3a87b), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_de594f3382 = False
def fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_de594f3382(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_de594f3382"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_de594f3382, unit_3b5955ba2f69
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_de594f3382:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_9 as unit_3b5955ba2f69
        _linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_de594f3382 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3b5955ba2f69.fn_t2p_rt_browser_replay_ts_serviceChannels_a933611391(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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
