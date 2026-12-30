# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4b957e23 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4b957e23(state, local_t2p_l24962_4f6e103a88_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4b957e23"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4b957e23, unit_83262983a516
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4b957e23:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_ef4b957e23 = True
    with state._heap.frame(state, (local_t2p_l24962_4f6e103a88_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l24962_4f6e103a88_0.get()
                state.global_t2p_rt_browser_replay_ts_installOperatio_c494bbc3c2.value = value_2
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_37d6a2b7da = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_37d6a2b7da(state, local_t2p_l25015_844f4bc318_0, local_t2p_l25016_e8b256b862_1, local_t2p_l25017_290fd15a41_2, local_t2p_l25018_092dd5983b_3, local_t2p_l25019_0fe11aa7a5_4, local_t2p_l25020_db4a576227_5, local_t2p_l25021_896b5fc73b_6, local_t2p_l25022_2ebe628083_7, local_t2p_l25023_7b8b0cc363_8, local_t2p_l25024_2da559c557_9, local_t2p_l25025_d82ea131e1_10, local_t2p_l25026_aadca9af6b_11, local_t2p_l25027_7724618173_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_37d6a2b7da"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_37d6a2b7da, unit_8f845ae2e93b
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_37d6a2b7da:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_8 as unit_8f845ae2e93b
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_37d6a2b7da = True
    with state._heap.frame(state, (local_t2p_l25015_844f4bc318_0, local_t2p_l25016_e8b256b862_1, local_t2p_l25017_290fd15a41_2, local_t2p_l25018_092dd5983b_3, local_t2p_l25019_0fe11aa7a5_4, local_t2p_l25020_db4a576227_5, local_t2p_l25021_896b5fc73b_6, local_t2p_l25022_2ebe628083_7, local_t2p_l25023_7b8b0cc363_8, local_t2p_l25024_2da559c557_9, local_t2p_l25025_d82ea131e1_10, local_t2p_l25026_aadca9af6b_11, local_t2p_l25027_7724618173_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l25015_844f4bc318_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l25016_e8b256b862_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l25017_290fd15a41_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l25018_092dd5983b_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l25019_0fe11aa7a5_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l25020_db4a576227_5.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l25021_896b5fc73b_6.get()
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l25022_2ebe628083_7.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l25023_7b8b0cc363_8.get()
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l25024_2da559c557_9.get()
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l25025_d82ea131e1_10.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    try:
                        value_37 = local_t2p_l25026_aadca9af6b_11.get()
                        value_38 = _Cell(value_37)
                        value_39 = _Vector([value_38], 1)
                        local_t2p_l25028_a2f12639e5_39 = _roots.bind(_Cell(value_39))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l25028_a2f12639e5_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l25027_7724618173_12.get()
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_43, value_45)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d(state, local_t2p_l25258_cbc1e689c6_0, local_t2p_l25259_54d197f0b6_1, local_t2p_l25260_a8d5e854a7_2, local_t2p_l25261_a71250c3b9_3):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d, unit_276a81d31fb4, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d = True
    with state._heap.frame(state, (local_t2p_l25258_cbc1e689c6_0, local_t2p_l25259_54d197f0b6_1, local_t2p_l25260_a8d5e854a7_2, local_t2p_l25261_a71250c3b9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l25258_cbc1e689c6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("document")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("path")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l25262_096d54bf2d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l25262_096d54bf2d_12)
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
                value_14 = local_t2p_l25262_096d54bf2d_12
                value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                value_16 = value_15 != 4
                value_17 = value_16
                if not value_16:
                    value_18 = local_t2p_l25261_a71250c3b9_3.get()
                    value_19 = local_t2p_l25262_096d54bf2d_12
                    if value_19.tag != 4:
                        raise PortableFault(1, None)
                    value_20 = value_19._read(0)
                    value_21 = value_18 != value_20
                    value_17 = value_21
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_22 = _Cell("t2p: original main loadFile differs from the bound renderer document")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        _roots.operands[0].append(value_23)
                        return value_23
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
                value_24 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_24)
                local_t2p_l25263_681cd7819b_24 = value_24
                _roots.scopes[-1].append(local_t2p_l25263_681cd7819b_24)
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
                value_26 = local_t2p_l25259_54d197f0b6_1.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l25263_681cd7819b_24
                value_29 = value_27.capacity
                try:
                    value_27.cells.append(_Cell(value_28))
                    value_30 = len(value_27.cells)
                    value_27.capacity = value_29 if value_30 <= value_29 else max(value_30, max(1, value_29 * 2))
                    if value_27.capacity != value_29:
                        value_27.owner = object()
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
            try:
                value_31 = local_t2p_l25263_681cd7819b_24
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _roots.operands[0].append(value_34)
                return value_34
            finally:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d(state, local_t2p_l25319_f71e4777d6_0, local_t2p_l25320_ac525d0396_1, local_t2p_l25321_268b818676_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d, unit_c790a5ee1f15, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d:
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d = True
    with state._heap.frame(state, (local_t2p_l25319_f71e4777d6_0, local_t2p_l25320_ac525d0396_1, local_t2p_l25321_268b818676_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l25319_f71e4777d6_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_8 > 0.0
                if value_9:
                    _stmt_stack.append([])
                    try:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l25319_f71e4777d6_0.get()
                                _stmt_stack[-1].append(value_10)
                                if value_10 is None:
                                    raise PortableFault(1, None)
                                value_11 = value_10.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = 0.0
                                if math.isnan(value_12):
                                    value_12 = 0
                                elif math.isinf(value_12):
                                    value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                                else:
                                    value_12 = int(value_12)
                                value_13 = int(value_12) & ((1 << 64) - 1)
                                if value_13 < 0 or value_13 >= len(value_11.cells):
                                    raise PortableFault(1, None)
                                value_14 = value_11.cells[value_13].get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e(state, value_17)
                                value_19 = value_18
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
                            if not value_19:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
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
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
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
                while True:
                    try:
                        value_21 = local_t2p_l25320_ac525d0396_1.get()
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = len(value_22.cells)
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = float(value_24)
                        value_26 = value_25 > 0.0
                        value_27 = value_26
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_27:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l25320_ac525d0396_1.get()
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = local_t2p_l25320_ac525d0396_1.get()
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                value_32 = len(value_31.cells)
                                value_33 = int(value_32) & ((1 << 64) - 1)
                                value_34 = float(value_33)
                                value_35 = value_34 - 1.0
                                value_36 = value_35
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_29.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_29.cells[value_37].get()
                                local_t2p_l25322_7e103650ef_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l25322_7e103650ef_38)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l25320_ac525d0396_1.get()
                                _stmt_stack[-1].append(value_40)
                                if value_40 is None:
                                    raise PortableFault(1, None)
                                value_41 = value_40.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = len(value_41.cells)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                value_44 = value_43 > 0
                                if value_44:
                                    _stmt_stack.append([])
                                    try:
                                        value_45 = local_t2p_l25320_ac525d0396_1.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l25320_ac525d0396_1.get()
                                        _stmt_stack[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = len(value_47.cells)
                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                        value_50 = value_49 - 1
                                        value_51 = int(value_50) & ((1 << 64) - 1)
                                        if value_45 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_45.get()
                                        _stmt_stack[-1].append(value_52)
                                        if value_51 < 0 or value_51 > len(value_52.cells):
                                            raise PortableFault(1, None)
                                        for value_53 in value_52.cells[value_51:]:
                                            value_53.clear()
                                        del value_52.cells[value_51:]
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
                                value_54 = local_t2p_l25322_7e103650ef_38
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                _stmt_stack[-1].append(value_56)
                                value_57 = _storage._copy_722c8d56560652(value_56, False)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                with _roots.heap.scope_context:
                                    try:
                                        value_61 = _Vector([], 0)
                                        local_t2p_l25323_5452536201_61 = _roots.bind(_Cell(value_61))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_63 = _roots.keep(local_t2p_l25323_5452536201_61)
                                    value_64 = value_63
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_58, value_60, value_65)
                                _stmt_stack[-1].append(value_66)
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
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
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
                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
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
                value_68 = local_t2p_l25321_268b818676_2.get()
                _stmt_stack[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = value_72 > 0.0
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_74 = local_t2p_l25321_268b818676_2.get()
                        _stmt_stack[-1].append(value_74)
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = 0.0
                        if math.isnan(value_76):
                            value_76 = 0
                        elif math.isinf(value_76):
                            value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                        else:
                            value_76 = int(value_76)
                        value_77 = int(value_76) & ((1 << 64) - 1)
                        if value_77 < 0 or value_77 >= len(value_75.cells):
                            raise PortableFault(1, None)
                        value_78 = value_75.cells[value_77].get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                        _stmt_stack[-1].append(value_79)
                        raise _Thrown("_exception_722c8d56560652", value_79, True)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26(state, local_t2p_l25365_0f1ad1da56_0, local_t2p_l25366_e4e423f74a_1, local_t2p_l25367_7a0f4d2647_2, local_t2p_l25368_16acaa6e35_3, local_t2p_l25369_3e5260512b_4, local_t2p_l25370_28cf3945f5_5, local_t2p_l25371_52acd6f776_6, local_t2p_l25372_29edd629e7_7, local_t2p_l25373_91b53553f7_8, local_t2p_l25374_56aeaa5370_9, local_t2p_l25375_874d53091f_10):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26, unit_8f845ae2e93b
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_8 as unit_8f845ae2e93b
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26 = True
    with state._heap.frame(state, (local_t2p_l25365_0f1ad1da56_0, local_t2p_l25366_e4e423f74a_1, local_t2p_l25367_7a0f4d2647_2, local_t2p_l25368_16acaa6e35_3, local_t2p_l25369_3e5260512b_4, local_t2p_l25370_28cf3945f5_5, local_t2p_l25371_52acd6f776_6, local_t2p_l25372_29edd629e7_7, local_t2p_l25373_91b53553f7_8, local_t2p_l25374_56aeaa5370_9, local_t2p_l25375_874d53091f_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l25372_29edd629e7_7.get()
                value_13 = value_12 < 0.0
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l25372_29edd629e7_7.get()
                    value_16 = local_t2p_l25366_e4e423f74a_1.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                    _stmt_stack[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = len(value_19.cells)
                    value_21 = int(value_20) & ((1 << 64) - 1)
                    value_22 = float(value_21)
                    value_23 = value_15 >= value_22
                    value_14 = value_23
                value_24 = value_14
                if not value_14:
                    value_25 = local_t2p_l25365_0f1ad1da56_0.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[13].get() if value_26._addressed & (1 << 13) else value_26._fields[13])
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[7].get() if value_28._addressed & (1 << 7) else value_28._fields[7])
                    value_24 = value_29
                if value_24:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_30 = _Vector([], 0)
                                local_t2p_l25376_7d74d3f377_30 = _roots.bind(_Cell(value_30))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = _roots.keep(local_t2p_l25376_7d74d3f377_30)
                            value_33 = value_32
                        _roots.operands[0].append(value_33)
                        return value_33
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
                value_34 = local_t2p_l25368_16acaa6e35_3.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = local_t2p_l25366_e4e423f74a_1.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                value_39 = value_35 != value_38
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l25371_52acd6f776_6.get()
                        _stmt_stack[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.invoke()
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
                value_42 = local_t2p_l25367_7a0f4d2647_2.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l25372_29edd629e7_7.get()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l25373_91b53553f7_8.get()
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l25374_56aeaa5370_9.get()
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l25375_874d53091f_10.get()
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_hostScroll_2659_e7eb3950ee(state, value_44, value_46, value_48, value_50, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l25377_9d28293a0e_53 = value_53
                _roots.scopes[-1].append(local_t2p_l25377_9d28293a0e_53)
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
                value_55 = local_t2p_l25373_91b53553f7_8.get()
                value_56 = value_55 != 0.0
                if value_56:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l25369_3e5260512b_4.get()
                        _stmt_stack[-1].append(value_57)
                        with _roots.heap.scope_context:
                            try:
                                value_58 = _Vector([], 0)
                                local_t2p_l25378_250ce6349c_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l25378_250ce6349c_58)
                            value_61 = value_60
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_57.value = value_61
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
                        value_62 = local_t2p_l25370_28cf3945f5_5.get()
                        _stmt_stack[-1].append(value_62)
                        with _roots.heap.scope_context:
                            try:
                                value_63 = _Vector([], 0)
                                local_t2p_l25379_76425644b5_63 = _roots.bind(_Cell(value_63))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = _roots.keep(local_t2p_l25379_76425644b5_63)
                            value_66 = value_65
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_62.value = value_66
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
            try:
                value_67 = local_t2p_l25377_9d28293a0e_53
                _roots.operands[0].append(value_67)
                return value_67
            finally:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1(state, local_t2p_l25380_8a25f47892_0, local_t2p_l25381_41b0a6df07_1, local_t2p_l25382_5ed0cd5e5f_2, local_t2p_l25383_8bc6e0fe87_3, local_t2p_l25384_3f10165803_4, local_t2p_l25385_a8625d1632_5, local_t2p_l25386_1383469b32_6, local_t2p_l25387_0285d01e24_7, local_t2p_l25388_e239421e0b_8):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1, unit_0090fdfaaad8, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1 = True
    with state._heap.frame(state, (local_t2p_l25380_8a25f47892_0, local_t2p_l25381_41b0a6df07_1, local_t2p_l25382_5ed0cd5e5f_2, local_t2p_l25383_8bc6e0fe87_3, local_t2p_l25384_3f10165803_4, local_t2p_l25385_a8625d1632_5, local_t2p_l25386_1383469b32_6, local_t2p_l25387_0285d01e24_7, local_t2p_l25388_e239421e0b_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l25386_1383469b32_6.get()
                value_11 = value_10 < 0.0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l25386_1383469b32_6.get()
                    value_14 = local_t2p_l25382_5ed0cd5e5f_2.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = len(value_17.cells)
                    value_19 = int(value_18) & ((1 << 64) - 1)
                    value_20 = float(value_19)
                    value_21 = value_13 >= value_20
                    value_12 = value_21
                value_22 = value_12
                if not value_12:
                    value_23 = local_t2p_l25380_8a25f47892_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[13].get() if value_24._addressed & (1 << 13) else value_24._fields[13])
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[7].get() if value_26._addressed & (1 << 7) else value_26._fields[7])
                    value_22 = value_27
                if value_22:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Vector([], 0)
                                local_t2p_l25389_9a3b0529da_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l25389_9a3b0529da_28)
                            value_31 = value_30
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l25384_3f10165803_4.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = local_t2p_l25382_5ed0cd5e5f_2.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                value_37 = value_33 != value_36
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l25385_a8625d1632_5.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.invoke()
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
                value_40 = local_t2p_l25381_41b0a6df07_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l25383_8bc6e0fe87_3.get()
                _stmt_stack[-1].append(value_41)
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = local_t2p_l25386_1383469b32_6.get()
                value_44 = local_t2p_l25387_0285d01e24_7.get()
                value_45 = local_t2p_l25388_e239421e0b_8.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_46 = value_40.invoke(value_42, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l25390_5838a4252b_46 = value_46
                _roots.scopes[-1].append(local_t2p_l25390_5838a4252b_46)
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
                value_48 = local_t2p_l25390_5838a4252b_46
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = len(value_49.cells)
                value_51 = int(value_50) & ((1 << 64) - 1)
                value_52 = float(value_51)
                value_53 = value_52 != 32.0
                value_54 = value_53
                if not value_53:
                    value_55 = local_t2p_l25390_5838a4252b_46
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(0.0)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_56, value_57)
                    value_59 = local_t2p_l25383_8bc6e0fe87_3.get()
                    _stmt_stack[-1].append(value_59)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    value_61 = value_58 != value_60
                    value_54 = value_61
                value_62 = value_54
                if not value_54:
                    value_63 = local_t2p_l25390_5838a4252b_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = _Cell(4.0)
                    _stmt_stack[-1].append(value_65)
                    value_66 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_64, value_65)
                    value_67 = local_t2p_l25386_1383469b32_6.get()
                    value_68 = value_66 != value_67
                    value_62 = value_68
                value_69 = value_62
                if not value_62:
                    value_70 = local_t2p_l25390_5838a4252b_46
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(8.0)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_71, value_72)
                    value_74 = local_t2p_l25387_0285d01e24_7.get()
                    value_75 = value_73 != value_74
                    value_69 = value_75
                value_76 = value_69
                if not value_69:
                    value_77 = local_t2p_l25390_5838a4252b_46
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell(12.0)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_78, value_79)
                    value_81 = local_t2p_l25388_e239421e0b_8.get()
                    value_82 = value_80 != value_81
                    value_76 = value_82
                value_83 = value_76
                if not value_76:
                    value_84 = local_t2p_l25390_5838a4252b_46
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(24.0)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_85, value_86)
                    value_88 = value_87 < 0.0
                    value_83 = value_88
                value_89 = value_83
                if not value_83:
                    value_90 = local_t2p_l25390_5838a4252b_46
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell(28.0)
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_91, value_92)
                    value_94 = value_93 < 0.0
                    value_89 = value_94
                if value_89:
                    _stmt_stack.append([])
                    try:
                        value_95 = _Cell("t2p: invalid native range reply")
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_95)
                        _stmt_stack[-1].append(value_96)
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
                                value_97 = _Vector([], 0)
                                local_t2p_l25391_a83d987c67_97 = _roots.bind(_Cell(value_97))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_99 = _roots.keep(local_t2p_l25391_a83d987c67_97)
                            value_100 = value_99
                        _roots.operands[0].append(value_100)
                        return value_100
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
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l25390_5838a4252b_46
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(16.0)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_102, value_103)
                        if 64.0 == 0.0:
                            value_105 = float('nan') if value_104 == 0.0 or math.isnan(value_104) else math.copysign(float('inf'), value_104 * math.copysign(1.0, 64.0))
                        else:
                            value_105 = value_104 / 64.0
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = local_t2p_l25390_5838a4252b_46
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(20.0)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_108, value_109)
                        if 64.0 == 0.0:
                            value_111 = float('nan') if value_110 == 0.0 or math.isnan(value_110) else math.copysign(float('inf'), value_110 * math.copysign(1.0, 64.0))
                        else:
                            value_111 = value_110 / 64.0
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l25390_5838a4252b_46
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(24.0)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_114, value_115)
                        if 64.0 == 0.0:
                            value_117 = float('nan') if value_116 == 0.0 or math.isnan(value_116) else math.copysign(float('inf'), value_116 * math.copysign(1.0, 64.0))
                        else:
                            value_117 = value_116 / 64.0
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l25390_5838a4252b_46
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(28.0)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_120, value_121)
                        if 64.0 == 0.0:
                            value_123 = float('nan') if value_122 == 0.0 or math.isnan(value_122) else math.copysign(float('inf'), value_122 * math.copysign(1.0, 64.0))
                        else:
                            value_123 = value_122 / 64.0
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _roots.keep(_Vector([value_106, value_112, value_118, value_124], 4))
                        local_t2p_l25392_522b82ca4f_125 = _roots.bind(_Cell(value_125))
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
                    value_127 = _roots.keep(local_t2p_l25392_522b82ca4f_125)
                    value_128 = value_127
                _roots.operands[0].append(value_128)
                return value_128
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
