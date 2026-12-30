# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, local_t2p_l24918_cbcf07acf5_0, local_t2p_l24919_7581c65dea_1) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l24918_cbcf07acf5_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = local_t2p_l24919_7581c65dea_1.get()
            value_6 = value_5
            if math.isnan(value_6):
                value_6 = 0
            elif math.isinf(value_6):
                value_6 = ((1 << 64) - 1) if value_6 > 0 else 0
            else:
                value_6 = int(value_6)
            value_7 = int(value_6) & ((1 << 64) - 1)
            if value_7 < 0 or value_7 >= len(value_4.cells):
                raise PortableFault(1, None)
            value_8 = value_4.cells[value_7].get()
            value_9 = local_t2p_l24918_cbcf07acf5_0.get()
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9.get()
            value_11 = local_t2p_l24919_7581c65dea_1.get()
            value_12 = value_11 + 1.0
            value_13 = value_12
            if math.isnan(value_13):
                value_13 = 0
            elif math.isinf(value_13):
                value_13 = ((1 << 64) - 1) if value_13 > 0 else 0
            else:
                value_13 = int(value_13)
            value_14 = int(value_13) & ((1 << 64) - 1)
            if value_14 < 0 or value_14 >= len(value_10.cells):
                raise PortableFault(1, None)
            value_15 = value_10.cells[value_14].get()
            value_16 = 256.0 * value_15
            value_17 = value_8 + value_16
            value_18 = local_t2p_l24918_cbcf07acf5_0.get()
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18.get()
            value_20 = local_t2p_l24919_7581c65dea_1.get()
            value_21 = value_20 + 2.0
            value_22 = value_21
            if math.isnan(value_22):
                value_22 = 0
            elif math.isinf(value_22):
                value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
            else:
                value_22 = int(value_22)
            value_23 = int(value_22) & ((1 << 64) - 1)
            if value_23 < 0 or value_23 >= len(value_19.cells):
                raise PortableFault(1, None)
            value_24 = value_19.cells[value_23].get()
            value_25 = 65536.0 * value_24
            value_26 = value_17 + value_25
            value_27 = local_t2p_l24918_cbcf07acf5_0.get()
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27.get()
            value_29 = local_t2p_l24919_7581c65dea_1.get()
            value_30 = value_29 + 3.0
            value_31 = value_30
            if math.isnan(value_31):
                value_31 = 0
            elif math.isinf(value_31):
                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
            else:
                value_31 = int(value_31)
            value_32 = int(value_31) & ((1 << 64) - 1)
            if value_32 < 0 or value_32 >= len(value_28.cells):
                raise PortableFault(1, None)
            value_33 = value_28.cells[value_32].get()
            value_34 = 16777216.0 * value_33
            value_35 = value_26 + value_34
            _leaf_result = value_35
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l24918_cbcf07acf5_0, local_t2p_l24919_7581c65dea_1, _leaf_result))

def fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, local_t2p_l25080_64ac7ed6fc_0, local_t2p_l25081_e8620a7e7b_1) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7"
    with state._heap.frame(state, (local_t2p_l25080_64ac7ed6fc_0, local_t2p_l25081_e8620a7e7b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l25080_64ac7ed6fc_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l25081_e8620a7e7b_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_4, value_6)
                local_t2p_l25082_1f52c4ddf5_7 = value_7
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
                value_9 = local_t2p_l25082_1f52c4ddf5_7
                value_10 = value_9 < 2147483648.0
                if value_10:
                    value_12 = local_t2p_l25082_1f52c4ddf5_7
                    value_11 = value_12
                else:
                    value_13 = local_t2p_l25082_1f52c4ddf5_7
                    value_14 = value_13 - 4294967296.0
                    value_11 = value_14
                return value_11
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb(state, local_t2p_l25264_e0e759dcfb_0, local_t2p_l25265_0815e08576_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb, unit_978244ecfe9e, unit_ac2a4879f67a, unit_caa59d59ce3c
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb = True
    with state._heap.frame(state, (local_t2p_l25264_e0e759dcfb_0, local_t2p_l25265_0815e08576_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d(state)
                value_4 = value_3
                if value_3:
                    value_5 = local_t2p_l25264_e0e759dcfb_0.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_7 = len(value_6.cells)
                    value_8 = int(value_7) & ((1 << 64) - 1)
                    value_9 = float(value_8)
                    value_10 = value_9 == 1.0
                    value_4 = value_10
                value_11 = value_4
                if value_4:
                    value_12 = local_t2p_l25264_e0e759dcfb_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = 0.0
                    if math.isnan(value_14):
                        value_14 = 0
                    elif math.isinf(value_14):
                        value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                    else:
                        value_14 = int(value_14)
                    value_15 = int(value_14) & ((1 << 64) - 1)
                    if value_15 < 0 or value_15 >= len(value_13.cells):
                        raise PortableFault(1, None)
                    value_16 = value_13.cells[value_15].get()
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = local_t2p_l25265_0815e08576_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_20, value_23)
                    value_11 = value_24
                value_25 = value_11
                if value_11:
                    value_26 = local_t2p_l25264_e0e759dcfb_0.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = 0.0
                    if math.isnan(value_28):
                        value_28 = 0
                    elif math.isinf(value_28):
                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                    else:
                        value_28 = int(value_28)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    if value_29 < 0 or value_29 >= len(value_27.cells):
                        raise PortableFault(1, None)
                    value_30 = value_27.cells[value_29].get()
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                    value_33 = not (value_32)
                    value_25 = value_33
                if value_25:
                    try:
                        return None
                    finally:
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
                value_34 = _Cell("t2p: original main window presentation requires the native PCC-GUI owner")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_34)
                _stmt_stack[-1].append(value_35)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97(state, local_t2p_l25346_1f97e37ab0_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97 = True
    with state._heap.frame(state, (local_t2p_l25346_1f97e37ab0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l25346_1f97e37ab0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_4)
                value_6 = "t2p: browser callback: " + value_5
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                _stmt_stack[-1].append(value_8)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80(state, local_t2p_l25350_f3d257af2d_0, local_t2p_l25351_5e8c5b2306_1, local_t2p_l25352_e30df41427_2, local_t2p_l25353_291d31d132_3, local_t2p_l25354_72bb2605c8_4, local_t2p_l25355_1e3327fef3_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80, unit_1fd1babd2492
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80 = True
    with state._heap.frame(state, (local_t2p_l25350_f3d257af2d_0, local_t2p_l25351_5e8c5b2306_1, local_t2p_l25352_e30df41427_2, local_t2p_l25353_291d31d132_3, local_t2p_l25354_72bb2605c8_4, local_t2p_l25355_1e3327fef3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l25351_5e8c5b2306_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.invoke()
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
                value_9 = local_t2p_l25352_e30df41427_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l25352_e30df41427_2.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = value_11 + 1.0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_9.value = value_12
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
                value_13 = local_t2p_l25353_291d31d132_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l25350_f3d257af2d_0.get()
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
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                if value_13 is None:
                    raise PortableFault(1, None)
                value_13.value = value_20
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
                value_21 = local_t2p_l25354_72bb2605c8_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l25350_f3d257af2d_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[10].get() if value_23._addressed & (1 << 10) else value_23._fields[10])
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                if value_26:
                    value_28 = local_t2p_l25350_f3d257af2d_0.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = (value_29._fields[10].get() if value_29._addressed & (1 << 10) else value_29._fields[10])
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                    value_27 = value_32
                else:
                    value_33 = -(1.0)
                    value_27 = value_33
                if value_21 is None:
                    raise PortableFault(1, None)
                value_21.value = value_27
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
                value_34 = local_t2p_l25355_1e3327fef3_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l25350_f3d257af2d_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309(state, value_36)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_34.value = value_37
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_e792137d09 = False
def fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_e792137d09(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_e792137d09"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_e792137d09, unit_129b7a1e05cc
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_e792137d09:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        _linked_fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_e792137d09 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_bindHostService_d24e3c8fe8(state)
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
