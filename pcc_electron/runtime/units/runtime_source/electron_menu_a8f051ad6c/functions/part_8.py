# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a = False
def fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, local_t2p_l24049_f3037747dd_0, local_t2p_l24050_f0d84947dc_1, local_t2p_l24051_1befe47948_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a"
    global _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a, unit_014c0c98be34, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2a8bed8a9b9
    if not _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a:
        from pcc_electron.runtime.units.runtime_source import electron_menu_metadata_11315281d0 as unit_014c0c98be34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a = True
    with state._heap.frame(state, (local_t2p_l24049_f3037747dd_0, local_t2p_l24050_f0d84947dc_1, local_t2p_l24051_1befe47948_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c(state)
                _stmt_stack[-1].append(value_4)
                local_t2p_l24052_9119d3707c_4 = value_4
                _roots.scopes[-1].append(local_t2p_l24052_9119d3707c_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l24053_2c1696f3e5_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l24053_2c1696f3e5_5
                            value_8 = local_t2p_l24052_9119d3707c_4
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l24052_9119d3707c_4
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = local_t2p_l24053_2c1696f3e5_5
                                    value_18 = value_17
                                    if math.isnan(value_18):
                                        value_18 = 0
                                    elif math.isinf(value_18):
                                        value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                    else:
                                        value_18 = int(value_18)
                                    value_19 = int(value_18) & ((1 << 64) - 1)
                                    if value_19 < 0 or value_19 >= len(value_16.cells):
                                        raise PortableFault(1, None)
                                    value_20 = value_16.cells[value_19].get()
                                    local_t2p_l24054_0daa4d347c_20 = _roots.bind(_Cell(value_20))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l24054_0daa4d347c_20.get()
                                    _stmt_stack[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = local_t2p_l24050_f0d84947dc_1.get()
                                    value_26 = value_24 == value_25
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l24053_2c1696f3e5_5
                                            with _roots.heap.statement_context:
                                                value_28 = local_t2p_l24054_0daa4d347c_20.get()
                                                _stmt_stack[-1].append(value_28)
                                                if value_28 is None:
                                                    raise PortableFault(1, None)
                                                value_29 = value_28.get()
                                                _stmt_stack[-1].append(value_29)
                                                value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                                                value_31 = _Cell(value_30)
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = local_t2p_l24054_0daa4d347c_20.get()
                                                _stmt_stack[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                                                value_35 = _Cell(value_34)
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = local_t2p_l24054_0daa4d347c_20.get()
                                                _stmt_stack[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                                                value_39 = _Cell(value_38)
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = local_t2p_l24054_0daa4d347c_20.get()
                                                _stmt_stack[-1].append(value_40)
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = (value_41._fields[7].get() if value_41._addressed & (1 << 7) else value_41._fields[7])
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell(True)
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = local_t2p_l24049_f3037747dd_0.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = local_t2p_l24051_1befe47948_2.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                def value_49(capture0, capture1):
                                                    def invoke(argument2, argument3, argument4, argument5):
                                                        return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                    def clone():
                                                        value_50 = capture0.get()
                                                        value_51 = _Cell(value_50)
                                                        value_52 = capture1.get()
                                                        value_53 = value_52.clone() if value_52 is not None else None
                                                        value_54 = _Cell(value_53)
                                                        return value_49(value_51, value_54)
                                                    return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_37_9a30c7d9d5), (state, capture0, capture1,))
                                                value_55 = _roots.keep(value_49(value_46, value_48))
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_31, value_35, value_39, value_43, value_44, value_56)
                                                _stmt_stack[-1].append(value_57)
                                                raise _Return(value_57)
                                        value_27()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_58 = local_t2p_l24053_2c1696f3e5_5
                                value_59 = value_58 + 1.0
                                local_t2p_l24053_2c1696f3e5_5 = value_59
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
                value_60 = local_t2p_l24050_f0d84947dc_1.get()
                value_61 = "t2p: missing original Menu callable metadata: " + value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_62)
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119 = False
def fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, local_t2p_l24061_dab33957c8_0, local_t2p_l24062_25c41d247d_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119"
    global _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_6d494b0c8e2e, unit_a3f5c78ce292, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119 = True
    with state._heap.frame(state, (local_t2p_l24061_dab33957c8_0, local_t2p_l24062_25c41d247d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24061_dab33957c8_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24062_25c41d247d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                value_9 = value_8
                if value_8:
                    value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell("hasOwn")
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l24061_dab33957c8_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l24062_25c41d247d_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    def value_18(capture0, capture1):
                        def invoke():
                            return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788(state, capture0, capture1)
                        def clone():
                            value_19 = capture0.get()
                            value_20 = _Cell(value_19)
                            value_21 = capture1.get()
                            value_22 = _storage._copy_722c8d56560652(value_21, True)
                            value_23 = _Cell(value_22)
                            return value_18(value_20, value_23)
                        return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788), (state, capture0, capture1,))
                    value_24 = _roots.keep(value_18(value_14, value_17))
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_11, value_12, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27)
                    value_9 = value_28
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70(state, local_t2p_l24264_197fd5f45c_0, local_t2p_l24265_1c49ad9f57_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70, unit_42844f8c6129, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70 = True
    with state._heap.frame(state, (local_t2p_l24264_197fd5f45c_0, local_t2p_l24265_1c49ad9f57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("accelerator")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24264_197fd5f45c_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l24265_1c49ad9f57_1.get()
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
                        value_14 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, value_7, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_5, value_15], 2))
                        local_t2p_l24266_7ef4608e16_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l24266_7ef4608e16_16)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("visible")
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
                        local_t2p_l24275_4775822c3b_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l24275_4775822c3b_7)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816(state, local_t2p_l24281_b4a8eb5ef5_0, local_t2p_l24282_7894929713_1, local_t2p_l24283_76405c6de9_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l24281_b4a8eb5ef5_0.get()
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = _storage._copy_722c8d56560652(value_5, False)
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l24281_b4a8eb5ef5_0, local_t2p_l24282_7894929713_1, local_t2p_l24283_76405c6de9_2, _leaf_result))

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8(state, local_t2p_l24299_82a1b1a95c_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8 = True
    with state._heap.frame(state, (local_t2p_l24299_82a1b1a95c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24299_82a1b1a95c_0.get()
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
                        local_t2p_l24300_55fcfd24d1_8 = _roots.bind(_Cell(value_8))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l24300_55fcfd24d1_8)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256(state, local_t2p_l24348_3c48377e6b_0, local_t2p_l24349_52f99209ee_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256 = True
    with state._heap.frame(state, (local_t2p_l24348_3c48377e6b_0, local_t2p_l24349_52f99209ee_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24348_3c48377e6b_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24349_52f99209ee_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("commandId")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l24349_52f99209ee_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("label")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_5, value_11, value_17], 3))
                        local_t2p_l24350_49c6d3dfb0_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l24350_49c6d3dfb0_18)
                    value_21 = value_20
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6(state, local_t2p_l24403_de3e000297_0, local_t2p_l24404_abadbb38a8_1, local_t2p_l24405_842288acb4_2, local_t2p_l24406_4b185fe4a6_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6 = True
    with state._heap.frame(state, (local_t2p_l24403_de3e000297_0, local_t2p_l24404_abadbb38a8_1, local_t2p_l24405_842288acb4_2, local_t2p_l24406_4b185fe4a6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24403_de3e000297_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24404_abadbb38a8_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_11)
                _stmt_stack[-1].append(value_12)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_13 = value_9.invoke(value_12)
                _stmt_stack[-1].append(value_13)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9(state, local_t2p_l24410_ed9bb8686a_0, local_t2p_l24411_c69005376d_1, local_t2p_l24412_f157018a40_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9 = True
    with state._heap.frame(state, (local_t2p_l24410_ed9bb8686a_0, local_t2p_l24411_c69005376d_1, local_t2p_l24412_f157018a40_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24410_ed9bb8686a_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24411_c69005376d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, value_5, value_8)
                _stmt_stack[-1].append(value_9)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0(state, local_t2p_l24416_b02a8169a6_0, local_t2p_l24417_cb6fe30e16_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0, unit_51fda80c043a, unit_63d147cc25ef, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0 = True
    with state._heap.frame(state, (local_t2p_l24416_b02a8169a6_0, local_t2p_l24417_cb6fe30e16_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24416_b02a8169a6_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24417_cb6fe30e16_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24417_cb6fe30e16_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(1.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff(state, value_5, value_10, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a(state, local_t2p_l24447_24ccea421c_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a"
    with state._heap.frame(state, (local_t2p_l24447_24ccea421c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24447_24ccea421c_0.get()
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l24448_fc52d1c6f6_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l24448_fc52d1c6f6_5)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc(state, local_t2p_l24468_411c380268_0, local_t2p_l24469_dd81c7500a_1, local_t2p_l24470_b497d68077_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc, unit_2d0000460530, unit_628c875e6a60, unit_bc6881a8b4aa, unit_c88a2e835aed, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc = True
    with state._heap.frame(state, (local_t2p_l24468_411c380268_0, local_t2p_l24469_dd81c7500a_1, local_t2p_l24470_b497d68077_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("keys")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24469_dd81c7500a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0):
                    def invoke():
                        return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a(state, capture0)
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_722c8d56560652(value_11, True)
                        value_13 = _Cell(value_12)
                        return value_10(value_13)
                    return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a), (state, capture0,))
                value_14 = _roots.keep(value_10(value_9))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l24468_411c380268_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l24469_dd81c7500a_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1):
                    def invoke(argument2):
                        return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _storage._copy_722c8d56560652(value_26, True)
                        value_28 = _Cell(value_27)
                        return value_23(value_25, value_28)
                    return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979), (state, capture0, capture1,))
                value_29 = _roots.keep(value_23(value_19, value_22))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_17, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27(state, local_t2p_l24477_667f6ee0e2_0, local_t2p_l24478_3200a904d9_1, local_t2p_l24479_944a5c68a6_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27, unit_51fda80c043a, unit_7d7329cf44ae
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27 = True
    with state._heap.frame(state, (local_t2p_l24477_667f6ee0e2_0, local_t2p_l24478_3200a904d9_1, local_t2p_l24479_944a5c68a6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24477_667f6ee0e2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24478_3200a904d9_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24479_944a5c68a6_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42(state, value_5, value_8, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a(state, local_t2p_l24509_b42ed1e306_0, local_t2p_l24510_6e098e3f78_1, local_t2p_l24511_f577a195dc_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a, unit_51fda80c043a, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a = True
    with state._heap.frame(state, (local_t2p_l24509_b42ed1e306_0, local_t2p_l24510_6e098e3f78_1, local_t2p_l24511_f577a195dc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24509_b42ed1e306_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24511_f577a195dc_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b(state, value_5, value_10)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24517_ba9c783f6e_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24517_ba9c783f6e_1)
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
