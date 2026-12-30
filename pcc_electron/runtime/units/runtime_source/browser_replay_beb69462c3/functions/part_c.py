# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_348d5f728d = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_348d5f728d(state, local_t2p_l24958_f949a36911_0, local_t2p_l24959_67bdf58c51_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_348d5f728d"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_348d5f728d, unit_83262983a516, unit_a953c4e1df41
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_348d5f728d:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3 import types as unit_a953c4e1df41
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_348d5f728d = True
    with state._heap.frame(state, (local_t2p_l24958_f949a36911_0, local_t2p_l24959_67bdf58c51_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_browser_replay_ts_operationKeys_7_92a46811e3.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24958_f949a36911_0.get()
                value_6 = value_4.capacity
                try:
                    value_4.cells.append(_Cell(value_5))
                    value_7 = len(value_4.cells)
                    value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
                    if value_4.capacity != value_6:
                        value_4.owner = object()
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
                value_8 = state.global_t2p_rt_browser_replay_ts_serviceChannels_b3e55c0494.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l24958_f949a36911_0.get()
                        value_11 = local_t2p_l24959_67bdf58c51_1.get()
                        value_12 = unit_a953c4e1df41.Type_t2p_rt_browser_replay_ts_ServiceChannel__f1703c9a71(value_10, value_11)
                        local_t2p_l24960_029216c92e_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l24960_029216c92e_12)
                    value_15 = value_14
                value_16 = value_9.capacity
                try:
                    value_9.cells.append(_Cell(value_15))
                    value_17 = len(value_9.cells)
                    value_9.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
                    if value_9.capacity != value_16:
                        value_9.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d = False
def fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d(state) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d"
    global _linked_fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("TAGC_DOCUMENT_CLICKS")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_1)
                _stmt_stack[-1].append(value_2)
                local_t2p_l24963_1f602ae23e_2 = value_2
                _roots.scopes[-1].append(local_t2p_l24963_1f602ae23e_2)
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
                value_4 = local_t2p_l24963_1f602ae23e_2
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l24963_1f602ae23e_2
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                    value_11 = value_10 == "1"
                    value_7 = value_11
                return value_7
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

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4bd603978f = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4bd603978f(state, local_t2p_l24976_d0176c400f_0, local_t2p_l24977_63528c2ab4_1, local_t2p_l24978_c32efb9922_2, local_t2p_l24979_bb0aaeda9b_3, local_t2p_l24980_bef12bfc2c_4, local_t2p_l24981_d098a42106_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4bd603978f"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4bd603978f, unit_a5245738e9c6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4bd603978f:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_4bd603978f = True
    with state._heap.frame(state, (local_t2p_l24976_d0176c400f_0, local_t2p_l24977_63528c2ab4_1, local_t2p_l24978_c32efb9922_2, local_t2p_l24979_bb0aaeda9b_3, local_t2p_l24980_bef12bfc2c_4, local_t2p_l24981_d098a42106_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l24976_d0176c400f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24977_63528c2ab4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24978_c32efb9922_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l24979_bb0aaeda9b_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l24980_bef12bfc2c_4.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l24981_d098a42106_5.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l24982_d0de5b1a5e_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l24982_d0de5b1a5e_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_25)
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

def fn_t2p_rt_browser_replay_ts_pushUnits_31049_b42345a512(state, local_t2p_l25205_b6c3b07cc1_0, local_t2p_l25206_79dbceb286_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_pushUnits_31049_b42345a512"
    with state._heap.frame(state, (local_t2p_l25205_b6c3b07cc1_0, local_t2p_l25206_79dbceb286_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l25207_c27e051b20_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l25207_c27e051b20_2
                            value_5 = local_t2p_l25206_79dbceb286_1.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            try:
                                value_12 = local_t2p_l25206_79dbceb286_1.get()
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                value_14 = local_t2p_l25207_c27e051b20_2
                                value_15 = value_14
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                local_t2p_l25208_5924e0927d_17 = value_17
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l25205_b6c3b07cc1_0.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l25208_5924e0927d_17
                                if 256.0 == 0.0:
                                    value_22 = float('nan')
                                else:
                                    try:
                                        value_22 = math.fmod(value_21, 256.0)
                                    except ValueError:
                                        value_22 = float('nan')
                                value_23 = value_20.capacity
                                try:
                                    value_20.cells.append(_Cell(value_22))
                                    value_24 = len(value_20.cells)
                                    value_20.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                                    if value_20.capacity != value_23:
                                        value_20.owner = object()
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
                                value_25 = local_t2p_l25205_b6c3b07cc1_0.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l25208_5924e0927d_17
                                value_28 = local_t2p_l25208_5924e0927d_17
                                if 256.0 == 0.0:
                                    value_29 = float('nan')
                                else:
                                    try:
                                        value_29 = math.fmod(value_28, 256.0)
                                    except ValueError:
                                        value_29 = float('nan')
                                value_30 = value_27 - value_29
                                if 256.0 == 0.0:
                                    value_31 = float('nan') if value_30 == 0.0 or math.isnan(value_30) else math.copysign(float('inf'), value_30 * math.copysign(1.0, 256.0))
                                else:
                                    value_31 = value_30 / 256.0
                                value_32 = value_26.capacity
                                try:
                                    value_26.cells.append(_Cell(value_31))
                                    value_33 = len(value_26.cells)
                                    value_26.capacity = value_32 if value_33 <= value_32 else max(value_33, max(1, value_32 * 2))
                                    if value_26.capacity != value_32:
                                        value_26.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_34 = local_t2p_l25207_c27e051b20_2
                                value_35 = value_34 + 1.0
                                local_t2p_l25207_c27e051b20_2 = value_35
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b(state, local_t2p_l25270_ba460ba7a2_0, local_t2p_l25271_b79ffa242c_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b = True
    with state._heap.frame(state, (local_t2p_l25270_ba460ba7a2_0, local_t2p_l25271_b79ffa242c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_15a7e022b4(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_15a7e022b4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
