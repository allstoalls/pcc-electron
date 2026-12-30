# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_014f990f61 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_014f990f61(state, local_t2p_l24969_9880a58b5d_0, local_t2p_l24970_7a5c68d19c_1, local_t2p_l24971_8a9ebaf1ce_2, local_t2p_l24972_9aa43d8c4f_3, local_t2p_l24973_7662b06cb1_4, local_t2p_l24974_83f9e52318_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_014f990f61"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_014f990f61, unit_502dee50c8d5, unit_a5245738e9c6, unit_bf1fa2fbb3cc
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_014f990f61:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_1 as unit_502dee50c8d5
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_014f990f61 = True
    with state._heap.frame(state, (local_t2p_l24969_9880a58b5d_0, local_t2p_l24970_7a5c68d19c_1, local_t2p_l24971_8a9ebaf1ce_2, local_t2p_l24972_9aa43d8c4f_3, local_t2p_l24973_7662b06cb1_4, local_t2p_l24974_83f9e52318_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24969_9880a58b5d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24970_7a5c68d19c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24971_8a9ebaf1ce_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l24972_9aa43d8c4f_3.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0):
                        return unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_55af15c361(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_55af15c361, invoke, clone, state._function_code(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_55af15c361), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke():
                        return unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_0f4d84ac92(state)
                    def clone():
                        return value_19()
                    return _Function(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_0f4d84ac92, invoke, clone, state._function_code(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_0f4d84ac92), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    try:
                        value_22 = local_t2p_l24973_7662b06cb1_4.get()
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_23], 1)
                        local_t2p_l24975_41e029c56e_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l24975_41e029c56e_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l24974_83f9e52318_5.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18(state, value_9, value_11, value_13, value_15, value_18, value_21, value_28, value_30)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63(state, local_t2p_l25266_f802d4509b_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63 = True
    with state._heap.frame(state, (local_t2p_l25266_f802d4509b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: original main window destruction requires the native PCC-GUI owner")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2)
                _stmt_stack[-1].append(value_3)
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
