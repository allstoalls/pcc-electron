# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5 = False
def fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, local_t2p_l24057_2ad607ee47_0, local_t2p_l24058_8cd51a14ea_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5"
    global _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5 = True
    with state._heap.frame(state, (local_t2p_l24057_2ad607ee47_0, local_t2p_l24058_8cd51a14ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24057_2ad607ee47_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24058_8cd51a14ea_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                if value_8:
                    value_10 = local_t2p_l24057_2ad607ee47_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._copy_722c8d56560652(value_12, False)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l24058_8cd51a14ea_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell("accelerator")
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_9 = value_21
                else:
                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_22)
                    value_9 = value_22
                _roots.operands[0].append(value_9)
                return value_9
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

def fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, local_t2p_l24066_8e22892762_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197"
    with state._heap.frame(state, (local_t2p_l24066_8e22892762_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24066_8e22892762_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._read_tag_722c8d56560652(value_2, _roots.operands[-1])
                value_4 = value_3 != 4
                if value_4:
                    try:
                        return False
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
            try:
                value_5 = local_t2p_l24066_8e22892762_0.get()
                if value_5.tag != 4:
                    raise PortableFault(1, None)
                value_6 = value_5._read(0)
                value_7 = value_6 == "forcereload"
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l24066_8e22892762_0.get()
                    if value_9.tag != 4:
                        raise PortableFault(1, None)
                    value_10 = value_9._read(0)
                    value_11 = value_10 == "reload"
                    value_8 = value_11
                value_12 = value_8
                if not value_8:
                    value_13 = local_t2p_l24066_8e22892762_0.get()
                    if value_13.tag != 4:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    value_15 = value_14 == "resetzoom"
                    value_12 = value_15
                value_16 = value_12
                if not value_12:
                    value_17 = local_t2p_l24066_8e22892762_0.get()
                    if value_17.tag != 4:
                        raise PortableFault(1, None)
                    value_18 = value_17._read(0)
                    value_19 = value_18 == "toggledevtools"
                    value_16 = value_19
                value_20 = value_16
                if not value_16:
                    value_21 = local_t2p_l24066_8e22892762_0.get()
                    if value_21.tag != 4:
                        raise PortableFault(1, None)
                    value_22 = value_21._read(0)
                    value_23 = value_22 == "zoomin"
                    value_20 = value_23
                value_24 = value_20
                if not value_20:
                    value_25 = local_t2p_l24066_8e22892762_0.get()
                    if value_25.tag != 4:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    value_27 = value_26 == "zoomout"
                    value_24 = value_27
                value_28 = value_24
                if not value_24:
                    value_29 = local_t2p_l24066_8e22892762_0.get()
                    if value_29.tag != 4:
                        raise PortableFault(1, None)
                    value_30 = value_29._read(0)
                    value_31 = value_30 == "togglespellchecker"
                    value_28 = value_31
                return value_28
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae(state, local_t2p_l24255_de10a19f87_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_87_65b1aa1cae = True
    with state._heap.frame(state, (local_t2p_l24255_de10a19f87_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24255_de10a19f87_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("count")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l24256_24d39d5fbe_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24256_24d39d5fbe_8)
                    value_11 = value_10
                _roots.operands[0].append(value_11)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("role")
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _roots.keep(_Vector([value_3], 1))
                        local_t2p_l24263_d49911fc68_4 = _roots.bind(_Cell(value_4))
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
                    value_6 = _roots.keep(local_t2p_l24263_d49911fc68_4)
                    value_7 = value_6
                _roots.operands[0].append(value_7)
                return value_7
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39(state, local_t2p_l24330_729dfc01ab_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39 = True
    with state._heap.frame(state, (local_t2p_l24330_729dfc01ab_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24330_729dfc01ab_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(False)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_4, value_7], 2))
                        local_t2p_l24331_356977bb0b_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24331_356977bb0b_8)
                    value_11 = value_10
                _roots.operands[0].append(value_11)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955(state, local_t2p_l24354_9e46315ff4_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_7c8238a955 = True
    with state._heap.frame(state, (local_t2p_l24354_9e46315ff4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = _Cell("menu")
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = local_t2p_l24354_9e46315ff4_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_4, value_7], 2))
                        local_t2p_l24355_2fb353cc00_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24355_2fb353cc00_8)
                    value_11 = value_10
                _roots.operands[0].append(value_11)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8(state, local_t2p_l24430_cf4279d640_0, local_t2p_l24431_49033b5b56_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8, unit_232313f05355, unit_51fda80c043a, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_0c47f81ac8 = True
    with state._heap.frame(state, (local_t2p_l24430_cf4279d640_0, local_t2p_l24431_49033b5b56_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24430_cf4279d640_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("commandsMap")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_5, value_6, value_8)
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
                value_10 = local_t2p_l24430_cf4279d640_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("groupsMap")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_12, value_13, value_15)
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
                value_17 = local_t2p_l24430_cf4279d640_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("items")
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l24432_2f0e922ee9_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l24432_2f0e922ee9_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_19, value_20, value_27)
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
                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4(state, local_t2p_l24512_59d0990b0f_0, local_t2p_l24513_28d757a6f0_1, local_t2p_l24514_2a7b3140b7_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_d05d4277d4 = True
    with state._heap.frame(state, (local_t2p_l24512_59d0990b0f_0, local_t2p_l24513_28d757a6f0_1, local_t2p_l24514_2a7b3140b7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24512_59d0990b0f_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24514_2a7b3140b7_2.get()
                _stmt_stack[-1].append(value_10)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke("sendActionToFirstResponder", value_9, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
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
            return None
        except _Return as returned:
            return returned.value
