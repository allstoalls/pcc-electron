# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb = False
def fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb(state, local_t2p_l29658_e6b5264aea_0):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb"
    global _linked_fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb = True
    with state._heap.frame(state, (local_t2p_l29658_e6b5264aea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = state.global_t2p_rt_electron_main_globals_ts_wrapperT_1d9bad1ef7.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l29658_e6b5264aea_0.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        return value_10(value_12)
                    return _Function(fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe, invoke, clone, state._function_code(fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe), (state, capture0,))
                value_13 = _roots.keep(value_10(value_9))
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2, value_3, value_5, value_6, value_7, value_14)
                _stmt_stack[-1].append(value_15)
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

_linked_fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b = False
def fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b(state, local_t2p_l29659_c522b1caca_0):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b"
    global _linked_fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b, unit_2c6c4e2fd794
    if not _linked_fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b:
        from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
        _linked_fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b = True
    with state._heap.frame(state, (local_t2p_l29659_c522b1caca_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l29659_c522b1caca_0.get()
                value_3 = value_2 == "process"
                if value_3:
                    _stmt_stack.append([])
                    try:
                        value_4 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state)
                        _stmt_stack[-1].append(value_4)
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
                value_5 = local_t2p_l29659_c522b1caca_0.get()
                value_6 = value_5 == "setTimeout"
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = state.global_t2p_rt_electron_main_globals_ts_setTimeo_226dbc9240.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                        value_9 = value_8 == 0
                        if value_9:
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l29659_c522b1caca_0.get()
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb(state, value_11)
                                _stmt_stack[-1].append(value_12)
                                state.global_t2p_rt_electron_main_globals_ts_setTimeo_226dbc9240.value = _storage._store_722c8d56560652(state.global_t2p_rt_electron_main_globals_ts_setTimeo_226dbc9240.value, value_12)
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
                        value_13 = state.global_t2p_rt_electron_main_globals_ts_setTimeo_226dbc9240.get()
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l29659_c522b1caca_0.get()
                value_16 = value_15 == "setInterval"
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = state.global_t2p_rt_electron_main_globals_ts_setInter_b52ca0bfcf.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                        value_19 = value_18 == 0
                        if value_19:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l29659_c522b1caca_0.get()
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb(state, value_21)
                                _stmt_stack[-1].append(value_22)
                                state.global_t2p_rt_electron_main_globals_ts_setInter_b52ca0bfcf.value = _storage._store_722c8d56560652(state.global_t2p_rt_electron_main_globals_ts_setInter_b52ca0bfcf.value, value_22)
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
                        value_23 = state.global_t2p_rt_electron_main_globals_ts_setInter_b52ca0bfcf.get()
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = state.global_t2p_rt_electron_main_globals_ts_setImmed_a13cabd224.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                value_27 = value_26 == 0
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l29659_c522b1caca_0.get()
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = fn_t2p_rt_electron_main_globals_ts_wrapper__4ade41c2cb(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        state.global_t2p_rt_electron_main_globals_ts_setImmed_a13cabd224.value = _storage._store_722c8d56560652(state.global_t2p_rt_electron_main_globals_ts_setImmed_a13cabd224.value, value_30)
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
                value_31 = state.global_t2p_rt_electron_main_globals_ts_setImmed_a13cabd224.get()
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f = False
def fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f"
    global _linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f, unit_85c028eaea59, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f:
        from pcc_node_runtime.runtime.units.runtime_source import node_global_installation_72added7b0 as unit_85c028eaea59
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsScopedGlobal_773____41e8dea470(state)
                _stmt_stack[-1].append(value_1)
                local_t2p_l29660_2e56463982_1 = value_1
                _roots.scopes[-1].append(local_t2p_l29660_2e56463982_1)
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
                value_3 = local_t2p_l29660_2e56463982_1
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 0
                if value_5:
                    try:
                        value_6 = local_t2p_l29660_2e56463982_1
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _roots.operands[0].append(value_7)
                        return value_7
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
                def value_8():
                    def invoke(argument0):
                        return fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b, invoke, clone, state._function_code(fn_t2p_rt_electron_main_globals_ts_mainValu_f7c7d6b13b), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_85c028eaea59.fn_t2p_rt_node_global_installation_ts_jsSel_77767986af(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l29661_f8bc13032b_11 = value_11
                _roots.scopes[-1].append(local_t2p_l29661_f8bc13032b_11)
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
                value_13 = local_t2p_l29661_f8bc13032b_11
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 0
                if value_15:
                    try:
                        value_16 = local_t2p_l29661_f8bc13032b_11
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalObject_4807____1ab82e4ab7(state)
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_e68b10636c = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_e68b10636c(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_e68b10636c"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_e68b10636c, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_e68b10636c:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_e68b10636c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
                _stmt_stack[-1].append(value_1)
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
                value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalObject_4807____1ab82e4ab7(state)
                _stmt_stack[-1].append(value_2)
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6efd0e340d = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_6efd0e340d(state, local_t2p_l29662_98fed6810d_0, local_t2p_l29663_f81d8cbd32_1):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_6efd0e340d"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6efd0e340d, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6efd0e340d:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6efd0e340d = True
    with state._heap.frame(state, (local_t2p_l29662_98fed6810d_0, local_t2p_l29663_f81d8cbd32_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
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
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l29662_98fed6810d_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l29663_f81d8cbd32_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalResolve_5093___347aa3773a(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, local_t2p_l29664_98bc230d8d_0, local_t2p_l29665_cddf16034b_1):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843 = True
    with state._heap.frame(state, (local_t2p_l29664_98bc230d8d_0, local_t2p_l29665_cddf16034b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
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
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l29664_98bc230d8d_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l29665_cddf16034b_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalRead_6666____d0fd4b9ba3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_531520449f = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_531520449f(state, local_t2p_l29666_16c0ee72c0_0, local_t2p_l29667_00ffc9be28_1) -> str:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_531520449f"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_531520449f, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_531520449f:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_531520449f = True
    with state._heap.frame(state, (local_t2p_l29666_16c0ee72c0_0, local_t2p_l29667_00ffc9be28_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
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
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l29666_16c0ee72c0_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l29667_00ffc9be28_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalTypeof_6939____ce7d8d0dc2(state, value_5, value_7)
                return value_8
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b87359f4fa = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_b87359f4fa(state, local_t2p_l29668_c0eaaa7817_0) -> bool:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_b87359f4fa"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b87359f4fa, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b87359f4fa:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b87359f4fa = True
    with state._heap.frame(state, (local_t2p_l29668_c0eaaa7817_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
                _stmt_stack[-1].append(value_2)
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
                value_3 = local_t2p_l29668_c0eaaa7817_0.get()
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalDelete_7223____14a709de66(state, value_4)
                return value_5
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_a2431d7566 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_a2431d7566(state, local_t2p_l29669_8b0397d7b0_0):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_a2431d7566"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_a2431d7566, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_a2431d7566:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_a2431d7566 = True
    with state._heap.frame(state, (local_t2p_l29669_8b0397d7b0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
                _stmt_stack[-1].append(value_2)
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
                value_3 = local_t2p_l29669_8b0397d7b0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalReferenceRead__26173244a7(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_81db197575 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_81db197575(state, local_t2p_l29670_6a23cfe6ed_0, local_t2p_l29671_6ee1b17491_1) -> None:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_81db197575"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_81db197575, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_81db197575:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_81db197575 = True
    with state._heap.frame(state, (local_t2p_l29670_6a23cfe6ed_0, local_t2p_l29671_6ee1b17491_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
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
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l29670_6a23cfe6ed_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l29671_6ee1b17491_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_55c310bf57(state, value_6, value_9)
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

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6a619b391f = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_6a619b391f(state, local_t2p_l29672_aabb6d1d9e_0, local_t2p_l29673_13dbfcbde0_1, local_t2p_l29674_9d5a9b6ae7_2) -> float:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_6a619b391f"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6a619b391f, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6a619b391f:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_6a619b391f = True
    with state._heap.frame(state, (local_t2p_l29672_aabb6d1d9e_0, local_t2p_l29673_13dbfcbde0_1, local_t2p_l29674_9d5a9b6ae7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_electron_main_globals_ts_mainGlob_e798eb3b9f(state)
                _stmt_stack[-1].append(value_4)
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
                value_5 = local_t2p_l29672_aabb6d1d9e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l29673_13dbfcbde0_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l29674_9d5a9b6ae7_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalUpdate_7343____f758a1cdb1(state, value_7, value_9, value_11)
                return value_12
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

_linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe = False
def fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe(state, local_t2p_l29675_b68b8f9544_0, local_t2p_l29676_a33ad52cf3_1, local_t2p_l29677_0c1bcd7756_2, local_t2p_l29678_76619e13f0_3, local_t2p_l29679_8e032e0cd9_4):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe"
    global _linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe, unit_91e9aeb49396, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe:
        from pcc_node_runtime.runtime.units.runtime_source import node_global_timers_5ce92fd58a as unit_91e9aeb49396
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_7c4b9abafe = True
    with state._heap.frame(state, (local_t2p_l29675_b68b8f9544_0, local_t2p_l29676_a33ad52cf3_1, local_t2p_l29677_0c1bcd7756_2, local_t2p_l29678_76619e13f0_3, local_t2p_l29679_8e032e0cd9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l29675_b68b8f9544_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_91e9aeb49396.fn_t2p_rt_node_global_timers_ts_jsNodeGloba_f9bff5dc6f(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l29678_76619e13f0_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l29679_8e032e0cd9_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_9, value_12, value_14)
                _stmt_stack[-1].append(value_15)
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

def fn_t2p_rt_electron_main_globals_ts_wrapperT_a245a4174a(state) -> str:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_wrapperT_a245a4174a"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function(...t){return process.activateUvLoop(),e.apply(this,t)}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_e224ffd27c = False
def fn_t2p_rt_electron_main_globals_ts_setTimeo_e224ffd27c(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_setTimeo_e224ffd27c"
    global _linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_e224ffd27c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_e224ffd27c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_e224ffd27c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_electron_main_globals_ts_setInter_ec5468c7e3 = False
def fn_t2p_rt_electron_main_globals_ts_setInter_ec5468c7e3(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_setInter_ec5468c7e3"
    global _linked_fn_t2p_rt_electron_main_globals_ts_setInter_ec5468c7e3, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_globals_ts_setInter_ec5468c7e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_globals_ts_setInter_ec5468c7e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_electron_main_globals_ts_setImmed_0fe9aad8d7 = False
def fn_t2p_rt_electron_main_globals_ts_setImmed_0fe9aad8d7(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_setImmed_0fe9aad8d7"
    global _linked_fn_t2p_rt_electron_main_globals_ts_setImmed_0fe9aad8d7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_globals_ts_setImmed_0fe9aad8d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_globals_ts_setImmed_0fe9aad8d7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

def fn_t2p_rt_electron_main_globals_ts_t2p_u743_177cd78bcc(state) -> str:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_t2p_u743_177cd78bcc"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_main_globals_ts_wrapperT_a245a4174a(state)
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

def fn_t2p_rt_electron_main_globals_ts_t2p_u743_88ac243dca(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_t2p_u743_88ac243dca"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_main_globals_ts_setTimeo_e224ffd27c(state)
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

def fn_t2p_rt_electron_main_globals_ts_t2p_u743_f76a28b7eb(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_t2p_u743_f76a28b7eb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_main_globals_ts_setInter_ec5468c7e3(state)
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

def fn_t2p_rt_electron_main_globals_ts_t2p_u743_0d3b6e1be8(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_t2p_u743_0d3b6e1be8"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_main_globals_ts_setImmed_0fe9aad8d7(state)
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
