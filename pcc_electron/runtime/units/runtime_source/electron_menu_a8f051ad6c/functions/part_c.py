# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489 = False
def fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489(state, local_t2p_l24059_c12e922726_0, local_t2p_l24060_816d1f8863_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489"
    global _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489 = True
    with state._heap.frame(state, (local_t2p_l24059_c12e922726_0, local_t2p_l24060_816d1f8863_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24059_c12e922726_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24060_816d1f8863_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                if value_8:
                    value_10 = local_t2p_l24059_c12e922726_0.get()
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
                    value_15 = local_t2p_l24060_816d1f8863_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell("label")
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_9 = value_21
                else:
                    value_22 = _Cell("")
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_9 = value_23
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

_linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710 = False
def fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710(state, local_t2p_l24070_ce283d288c_0, local_t2p_l24071_62e600d68c_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710"
    global _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_registerAccelera_31c34a1710 = True
    with state._heap.frame(state, (local_t2p_l24070_ce283d288c_0, local_t2p_l24071_62e600d68c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24070_ce283d288c_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24071_62e600d68c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_10)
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
                value_12 = local_t2p_l24070_ce283d288c_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[10].get() if value_13._addressed & (1 << 10) else value_13._fields[10])
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l24071_62e600d68c_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("registerAccelerator")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = value_23.tag
                value_25 = value_24 == 0
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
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
                value_28 = local_t2p_l24070_ce283d288c_0.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[10].get() if value_29._addressed & (1 << 10) else value_29._fields[10])
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l24071_62e600d68c_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_32, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("registerAccelerator")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470 = False
def fn_t2p_rt_electron_menu_ts_item_9053____e46407f470(state, local_t2p_l24093_f8884ccaac_0, local_t2p_l24094_1ed1fe0b87_1, local_t2p_l24095_dbf1aa7e49_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_item_9053____e46407f470"
    global _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470, unit_0b1c3bff8510, unit_2d0000460530, unit_35b2ab2ca7b5, unit_3d0c4d3b503e, unit_42844f8c6129, unit_51fda80c043a, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_6d494b0c8e2e, unit_7b3fe7ddb961, unit_7d7329cf44ae, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b1f6539e7382, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_9 as unit_35b2ab2ca7b5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_item_9053____e46407f470 = True
    with state._heap.frame(state, (local_t2p_l24093_f8884ccaac_0, local_t2p_l24094_1ed1fe0b87_1, local_t2p_l24095_dbf1aa7e49_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24095_dbf1aa7e49_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l24096_fd51d0c5f9_7 = value_7
                _roots.scopes[-1].append(local_t2p_l24096_fd51d0c5f9_7)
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
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l24096_fd51d0c5f9_7
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_11)
                        value_13 = value_12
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
                    if not value_13:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l24096_fd51d0c5f9_7
                                value_15 = _storage._copy_722c8d56560652(value_14, False)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_16)
                                _stmt_stack[-1].append(value_17)
                                local_t2p_l24097_fd98e6cc11_17 = value_17
                                _roots.scopes[-1].append(local_t2p_l24097_fd98e6cc11_17)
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
                                value_19 = local_t2p_l24094_1ed1fe0b87_1.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _storage._copy_722c8d56560652(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l24097_fd98e6cc11_17
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_24)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_21, value_26)
                                value_28 = not (value_27)
                                if value_28:
                                    _stmt_stack.append([])
                                    try:
                                        value_29 = local_t2p_l24094_1ed1fe0b87_1.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l24097_fd98e6cc11_17
                                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l24095_dbf1aa7e49_2.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = local_t2p_l24097_fd98e6cc11_17
                                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSetKey_354366____02e18f49f1(state, value_31, value_34, value_42)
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
                value_44 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _storage._copy_722c8d56560652(value_44, False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("role")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = value_48.tag
                value_50 = value_49 == 4
                value_51 = value_50
                if not value_50:
                    value_52 = local_t2p_l24094_1ed1fe0b87_1.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell("role")
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStringGlobal_194415____9b129f6bee(state)
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_57, value_59)
                    value_51 = value_60
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _storage._copy_722c8d56560652(value_61, False)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell("role")
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("role")
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("toLowerCase")
                        _stmt_stack[-1].append(value_71)
                        def value_72():
                            def invoke():
                                return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6(state)
                            def clone():
                                return value_72()
                            return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_94_95a41fffc6), (state, ))
                        value_73 = _roots.keep(value_72())
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_70, value_71, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_63, value_64, value_76)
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
                value_78 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _storage._copy_722c8d56560652(value_78, False)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("submenu")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l24098_8dcb953c47_82 = value_82
                _roots.scopes[-1].append(local_t2p_l24098_8dcb953c47_82)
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
                value_84 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _storage._copy_722c8d56560652(value_84, False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("submenu")
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l24098_8dcb953c47_82
                value_89 = _storage._copy_722c8d56560652(value_88, False)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90)
                if value_91:
                    value_93 = local_t2p_l24098_8dcb953c47_82
                    value_94 = _storage._copy_722c8d56560652(value_93, False)
                    _stmt_stack[-1].append(value_94)
                    value_92 = value_94
                else:
                    value_95 = local_t2p_l24093_f8884ccaac_0.get()
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l24094_1ed1fe0b87_1.get()
                    _stmt_stack[-1].append(value_97)
                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                    _stmt_stack[-1].append(value_98)
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = _Cell("role")
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_99, value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc(state, value_96, value_102)
                    _stmt_stack[-1].append(value_103)
                    value_92 = value_103
                value_104 = _Cell(value_92)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_86, value_87, value_104)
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
                value_106 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _storage._copy_722c8d56560652(value_106, False)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("submenu")
                _stmt_stack[-1].append(value_109)
                value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_111)
                value_113 = not (value_112)
                value_114 = value_113
                if value_113:
                    value_115 = local_t2p_l24094_1ed1fe0b87_1.get()
                    _stmt_stack[-1].append(value_115)
                    value_116 = _storage._copy_722c8d56560652(value_115, False)
                    _stmt_stack[-1].append(value_116)
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = _Cell("submenu")
                    _stmt_stack[-1].append(value_118)
                    value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = _Cell("constructor")
                    _stmt_stack[-1].append(value_121)
                    value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_120, value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l24093_f8884ccaac_0.get()
                    _stmt_stack[-1].append(value_124)
                    if value_124 is None:
                        raise PortableFault(1, None)
                    value_125 = value_124.get()
                    _stmt_stack[-1].append(value_125)
                    value_126 = (value_125._fields[1].get() if value_125._addressed & (1 << 1) else value_125._fields[1])
                    _stmt_stack[-1].append(value_126)
                    value_127 = _storage._copy_722c8d56560652(value_126, False)
                    _stmt_stack[-1].append(value_127)
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_123, value_128)
                    value_130 = not (value_129)
                    value_114 = value_130
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = _storage._copy_722c8d56560652(value_131, False)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("submenu")
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l24093_f8884ccaac_0.get()
                        _stmt_stack[-1].append(value_135)
                        if value_135 is None:
                            raise PortableFault(1, None)
                        value_136 = value_135.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = (value_136._fields[1].get() if value_136._addressed & (1 << 1) else value_136._fields[1])
                        _stmt_stack[-1].append(value_137)
                        value_138 = _storage._copy_722c8d56560652(value_137, False)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("buildFromTemplate")
                        _stmt_stack[-1].append(value_140)
                        value_141 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = _storage._copy_722c8d56560652(value_141, False)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        def value_144(capture0):
                            def invoke():
                                return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb(state, capture0)
                            def clone():
                                value_145 = capture0.get()
                                value_146 = _storage._copy_722c8d56560652(value_145, True)
                                value_147 = _Cell(value_146)
                                return value_144(value_147)
                            return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb), (state, capture0,))
                        value_148 = _roots.keep(value_144(value_143))
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_139, value_140, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_133, value_134, value_151)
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
                value_153 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _storage._copy_722c8d56560652(value_153, False)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("type")
                _stmt_stack[-1].append(value_156)
                value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_158)
                value_160 = value_159
                if value_159:
                    value_161 = local_t2p_l24094_1ed1fe0b87_1.get()
                    _stmt_stack[-1].append(value_161)
                    value_162 = _storage._copy_722c8d56560652(value_161, False)
                    _stmt_stack[-1].append(value_162)
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell("submenu")
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_166)
                    value_168 = not (value_167)
                    value_160 = value_168
                if value_160:
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = _storage._copy_722c8d56560652(value_169, False)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell("type")
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell("submenu")
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_171, value_172, value_175)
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
                value_177 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _storage._copy_722c8d56560652(value_177, False)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("type")
                _stmt_stack[-1].append(value_180)
                value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_179, value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell("submenu")
                _stmt_stack[-1].append(value_183)
                value_184 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_182, value_185)
                value_187 = value_186
                if value_186:
                    value_188 = local_t2p_l24094_1ed1fe0b87_1.get()
                    _stmt_stack[-1].append(value_188)
                    value_189 = _storage._copy_722c8d56560652(value_188, False)
                    _stmt_stack[-1].append(value_189)
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = _Cell("submenu")
                    _stmt_stack[-1].append(value_191)
                    value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_193)
                    value_195 = value_194
                    if not value_194:
                        value_196 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_196)
                        value_197 = _storage._copy_722c8d56560652(value_196, False)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("submenu")
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_198, value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell("constructor")
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_201, value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l24093_f8884ccaac_0.get()
                        _stmt_stack[-1].append(value_205)
                        if value_205 is None:
                            raise PortableFault(1, None)
                        value_206 = value_205.get()
                        _stmt_stack[-1].append(value_206)
                        value_207 = (value_206._fields[1].get() if value_206._addressed & (1 << 1) else value_206._fields[1])
                        _stmt_stack[-1].append(value_207)
                        value_208 = _storage._copy_722c8d56560652(value_207, False)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_204, value_209)
                        value_211 = not (value_210)
                        value_195 = value_211
                    value_187 = value_195
                if value_187:
                    _stmt_stack.append([])
                    try:
                        value_212 = _Cell("Invalid submenu")
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, value_212)
                        _stmt_stack[-1].append(value_213)
                        _roots.operands[0].append(value_213)
                        return value_213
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
                value_214 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_214)
                value_215 = _storage._copy_722c8d56560652(value_214, False)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_217)
                value_218 = local_t2p_l24093_f8884ccaac_0.get()
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_220)
                value_221 = _storage._copy_722c8d56560652(value_220, False)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                def value_223(capture0, capture1):
                    def invoke():
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b(state, capture0, capture1)
                    def clone():
                        value_224 = capture0.get()
                        value_225 = _Cell(value_224)
                        value_226 = capture1.get()
                        value_227 = _storage._copy_722c8d56560652(value_226, True)
                        value_228 = _Cell(value_227)
                        return value_223(value_225, value_228)
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b), (state, capture0, capture1,))
                value_229 = _roots.keep(value_223(value_219, value_222))
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_216, value_217, value_230)
                _stmt_stack[-1].append(value_231)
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
                value_232 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_232)
                value_233 = _storage._copy_722c8d56560652(value_232, False)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_235)
                def value_236():
                    def invoke():
                        return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08(state)
                    def clone():
                        return value_236()
                    return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_75f91d5f08), (state, ))
                value_237 = _roots.keep(value_236())
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_234, value_235, value_238)
                _stmt_stack[-1].append(value_239)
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
                value_240 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_240)
                value_241 = _storage._copy_722c8d56560652(value_240, False)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_243)
                value_244 = local_t2p_l24093_f8884ccaac_0.get()
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_246)
                value_247 = _storage._copy_722c8d56560652(value_246, False)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                def value_249(capture0, capture1):
                    def invoke():
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70(state, capture0, capture1)
                    def clone():
                        value_250 = capture0.get()
                        value_251 = _Cell(value_250)
                        value_252 = capture1.get()
                        value_253 = _storage._copy_722c8d56560652(value_252, True)
                        value_254 = _Cell(value_253)
                        return value_249(value_251, value_254)
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70), (state, capture0, capture1,))
                value_255 = _roots.keep(value_249(value_245, value_248))
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_242, value_243, value_256)
                _stmt_stack[-1].append(value_257)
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
                value_258 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_258)
                value_259 = _storage._copy_722c8d56560652(value_258, False)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_261)
                def value_262():
                    def invoke():
                        return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd(state)
                    def clone():
                        return value_262()
                    return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd), (state, ))
                value_263 = _roots.keep(value_262())
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_260, value_261, value_264)
                _stmt_stack[-1].append(value_265)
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
                value_266 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_266)
                value_267 = _storage._copy_722c8d56560652(value_266, False)
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_269)
                def value_270():
                    def invoke():
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da(state)
                    def clone():
                        return value_270()
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da), (state, ))
                value_271 = _roots.keep(value_270())
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_268, value_269, value_272)
                _stmt_stack[-1].append(value_273)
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
                value_274 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_274)
                value_275 = _storage._copy_722c8d56560652(value_274, False)
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l24093_f8884ccaac_0.get()
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_280)
                value_281 = _storage._copy_722c8d56560652(value_280, False)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                def value_283(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4(state, capture0, capture1)
                    def clone():
                        value_284 = capture0.get()
                        value_285 = _Cell(value_284)
                        value_286 = capture1.get()
                        value_287 = _storage._copy_722c8d56560652(value_286, True)
                        value_288 = _Cell(value_287)
                        return value_283(value_285, value_288)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4), (state, capture0, capture1,))
                value_289 = _roots.keep(value_283(value_279, value_282))
                value_290 = _Cell(value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_276, value_277, value_290)
                _stmt_stack[-1].append(value_291)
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
                        value_292 = _Cell("accessibilityLabel")
                        value_293 = _Cell("sublabel")
                        value_294 = _Cell("toolTip")
                        value_295 = _Vector([value_292, value_293, value_294], 3)
                        local_t2p_l24099_6f8e9dfb29_295 = _roots.bind(_Cell(value_295))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_297 = _roots.keep(local_t2p_l24099_6f8e9dfb29_295)
                    value_298 = value_297
                local_t2p_l24100_f87cb95f08_298 = value_298
                _roots.scopes[-1].append(local_t2p_l24100_f87cb95f08_298)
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
                try:
                    local_t2p_l24101_3718ce9af8_299 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_301 = local_t2p_l24101_3718ce9af8_299
                            value_302 = local_t2p_l24100_f87cb95f08_298
                            if value_302 is None:
                                raise PortableFault(1, None)
                            value_303 = value_302.get()
                            value_304 = len(value_303.cells)
                            value_305 = int(value_304) & ((1 << 64) - 1)
                            value_306 = float(value_305)
                            value_307 = value_301 < value_306
                            value_308 = value_307
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_308:
                            break
                        try:
                            try:
                                value_309 = local_t2p_l24100_f87cb95f08_298
                                if value_309 is None:
                                    raise PortableFault(1, None)
                                value_310 = value_309.get()
                                value_311 = local_t2p_l24101_3718ce9af8_299
                                value_312 = value_311
                                if math.isnan(value_312):
                                    value_312 = 0
                                elif math.isinf(value_312):
                                    value_312 = ((1 << 64) - 1) if value_312 > 0 else 0
                                else:
                                    value_312 = int(value_312)
                                value_313 = int(value_312) & ((1 << 64) - 1)
                                if value_313 < 0 or value_313 >= len(value_310.cells):
                                    raise PortableFault(1, None)
                                value_314 = value_310.cells[value_313].get()
                                local_t2p_l24102_86fc4174af_314 = value_314
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_316 = local_t2p_l24094_1ed1fe0b87_1.get()
                                _stmt_stack[-1].append(value_316)
                                value_317 = _storage._copy_722c8d56560652(value_316, False)
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = _Cell("overrideProperty")
                                _stmt_stack[-1].append(value_319)
                                value_320 = local_t2p_l24102_86fc4174af_314
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                def value_322(capture0):
                                    def invoke():
                                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97(state, capture0)
                                    def clone():
                                        value_323 = capture0.get()
                                        value_324 = _Cell(value_323)
                                        return value_322(value_324)
                                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97), (state, capture0,))
                                value_325 = _roots.keep(value_322(value_321))
                                value_326 = _Cell(value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_318, value_319, value_326)
                                _stmt_stack[-1].append(value_327)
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
                                value_328 = local_t2p_l24101_3718ce9af8_299
                                value_329 = value_328 + 1.0
                                local_t2p_l24101_3718ce9af8_299 = value_329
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
            _stmt_stack.append([])
            try:
                value_330 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_330)
                value_331 = _storage._copy_722c8d56560652(value_330, False)
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_333)
                def value_334():
                    def invoke():
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4(state)
                    def clone():
                        return value_334()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4), (state, ))
                value_335 = _roots.keep(value_334())
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_332, value_333, value_336)
                _stmt_stack[-1].append(value_337)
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
                value_338 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_338)
                value_339 = _storage._copy_722c8d56560652(value_338, False)
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_341)
                def value_342():
                    def invoke():
                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1(state)
                    def clone():
                        return value_342()
                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1), (state, ))
                value_343 = _roots.keep(value_342())
                value_344 = _Cell(value_343)
                _stmt_stack[-1].append(value_344)
                value_345 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_340, value_341, value_344)
                _stmt_stack[-1].append(value_345)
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
                value_346 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_346)
                value_347 = _storage._copy_722c8d56560652(value_346, False)
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_349)
                def value_350():
                    def invoke():
                        return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f(state)
                    def clone():
                        return value_350()
                    return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_dd7a377f3f), (state, ))
                value_351 = _roots.keep(value_350())
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_348, value_349, value_352)
                _stmt_stack[-1].append(value_353)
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
                value_354 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_354)
                value_355 = _storage._copy_722c8d56560652(value_354, False)
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_357)
                def value_358():
                    def invoke():
                        return unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd(state)
                    def clone():
                        return value_358()
                    return _Function(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd, invoke, clone, state._function_code(unit_35b2ab2ca7b5.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd), (state, ))
                value_359 = _roots.keep(value_358())
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_356, value_357, value_360)
                _stmt_stack[-1].append(value_361)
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
                value_362 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_362)
                value_363 = _storage._copy_722c8d56560652(value_362, False)
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_365)
                value_366 = local_t2p_l24093_f8884ccaac_0.get()
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_368)
                value_369 = _storage._copy_722c8d56560652(value_368, False)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                def value_371(capture0, capture1):
                    def invoke():
                        return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1(state, capture0, capture1)
                    def clone():
                        value_372 = capture0.get()
                        value_373 = _Cell(value_372)
                        value_374 = capture1.get()
                        value_375 = _storage._copy_722c8d56560652(value_374, True)
                        value_376 = _Cell(value_375)
                        return value_371(value_373, value_376)
                    return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_bab64120c1), (state, capture0, capture1,))
                value_377 = _roots.keep(value_371(value_367, value_370))
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_364, value_365, value_378)
                _stmt_stack[-1].append(value_379)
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
                value_380 = local_t2p_l24095_dbf1aa7e49_2.get()
                _stmt_stack[-1].append(value_380)
                value_381 = _storage._copy_722c8d56560652(value_380, False)
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell("badge")
                _stmt_stack[-1].append(value_383)
                value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_382, value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, value_385)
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
                value_387 = local_t2p_l24095_dbf1aa7e49_2.get()
                _stmt_stack[-1].append(value_387)
                value_388 = _storage._copy_722c8d56560652(value_387, False)
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell("badge")
                _stmt_stack[-1].append(value_390)
                value_391 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_389, value_390)
                _stmt_stack[-1].append(value_391)
                local_t2p_l24103_054bd9fe20_391 = _roots.bind(_Cell(value_391))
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
                value_393 = local_t2p_l24103_054bd9fe20_391.get()
                _stmt_stack[-1].append(value_393)
                value_394 = _storage._copy_722c8d56560652(value_393, False)
                _stmt_stack[-1].append(value_394)
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_395)
                if value_396:
                    _stmt_stack.append([])
                    try:
                        value_397 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_397)
                        local_t2p_l24103_054bd9fe20_391.value = _storage._store_722c8d56560652(local_t2p_l24103_054bd9fe20_391.value, value_397)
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
                value_398 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_398)
                value_399 = _storage._copy_722c8d56560652(value_398, False)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell("badge")
                _stmt_stack[-1].append(value_401)
                with _roots.heap.scope_context:
                    try:
                        value_402 = _Cell("get")
                        value_403 = _Cell("set")
                        value_404 = _Cell("enumerable")
                        value_405 = _Vector([value_402, value_403, value_404], 3)
                        local_t2p_l24104_fba45ee753_405 = _roots.bind(_Cell(value_405))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_407 = _roots.keep(local_t2p_l24104_fba45ee753_405)
                    value_408 = value_407
                value_409 = _Cell(value_408)
                _stmt_stack[-1].append(value_409)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_410 = _Cell("get")
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell(0.0)
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell("()=>t")
                        _stmt_stack[-1].append(value_412)
                        value_413 = _roots.keep(local_t2p_l24103_054bd9fe20_391)
                        value_414 = _Cell(value_413)
                        _stmt_stack[-1].append(value_414)
                        def value_415(capture0):
                            def invoke(argument1, argument2):
                                return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_416 = capture0.get()
                                value_417 = _Cell(value_416)
                                return value_415(value_417)
                            return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816), (state, capture0,))
                        value_418 = _roots.keep(value_415(value_414))
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_410, value_411, value_412, value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell("set")
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(1.0)
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell("e=>{if(validateBadge(e),t=e??void 0,this.menu){const e=this.menu.getIndexOfCommandId(this.commandId);-1!==e&&this.menu.setBadge(e,t??null)}}")
                        _stmt_stack[-1].append(value_424)
                        value_425 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_425)
                        value_426 = _storage._copy_722c8d56560652(value_425, False)
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = _roots.keep(local_t2p_l24103_054bd9fe20_391)
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        def value_430(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_431 = capture0.get()
                                value_432 = _storage._copy_722c8d56560652(value_431, True)
                                value_433 = _Cell(value_432)
                                value_434 = capture1.get()
                                value_435 = _Cell(value_434)
                                return value_430(value_433, value_435)
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073), (state, capture0, capture1,))
                        value_436 = _roots.keep(value_430(value_427, value_429))
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_422, value_423, value_424, value_437)
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell(True)
                        _stmt_stack[-1].append(value_440)
                        value_441 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_440)
                        _stmt_stack[-1].append(value_441)
                        value_442 = _Cell(value_441)
                        _stmt_stack[-1].append(value_442)
                        value_443 = _roots.keep(_Vector([value_421, value_439, value_442], 3))
                        local_t2p_l24105_8109fbcadd_443 = _roots.bind(_Cell(value_443))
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
                    value_445 = _roots.keep(local_t2p_l24105_8109fbcadd_443)
                    value_446 = value_445
                value_447 = _Cell(value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_409, value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = _Cell(value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_400, value_401, value_449)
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
                value_451 = local_t2p_l24093_f8884ccaac_0.get()
                _stmt_stack[-1].append(value_451)
                if value_451 is None:
                    raise PortableFault(1, None)
                value_452 = value_451.get()
                _stmt_stack[-1].append(value_452)
                value_453 = (value_452._fields[2].get() if value_452._addressed & (1 << 2) else value_452._fields[2])
                _stmt_stack[-1].append(value_453)
                value_454 = _storage._copy_722c8d56560652(value_453, False)
                _stmt_stack[-1].append(value_454)
                value_455 = _Cell(value_454)
                _stmt_stack[-1].append(value_455)
                value_456 = _Cell("types")
                _stmt_stack[-1].append(value_456)
                value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_455, value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = _Cell(value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell("includes")
                _stmt_stack[-1].append(value_459)
                value_460 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_460)
                value_461 = _storage._copy_722c8d56560652(value_460, False)
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell(value_461)
                _stmt_stack[-1].append(value_462)
                def value_463(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d(state, capture0)
                    def clone():
                        value_464 = capture0.get()
                        value_465 = _storage._copy_722c8d56560652(value_464, True)
                        value_466 = _Cell(value_465)
                        return value_463(value_466)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d), (state, capture0,))
                value_467 = _roots.keep(value_463(value_462))
                value_468 = _Cell(value_467)
                _stmt_stack[-1].append(value_468)
                value_469 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_458, value_459, value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = _Cell(value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_470)
                value_472 = not (value_471)
                if value_472:
                    _stmt_stack.append([])
                    try:
                        value_473 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_473)
                        value_474 = _storage._copy_722c8d56560652(value_473, False)
                        _stmt_stack[-1].append(value_474)
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        value_476 = _Cell("type")
                        _stmt_stack[-1].append(value_476)
                        value_477 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_475, value_476)
                        _stmt_stack[-1].append(value_477)
                        value_478 = _Cell(value_477)
                        _stmt_stack[-1].append(value_478)
                        value_479 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_478)
                        value_480 = "Unknown menu item type: " + value_479
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, value_481)
                        _stmt_stack[-1].append(value_482)
                        _roots.operands[0].append(value_482)
                        return value_482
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
                value_483 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_483)
                value_484 = _storage._copy_722c8d56560652(value_483, False)
                _stmt_stack[-1].append(value_484)
                value_485 = _Cell(value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell("overrideReadOnlyProperty")
                _stmt_stack[-1].append(value_486)
                value_487 = local_t2p_l24093_f8884ccaac_0.get()
                _stmt_stack[-1].append(value_487)
                value_488 = _Cell(value_487)
                _stmt_stack[-1].append(value_488)
                def value_489(capture0):
                    def invoke():
                        return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18(state, capture0)
                    def clone():
                        value_490 = capture0.get()
                        value_491 = _Cell(value_490)
                        return value_489(value_491)
                    return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_e86163ca18), (state, capture0,))
                value_492 = _roots.keep(value_489(value_488))
                value_493 = _Cell(value_492)
                _stmt_stack[-1].append(value_493)
                value_494 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_485, value_486, value_493)
                _stmt_stack[-1].append(value_494)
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
                value_495 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_495)
                value_496 = _storage._copy_722c8d56560652(value_495, False)
                _stmt_stack[-1].append(value_496)
                value_497 = _Cell(value_496)
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell("userAccelerator")
                _stmt_stack[-1].append(value_498)
                with _roots.heap.scope_context:
                    try:
                        value_499 = _Cell("get")
                        value_500 = _Cell("enumerable")
                        value_501 = _Vector([value_499, value_500], 2)
                        local_t2p_l24106_155619ebfe_501 = _roots.bind(_Cell(value_501))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_503 = _roots.keep(local_t2p_l24106_155619ebfe_501)
                    value_504 = value_503
                value_505 = _Cell(value_504)
                _stmt_stack[-1].append(value_505)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_506 = _Cell("get")
                        _stmt_stack[-1].append(value_506)
                        value_507 = _Cell(0.0)
                        _stmt_stack[-1].append(value_507)
                        value_508 = _Cell("()=>\"darwin\"!==process.platform?null:this.menu?this.menu._getUserAcceleratorAt(this.commandId):null")
                        _stmt_stack[-1].append(value_508)
                        value_509 = local_t2p_l24094_1ed1fe0b87_1.get()
                        _stmt_stack[-1].append(value_509)
                        value_510 = _storage._copy_722c8d56560652(value_509, False)
                        _stmt_stack[-1].append(value_510)
                        value_511 = _Cell(value_510)
                        _stmt_stack[-1].append(value_511)
                        def value_512(capture0):
                            def invoke(argument1, argument2):
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_513 = capture0.get()
                                value_514 = _storage._copy_722c8d56560652(value_513, True)
                                value_515 = _Cell(value_514)
                                return value_512(value_515)
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034), (state, capture0,))
                        value_516 = _roots.keep(value_512(value_511))
                        value_517 = _Cell(value_516)
                        _stmt_stack[-1].append(value_517)
                        value_518 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_506, value_507, value_508, value_517)
                        _stmt_stack[-1].append(value_518)
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        value_520 = _Cell(True)
                        _stmt_stack[-1].append(value_520)
                        value_521 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = _Cell(value_521)
                        _stmt_stack[-1].append(value_522)
                        value_523 = _roots.keep(_Vector([value_519, value_522], 2))
                        local_t2p_l24107_a1c1ec6f36_523 = _roots.bind(_Cell(value_523))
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
                    value_525 = _roots.keep(local_t2p_l24107_a1c1ec6f36_523)
                    value_526 = value_525
                value_527 = _Cell(value_526)
                _stmt_stack[-1].append(value_527)
                value_528 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_505, value_527)
                _stmt_stack[-1].append(value_528)
                value_529 = _Cell(value_528)
                _stmt_stack[-1].append(value_529)
                value_530 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_defineProperty_7_f80d28a552(state, value_497, value_498, value_529)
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
                value_531 = local_t2p_l24095_dbf1aa7e49_2.get()
                _stmt_stack[-1].append(value_531)
                value_532 = _storage._copy_722c8d56560652(value_531, False)
                _stmt_stack[-1].append(value_532)
                value_533 = _Cell(value_532)
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell("click")
                _stmt_stack[-1].append(value_534)
                value_535 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_533, value_534)
                _stmt_stack[-1].append(value_535)
                local_t2p_l24108_b4c72a61ea_535 = value_535
                _roots.scopes[-1].append(local_t2p_l24108_b4c72a61ea_535)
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
                value_537 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_537)
                value_538 = _storage._copy_722c8d56560652(value_537, False)
                _stmt_stack[-1].append(value_538)
                value_539 = _Cell(value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell("click")
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell("")
                _stmt_stack[-1].append(value_541)
                value_542 = _Cell(3.0)
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell("(e,r,s)=>{o.shouldOverrideCheckStatus(this.role)||\"checkbox\"!==this.type&&\"radio\"!==this.type||(this.checked=!this.checked),o.execute(this.role,r,s)||(\"function\"==typeof t?t(this,r,e):\"string\"==typeof this.selector&&\"darwin\"===process.platform&&n.Menu.sendActionToFirstResponder(this.selector))}")
                _stmt_stack[-1].append(value_543)
                value_544 = local_t2p_l24093_f8884ccaac_0.get()
                _stmt_stack[-1].append(value_544)
                value_545 = _Cell(value_544)
                _stmt_stack[-1].append(value_545)
                value_546 = local_t2p_l24094_1ed1fe0b87_1.get()
                _stmt_stack[-1].append(value_546)
                value_547 = _storage._copy_722c8d56560652(value_546, False)
                _stmt_stack[-1].append(value_547)
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = local_t2p_l24108_b4c72a61ea_535
                value_550 = _storage._copy_722c8d56560652(value_549, False)
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(value_550)
                _stmt_stack[-1].append(value_551)
                def value_552(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_553 = capture0.get()
                        value_554 = _Cell(value_553)
                        value_555 = capture1.get()
                        value_556 = _storage._copy_722c8d56560652(value_555, True)
                        value_557 = _Cell(value_556)
                        value_558 = capture2.get()
                        value_559 = _storage._copy_722c8d56560652(value_558, True)
                        value_560 = _Cell(value_559)
                        return value_552(value_554, value_557, value_560)
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005), (state, capture0, capture1, capture2,))
                value_561 = _roots.keep(value_552(value_545, value_548, value_551))
                value_562 = _Cell(value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_541, value_542, value_543, value_562)
                _stmt_stack[-1].append(value_563)
                value_564 = _Cell(value_563)
                _stmt_stack[-1].append(value_564)
                value_565 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_539, value_540, value_564)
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
                value_566 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_566)
                _roots.operands[0].append(value_566)
                return value_566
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

_linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b = False
def fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b(state, local_t2p_l24128_12e90b3f3d_0, local_t2p_l24129_11c398586d_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b"
    global _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b, unit_628c875e6a60, unit_6d494b0c8e2e, unit_73e301235121, unit_76da72ea933b, unit_7b3fe7ddb961, unit_7d7329cf44ae, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6881a8b4aa, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b = True
    with state._heap.frame(state, (local_t2p_l24128_12e90b3f3d_0, local_t2p_l24129_11c398586d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24128_12e90b3f3d_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24129_11c398586d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_6, value_9)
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
                value_11 = local_t2p_l24129_11c398586d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, value_13)
                value_15 = not (value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Invalid template for Menu: Menu template must be an array")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l24129_11c398586d_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("length")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_23)
                local_t2p_l24130_f1eb07ea86_24 = value_24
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l24131_6898b2832d_25 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l24131_6898b2832d_25
                            value_28 = local_t2p_l24130_f1eb07ea86_24
                            value_29 = value_27 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_31 = local_t2p_l24129_11c398586d_1.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _storage._copy_722c8d56560652(value_31, False)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                with _roots.heap.scope_context:
                                    try:
                                        value_34 = local_t2p_l24131_6898b2832d_25
                                        local_t2p_l24132_3013a831fa_34 = value_34
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_36 = local_t2p_l24132_3013a831fa_34
                                    value_37 = value_36 == 0.0
                                    if value_37:
                                        value_38 = "0"
                                    else:
                                        value_39 = local_t2p_l24132_3013a831fa_34
                                        value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                                        value_38 = value_40
                                    value_41 = _roots.keep(value_38)
                                value_42 = "" + value_41
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_33, value_43)
                                if value_44:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_45 = local_t2p_l24129_11c398586d_1.get()
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _storage._copy_722c8d56560652(value_45, False)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = local_t2p_l24131_6898b2832d_25
                                            value_49 = _Cell(value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_47, value_49)
                                            _stmt_stack[-1].append(value_50)
                                            local_t2p_l24133_d5bb1ba896_50 = value_50
                                            _roots.scopes[-1].append(local_t2p_l24133_d5bb1ba896_50)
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
                                        with _roots.heap.statement_context:
                                            value_52 = local_t2p_l24133_d5bb1ba896_50
                                            value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                                            value_54 = value_53 != 7
                                            value_55 = value_54
                                            if not value_54:
                                                value_56 = local_t2p_l24133_d5bb1ba896_50
                                                value_57 = _storage._copy_722c8d56560652(value_56, False)
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_58)
                                                value_60 = value_59 != "object"
                                                value_55 = value_60
                                            value_61 = value_55
                                            if not value_55:
                                                value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell(value_62)
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell("hasOwn")
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = local_t2p_l24133_d5bb1ba896_50
                                                value_66 = _storage._copy_722c8d56560652(value_65, False)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                def value_68(capture0):
                                                    def invoke():
                                                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd(state, capture0)
                                                    def clone():
                                                        value_69 = capture0.get()
                                                        value_70 = _storage._copy_722c8d56560652(value_69, True)
                                                        value_71 = _Cell(value_70)
                                                        return value_68(value_71)
                                                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_d1e22f8dcd), (state, capture0,))
                                                value_72 = _roots.keep(value_68(value_67))
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_63, value_64, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75)
                                                value_77 = not (value_76)
                                                value_78 = value_77
                                                if value_77:
                                                    value_79 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell("hasOwn")
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = local_t2p_l24133_d5bb1ba896_50
                                                    value_83 = _storage._copy_722c8d56560652(value_82, False)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    def value_85(capture0):
                                                        def invoke():
                                                            return unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966(state, capture0)
                                                        def clone():
                                                            value_86 = capture0.get()
                                                            value_87 = _storage._copy_722c8d56560652(value_86, True)
                                                            value_88 = _Cell(value_87)
                                                            return value_85(value_88)
                                                        return _Function(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966, invoke, clone, state._function_code(unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966), (state, capture0,))
                                                    value_89 = _roots.keep(value_85(value_84))
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_80, value_81, value_90)
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92)
                                                    value_94 = not (value_93)
                                                    value_78 = value_94
                                                value_95 = value_78
                                                if value_78:
                                                    value_96 = local_t2p_l24133_d5bb1ba896_50
                                                    value_97 = _storage._copy_722c8d56560652(value_96, False)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = _Cell(value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell("type")
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = _Cell("separator")
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_101, value_104)
                                                    value_106 = not (value_105)
                                                    value_95 = value_106
                                                value_61 = value_95
                                            if value_61:
                                                def value_107():
                                                    nonlocal local_t2p_l24130_f1eb07ea86_24, local_t2p_l24131_6898b2832d_25
                                                    with _roots.heap.statement_context:
                                                        value_108 = _Cell("Invalid template for MenuItem: must have at least one of label, role or type")
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        _roots.operands[0].append(value_109)
                                                        return (value_109,)
                                                _forwarded = value_107()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_110 = local_t2p_l24131_6898b2832d_25
                                value_111 = value_110 + 1.0
                                local_t2p_l24131_6898b2832d_25 = value_111
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l24128_12e90b3f3d_0.get()
                _stmt_stack[-1].append(value_112)
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                _stmt_stack[-1].append(value_113)
                value_114 = (value_113._fields[11].get() if value_113._addressed & (1 << 11) else value_113._fields[11])
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l24128_12e90b3f3d_0.get()
                _stmt_stack[-1].append(value_116)
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                _stmt_stack[-1].append(value_117)
                value_118 = (value_117._fields[11].get() if value_117._addressed & (1 << 11) else value_117._fields[11])
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l24129_11c398586d_1.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _storage._copy_722c8d56560652(value_120, False)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuSort_0fd3a00a7e(state, value_119, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuRemo_df43f959c1(state, value_115, value_124)
                _stmt_stack[-1].append(value_125)
                local_t2p_l24134_bfcffa4cbd_125 = value_125
                _roots.scopes[-1].append(local_t2p_l24134_bfcffa4cbd_125)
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
                value_127 = local_t2p_l24128_12e90b3f3d_0.get()
                _stmt_stack[-1].append(value_127)
                if value_127 is None:
                    raise PortableFault(1, None)
                value_128 = value_127.get()
                _stmt_stack[-1].append(value_128)
                value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                _stmt_stack[-1].append(value_129)
                value_130 = _storage._copy_722c8d56560652(value_129, False)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                with _roots.heap.scope_context:
                    try:
                        value_132 = _Vector([], 0)
                        local_t2p_l24135_d71e47e14d_132 = _roots.bind(_Cell(value_132))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_134 = _roots.keep(local_t2p_l24135_d71e47e14d_132)
                    value_135 = value_134
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_131, value_136)
                _stmt_stack[-1].append(value_137)
                local_t2p_l24136_a1e88ab102_137 = value_137
                _roots.scopes[-1].append(local_t2p_l24136_a1e88ab102_137)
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
                value_139 = local_t2p_l24134_bfcffa4cbd_125
                value_140 = _storage._copy_722c8d56560652(value_139, False)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = local_t2p_l24128_12e90b3f3d_0.get()
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l24136_a1e88ab102_137
                value_145 = _storage._copy_722c8d56560652(value_144, False)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                def value_147(capture0, capture1):
                    def invoke(argument2):
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_148 = capture0.get()
                        value_149 = _Cell(value_148)
                        value_150 = capture1.get()
                        value_151 = _storage._copy_722c8d56560652(value_150, True)
                        value_152 = _Cell(value_151)
                        return value_147(value_149, value_152)
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4), (state, capture0, capture1,))
                value_153 = _roots.keep(value_147(value_143, value_146))
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_141, value_154)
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
                value_156 = local_t2p_l24136_a1e88ab102_137
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _roots.operands[0].append(value_157)
                return value_157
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

_linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b = False
def fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, local_t2p_l24154_379810e23b_0, local_t2p_l24155_38a790621e_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b"
    global _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b, unit_628c875e6a60, unit_7d7329cf44ae, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b = True
    with state._heap.frame(state, (local_t2p_l24154_379810e23b_0, local_t2p_l24155_38a790621e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24154_379810e23b_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: Electron Menu owner has retired")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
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
                value_9 = local_t2p_l24154_379810e23b_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[4].get() if value_10._addressed & (1 << 4) else value_10._fields[4])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l24155_38a790621e_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_16 = value_13.invoke(value_15)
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
                value_17 = local_t2p_l24155_38a790621e_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._read_tag_722c8d56560652(value_17, _roots.operands[-1])
                value_19 = value_18 == 7
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l24154_379810e23b_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l24155_38a790621e_1.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23.tag != 7:
                            raise PortableFault(1, None)
                        value_24 = value_23._read(0)
                        _stmt_stack[-1].append(value_24)
                        if not isinstance(value_22, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_22.check(state._heap, value_24, 1, "t2p: invalid weak-table handle")
                        value_22.set_entry(value_24, True)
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
                value_25 = local_t2p_l24155_38a790621e_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("_init")
                _stmt_stack[-1].append(value_28)
                def value_29():
                    def invoke():
                        return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589(state)
                    def clone():
                        return value_29()
                    return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589), (state, ))
                value_30 = _roots.keep(value_29())
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_27, value_28, value_31)
                _stmt_stack[-1].append(value_32)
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
                value_33 = local_t2p_l24155_38a790621e_1.get()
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643, unit_628c875e6a60, unit_6d494b0c8e2e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(1.0)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell("e=>null!=e")
                        _stmt_stack[-1].append(value_3)
                        def value_4():
                            def invoke(argument0, argument1):
                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_4()
                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634), (state, ))
                        value_5 = _roots.keep(value_4())
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_1, value_2, value_3, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_8], 1))
                        local_t2p_l24240_34eb15c5e3_9 = _roots.bind(_Cell(value_9))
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
                    value_11 = _roots.keep(local_t2p_l24240_34eb15c5e3_9)
                    value_12 = value_11
                _roots.operands[0].append(value_12)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14(state, local_t2p_l24253_d8fc1e701c_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_82_489232bc14"
    with state._heap.frame(state, (local_t2p_l24253_d8fc1e701c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24253_d8fc1e701c_0.get()
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        value_5 = _Cell(value_4)
                        value_6 = _Vector([value_5], 1)
                        local_t2p_l24254_d53d4de77f_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l24254_d53d4de77f_6)
                    value_9 = value_8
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4(state, local_t2p_l24269_bbfea403ba_0, local_t2p_l24270_a21468f8d8_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_0923fb55e4 = True
    with state._heap.frame(state, (local_t2p_l24269_bbfea403ba_0, local_t2p_l24270_a21468f8d8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("label")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24269_bbfea403ba_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l24270_a21468f8d8_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("role")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = fn_t2p_rt_electron_menu_ts_defaultLabel_442_dd41c91489(state, value_7, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_5, value_15], 2))
                        local_t2p_l24271_8640450f45_16 = _roots.bind(_Cell(value_16))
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
                    value_18 = _roots.keep(local_t2p_l24271_8640450f45_16)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786(state, local_t2p_l24284_1d24a07cc7_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786 = True
    with state._heap.frame(state, (local_t2p_l24284_1d24a07cc7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24284_1d24a07cc7_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("commandId")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l24285_fea362e9bc_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24285_fea362e9bc_8)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d(state, local_t2p_l24295_985689532c_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_ef37220a4d = True
    with state._heap.frame(state, (local_t2p_l24295_985689532c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24295_985689532c_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("type")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l24296_301ddc2451_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24296_301ddc2451_8)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a(state, local_t2p_l24337_f9d1bf3a8b_0, local_t2p_l24338_104613e909_1, local_t2p_l24339_4ddaffc52e_2, local_t2p_l24340_a509f9bd9b_3, local_t2p_l24341_5e4e383017_4):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a, unit_3d0c4d3b503e, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_76da72ea933b, unit_a3f5c78ce292, unit_bc6881a8b4aa, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_1a2804b75a = True
    with state._heap.frame(state, (local_t2p_l24337_f9d1bf3a8b_0, local_t2p_l24338_104613e909_1, local_t2p_l24339_4ddaffc52e_2, local_t2p_l24340_a509f9bd9b_3, local_t2p_l24341_5e4e383017_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24338_104613e909_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("groupsMap")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24339_4ddaffc52e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("groupId")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l24337_f9d1bf3a8b_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l24339_4ddaffc52e_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1):
                    def invoke(argument2):
                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, True)
                        value_30 = _Cell(value_29)
                        return value_25(value_27, value_30)
                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73), (state, capture0, capture1,))
                value_31 = _roots.keep(value_25(value_21, value_24))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_19, value_32)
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
                value_34 = local_t2p_l24337_f9d1bf3a8b_0.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[8].get() if value_35._addressed & (1 << 8) else value_35._fields[8])
                _stmt_stack[-1].append(value_36)
                value_37 = _storage._copy_722c8d56560652(value_36, False)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("set")
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l24339_4ddaffc52e_2.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _storage._copy_722c8d56560652(value_40, False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0):
                    def invoke():
                        return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705(state, capture0)
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_722c8d56560652(value_44, True)
                        value_46 = _Cell(value_45)
                        return value_43(value_46)
                    return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_f6032b1705), (state, capture0,))
                value_47 = _roots.keep(value_43(value_42))
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_38, value_39, value_48)
                _stmt_stack[-1].append(value_49)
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
                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a(state, local_t2p_l24456_a1a9ae8033_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a = True
    with state._heap.frame(state, (local_t2p_l24456_a1a9ae8033_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24456_a1a9ae8033_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("groupsMap")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l24457_2527da1a88_8 = _roots.bind(_Cell(value_8))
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
                    value_10 = _roots.keep(local_t2p_l24457_2527da1a88_8)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79(state, local_t2p_l24480_e80efbf192_0, local_t2p_l24481_cd80f92025_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79, unit_51fda80c043a, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_316a344f79 = True
    with state._heap.frame(state, (local_t2p_l24480_e80efbf192_0, local_t2p_l24481_cd80f92025_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24480_e80efbf192_0.get()
                        _stmt_stack[-1].append(value_3)
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l24481_cd80f92025_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(0.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_12 = value_7.invoke(value_11)
                        if value_12:
                            value_14 = local_t2p_l24481_cd80f92025_1.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(0.0)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("id")
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_13 = value_20
                        else:
                            value_21 = -(1.0)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_22)
                            _stmt_stack[-1].append(value_23)
                            value_13 = value_23
                        value_24 = _Cell(value_13)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l24482_21b3e6c9f2_25 = _roots.bind(_Cell(value_25))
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
                    value_27 = _roots.keep(local_t2p_l24482_21b3e6c9f2_25)
                    value_28 = value_27
                _roots.operands[0].append(value_28)
                return value_28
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_ca5ec70240"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24518_4f896a1858_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24518_4f896a1858_1)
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
