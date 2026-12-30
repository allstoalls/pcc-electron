# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf(state, local_t2p_l24211_7d0d3d27d4_0, local_t2p_l24212_9f319adc21_1, local_t2p_l24213_b967dad8b3_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf = True
    with state._heap.frame(state, (local_t2p_l24211_7d0d3d27d4_0, local_t2p_l24212_9f319adc21_1, local_t2p_l24213_b967dad8b3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97(state, local_t2p_l24272_d43718621c_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_a430f96d97 = True
    with state._heap.frame(state, (local_t2p_l24272_d43718621c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24272_d43718621c_0.get()
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_5, value_8], 2))
                        local_t2p_l24273_adfb71f389_9 = _roots.bind(_Cell(value_9))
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
                    value_11 = _roots.keep(local_t2p_l24273_adfb71f389_9)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_32f022f8f4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("enabled")
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(True)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l24274_bd1c96b19c_7 = _roots.bind(_Cell(value_7))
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
                    value_9 = _roots.keep(local_t2p_l24274_bd1c96b19c_7)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005(state, local_t2p_l24306_b3fba4ee10_0, local_t2p_l24307_92d7cdf526_1, local_t2p_l24308_7e1e88f795_2, local_t2p_l24309_4733312326_3, local_t2p_l24310_65789d03b6_4):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005, unit_51fda80c043a, unit_628c875e6a60, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b1f6539e7382, unit_c5fed1039dd5, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_003b5c1005 = True
    with state._heap.frame(state, (local_t2p_l24306_b3fba4ee10_0, local_t2p_l24307_92d7cdf526_1, local_t2p_l24308_7e1e88f795_2, local_t2p_l24309_4733312326_3, local_t2p_l24310_65789d03b6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24306_b3fba4ee10_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24307_92d7cdf526_1.get()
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
                value_14 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_7, value_13)
                value_15 = not (value_14)
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l24307_92d7cdf526_1.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _storage._copy_722c8d56560652(value_17, False)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell("type")
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell("checkbox")
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_22, value_25)
                    value_27 = value_26
                    if not value_26:
                        value_28 = local_t2p_l24307_92d7cdf526_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("type")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("radio")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_33, value_36)
                        value_27 = value_37
                    value_16 = value_27
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l24307_92d7cdf526_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("checked")
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l24307_92d7cdf526_1.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("checked")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47)
                        value_49 = not (value_48)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_40, value_41, value_52)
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
                value_54 = local_t2p_l24307_92d7cdf526_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("role")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l24311_15386d2385_58 = value_58
                _roots.scopes[-1].append(local_t2p_l24311_15386d2385_58)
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
                value_60 = local_t2p_l24306_b3fba4ee10_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l24311_15386d2385_58
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l24310_65789d03b6_4.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(1.0)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l24310_65789d03b6_4.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(2.0)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9(state, value_61, value_64, value_69, value_74)
                value_76 = not (value_75)
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l24308_7e1e88f795_2.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_79)
                        value_81 = value_80 == "function"
                        if value_81:
                            _stmt_stack.append([])
                            try:
                                value_82 = local_t2p_l24308_7e1e88f795_2.get()
                                _stmt_stack[-1].append(value_82)
                                value_83 = _storage._copy_722c8d56560652(value_82, False)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_87 = local_t2p_l24307_92d7cdf526_1.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l24310_65789d03b6_4.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_91, value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l24310_65789d03b6_4.get()
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_96, value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(value_98)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _roots.keep(_Vector([value_89, value_94, value_99], 3))
                                        local_t2p_l24312_4cc8e25512_100 = _roots.bind(_Cell(value_100))
                                    value_102 = _roots.keep(local_t2p_l24312_4cc8e25512_100)
                                    value_103 = value_102
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_84, value_86, value_104)
                                _stmt_stack[-1].append(value_105)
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
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l24307_92d7cdf526_1.get()
                                _stmt_stack[-1].append(value_106)
                                value_107 = _storage._copy_722c8d56560652(value_106, False)
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("selector")
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = value_110.tag
                                value_112 = value_111 == 4
                                if value_112:
                                    with _roots.heap.statement_context:
                                        value_113 = local_t2p_l24306_b3fba4ee10_0.get()
                                        _stmt_stack[-1].append(value_113)
                                        if value_113 is None:
                                            raise PortableFault(1, None)
                                        value_114 = value_113.get()
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = (value_114._fields[1].get() if value_114._addressed & (1 << 1) else value_114._fields[1])
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _storage._copy_722c8d56560652(value_115, False)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell("sendActionToFirstResponder")
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = local_t2p_l24307_92d7cdf526_1.get()
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _storage._copy_722c8d56560652(value_119, False)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        def value_122(capture0):
                                            def invoke():
                                                return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f(state, capture0)
                                            def clone():
                                                value_123 = capture0.get()
                                                value_124 = _storage._copy_722c8d56560652(value_123, True)
                                                value_125 = _Cell(value_124)
                                                return value_122(value_125)
                                            return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f), (state, capture0,))
                                        value_126 = _roots.keep(value_122(value_121))
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_117, value_118, value_127)
                                        _stmt_stack[-1].append(value_128)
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
                value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_129)
                _roots.operands[0].append(value_129)
                return value_129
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_aeeae06846"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24313_bd520f1b13_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24313_bd520f1b13_1)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020(state, local_t2p_l24385_ce952468c6_0, local_t2p_l24386_7745592832_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020 = True
    with state._heap.frame(state, (local_t2p_l24385_ce952468c6_0, local_t2p_l24386_7745592832_1,)) as _roots:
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea(state, local_t2p_l24418_940a2118d7_0, local_t2p_l24419_4cefbba6a6_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea, unit_51fda80c043a, unit_7d7329cf44ae, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_acb42317ea = True
    with state._heap.frame(state, (local_t2p_l24418_940a2118d7_0, local_t2p_l24419_4cefbba6a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24418_940a2118d7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24419_4cefbba6a6_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24419_4cefbba6a6_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(1.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd(state, value_5, value_10, value_15)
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
                value_17 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7(state, local_t2p_l24449_32ff4e70ed_0, local_t2p_l24450_009f30f1e8_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_628c875e6a60, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b1f6539e7382, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b9c4e15db7 = True
    with state._heap.frame(state, (local_t2p_l24449_32ff4e70ed_0, local_t2p_l24450_009f30f1e8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24449_32ff4e70ed_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("items")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l24451_abb1cbecf6_7 = value_7
                _roots.scopes[-1].append(local_t2p_l24451_abb1cbecf6_7)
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
                value_9 = local_t2p_l24450_009f30f1e8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l24452_08ec20d23d_12 = _roots.bind(_Cell(value_12))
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
                value_14 = local_t2p_l24451_abb1cbecf6_7
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("find")
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l24452_08ec20d23d_12.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0):
                    def invoke():
                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160(state, capture0)
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_722c8d56560652(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_21(value_24)
                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160), (state, capture0,))
                value_25 = _roots.keep(value_21(value_20))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_16, value_17, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l24453_64e2488244_27 = _roots.bind(_Cell(value_27))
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
                value_29 = local_t2p_l24453_64e2488244_27.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31)
                value_33 = not (value_32)
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l24453_64e2488244_27.value = _storage._store_722c8d56560652(local_t2p_l24453_64e2488244_27.value, value_34)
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l24454_6f35f7f5f5_34 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l24453_64e2488244_27.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _storage._copy_722c8d56560652(value_36, False)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38)
                            value_40 = not (value_39)
                            value_41 = value_40
                            if value_40:
                                value_42 = local_t2p_l24454_6f35f7f5f5_34
                                value_43 = local_t2p_l24451_abb1cbecf6_7
                                value_44 = _storage._copy_722c8d56560652(value_43, False)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("length")
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_48)
                                value_50 = value_42 < value_49
                                value_41 = value_50
                            value_51 = value_41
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
                        if not value_51:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l24451_abb1cbecf6_7
                                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l24454_6f35f7f5f5_34
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_54, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell("submenu")
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l24455_e75b7a1e0b_60 = _roots.bind(_Cell(value_60))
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
                                    value_62 = local_t2p_l24455_e75b7a1e0b_60.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64)
                                    if value_65:
                                        def value_66():
                                            nonlocal local_t2p_l24454_6f35f7f5f5_34
                                            with _roots.heap.statement_context:
                                                value_67 = local_t2p_l24455_e75b7a1e0b_60.get()
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _storage._copy_722c8d56560652(value_67, False)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = _Cell(value_68)
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _Cell("getMenuItemById")
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = local_t2p_l24452_08ec20d23d_12.get()
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _storage._copy_722c8d56560652(value_71, False)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                def value_74(capture0):
                                                    def invoke():
                                                        return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a(state, capture0)
                                                    def clone():
                                                        value_75 = capture0.get()
                                                        value_76 = _storage._copy_722c8d56560652(value_75, True)
                                                        value_77 = _Cell(value_76)
                                                        return value_74(value_77)
                                                    return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a), (state, capture0,))
                                                value_78 = _roots.keep(value_74(value_73))
                                                value_79 = _Cell(value_78)
                                                _stmt_stack[-1].append(value_79)
                                                value_80 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_69, value_70, value_79)
                                                _stmt_stack[-1].append(value_80)
                                                local_t2p_l24453_64e2488244_27.value = _storage._store_722c8d56560652(local_t2p_l24453_64e2488244_27.value, value_80)
                                        value_66()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_81 = local_t2p_l24454_6f35f7f5f5_34
                                value_82 = value_81 + 1.0
                                local_t2p_l24454_6f35f7f5f5_34 = value_82
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_83 = local_t2p_l24453_64e2488244_27.get()
                value_84 = _storage._copy_722c8d56560652(value_83, False)
                _roots.operands[0].append(value_84)
                return value_84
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64(state, local_t2p_l24471_29cb2b8094_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64"
    with state._heap.frame(state, (local_t2p_l24471_29cb2b8094_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24471_29cb2b8094_0.get()
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l24472_23fa510394_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l24472_23fa510394_5)
                    value_8 = value_7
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4(state, local_t2p_l24474_d6ce14f346_0) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4, unit_0b1c3bff8510, unit_628c875e6a60, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4 = True
    with state._heap.frame(state, (local_t2p_l24474_d6ce14f346_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24474_d6ce14f346_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("submenu")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l24474_d6ce14f346_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("submenu")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("_callMenuWillShow")
                        _stmt_stack[-1].append(value_15)
                        def value_16():
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5(state)
                            def clone():
                                return value_16()
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_02c0c775d5), (state, ))
                        value_17 = _roots.keep(value_16())
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_14, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35(state, local_t2p_l24499_697297d324_0, local_t2p_l24500_f354fb8f72_1, local_t2p_l24501_019c608293_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_cf58413d35"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l24499_697297d324_0.get()
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = (value_5._fields[5].get() if value_5._addressed & (1 << 5) else value_5._fields[5])
            value_7 = _storage._copy_722c8d56560652(value_6, False)
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l24499_697297d324_0, local_t2p_l24500_f354fb8f72_1, local_t2p_l24501_019c608293_2, _leaf_result))

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c40188d1ff"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24515_039c781689_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24515_039c781689_1)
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
