# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450 = False
def fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, local_t2p_l24040_5b40f5e23c_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_array_2987____0a46696450"
    global _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450, unit_628c875e6a60, unit_a3f5c78ce292, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450 = True
    with state._heap.frame(state, (local_t2p_l24040_5b40f5e23c_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayGlobal_366560____c5d54e48d2(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("isArray")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24040_5b40f5e23c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198(state, capture0)
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _storage._copy_722c8d56560652(value_9, True)
                        value_11 = _Cell(value_10)
                        return value_8(value_11)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198), (state, capture0,))
                value_12 = _roots.keep(value_8(value_7))
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_3, value_4, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd = False
def fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd(state, local_t2p_l24086_2dbf5ba583_0, local_t2p_l24087_e2f9191fc8_1, local_t2p_l24088_1bc0538f9e_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd"
    global _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd, unit_48c1dcfe8c6f, unit_628c875e6a60, unit_c2a8bed8a9b9, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd = True
    with state._heap.frame(state, (local_t2p_l24086_2dbf5ba583_0, local_t2p_l24087_e2f9191fc8_1, local_t2p_l24088_1bc0538f9e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24086_2dbf5ba583_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24087_e2f9191fc8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24088_1bc0538f9e_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke():
                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea(state, capture0, capture1)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_722c8d56560652(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _storage._copy_722c8d56560652(value_18, True)
                        value_20 = _Cell(value_19)
                        return value_14(value_17, value_20)
                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea), (state, capture0, capture1,))
                value_21 = _roots.keep(value_14(value_10, value_13))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_6, value_7, value_22)
                _stmt_stack[-1].append(value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsObjectGlobal_364103____d31ed8119b(state)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l24086_2dbf5ba583_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l24087_e2f9191fc8_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1):
                    def invoke():
                        return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02(state, capture0, capture1)
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        return value_33(value_36, value_39)
                    return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02), (state, capture0, capture1,))
                value_40 = _roots.keep(value_33(value_29, value_32))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_25, value_26, value_41)
                _stmt_stack[-1].append(value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42 = False
def fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42(state, local_t2p_l24137_a29829d20f_0, local_t2p_l24138_a90a66ef72_1, local_t2p_l24139_febe16a968_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42"
    global _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42, unit_232313f05355, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_6d494b0c8e2e, unit_76da72ea933b, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42 = True
    with state._heap.frame(state, (local_t2p_l24137_a29829d20f_0, local_t2p_l24138_a90a66ef72_1, local_t2p_l24139_febe16a968_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 == 0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l24139_febe16a968_2.value = _storage._store_722c8d56560652(local_t2p_l24139_febe16a968_2.value, value_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l24139_febe16a968_2.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._copy_722c8d56560652(value_12, False)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_14)
                    value_16 = value_15 != "object"
                    value_11 = value_16
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Options must be an object")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_17)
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
                value_19 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("window")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l24140_1dee6d079c_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("x")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l24141_bb8b4ec250_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("y")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l24142_16246e0bef_35 = _roots.bind(_Cell(value_35))
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _storage._copy_722c8d56560652(value_37, False)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("positioningItem")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l24143_ae3ee70520_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("sourceType")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l24144_317d63cf12_47 = _roots.bind(_Cell(value_47))
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l24139_febe16a968_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("callback")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l24145_738f5d1026_53 = _roots.bind(_Cell(value_53))
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l24145_738f5d1026_53.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57)
                value_59 = not (value_58)
                value_60 = value_59
                if not value_59:
                    value_61 = local_t2p_l24145_738f5d1026_53.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = _storage._copy_722c8d56560652(value_61, False)
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_63)
                    value_65 = value_64 != "function"
                    value_60 = value_65
                if value_60:
                    _stmt_stack.append([])
                    try:
                        value_66 = _Cell("a")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(0.0)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell("()=>{}")
                        _stmt_stack[-1].append(value_68)
                        def value_69():
                            def invoke(argument0, argument1):
                                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_69()
                            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020), (state, ))
                        value_70 = _roots.keep(value_69())
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_66, value_67, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l24145_738f5d1026_53.value = _storage._store_722c8d56560652(local_t2p_l24145_738f5d1026_53.value, value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l24141_bb8b4ec250_29.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _storage._read_tag_722c8d56560652(value_73, _roots.operands[-1])
                value_75 = value_74 != 3
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_76 = -(1.0)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l24141_bb8b4ec250_29.value = _storage._store_722c8d56560652(local_t2p_l24141_bb8b4ec250_29.value, value_78)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l24142_16246e0bef_35.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _storage._read_tag_722c8d56560652(value_79, _roots.operands[-1])
                value_81 = value_80 != 3
                if value_81:
                    _stmt_stack.append([])
                    try:
                        value_82 = -(1.0)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l24142_16246e0bef_35.value = _storage._store_722c8d56560652(local_t2p_l24142_16246e0bef_35.value, value_84)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l24143_ae3ee70520_41.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _storage._read_tag_722c8d56560652(value_85, _roots.operands[-1])
                value_87 = value_86 != 3
                if value_87:
                    _stmt_stack.append([])
                    try:
                        value_88 = -(1.0)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l24143_ae3ee70520_41.value = _storage._store_722c8d56560652(local_t2p_l24143_ae3ee70520_41.value, value_90)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_91 = local_t2p_l24144_317d63cf12_47.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _storage._read_tag_722c8d56560652(value_91, _roots.operands[-1])
                value_93 = value_92 != 4
                value_94 = value_93
                if not value_93:
                    value_95 = local_t2p_l24144_317d63cf12_47.get()
                    _stmt_stack[-1].append(value_95)
                    value_96 = _storage._copy_722c8d56560652(value_95, False)
                    _stmt_stack[-1].append(value_96)
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97)
                    value_99 = not (value_98)
                    value_94 = value_99
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_100 = _Cell("mouse")
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_100)
                        _stmt_stack[-1].append(value_101)
                        local_t2p_l24144_317d63cf12_47.value = _storage._store_722c8d56560652(local_t2p_l24144_317d63cf12_47.value, value_101)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l24137_a29829d20f_0.get()
                _stmt_stack[-1].append(value_102)
                if value_102 is None:
                    raise PortableFault(1, None)
                value_103 = value_102.get()
                _stmt_stack[-1].append(value_103)
                value_104 = (value_103._fields[4].get() if value_103._addressed & (1 << 4) else value_103._fields[4])
                _stmt_stack[-1].append(value_104)
                if value_104 is None:
                    raise PortableFault(1, None)
                value_105 = value_104.get()
                _stmt_stack[-1].append(value_105)
                value_106 = (value_105._fields[2].get() if value_105._addressed & (1 << 2) else value_105._fields[2])
                _stmt_stack[-1].append(value_106)
                if value_106 is None:
                    raise PortableFault(1, None)
                value_107 = value_106.invoke()
                _stmt_stack[-1].append(value_107)
                local_t2p_l24146_e2c23fb621_107 = value_107
                _roots.scopes[-1].append(local_t2p_l24146_e2c23fb621_107)
            except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l24146_e2c23fb621_107
                value_110 = _storage._copy_722c8d56560652(value_109, False)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_111)
                value_113 = not (value_112)
                value_114 = value_113
                if not value_113:
                    value_115 = local_t2p_l24146_e2c23fb621_107
                    value_116 = _storage._copy_722c8d56560652(value_115, False)
                    _stmt_stack[-1].append(value_116)
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = _Cell("includes")
                    _stmt_stack[-1].append(value_118)
                    value_119 = _roots.keep(local_t2p_l24140_1dee6d079c_23)
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    def value_121(capture0):
                        def invoke():
                            return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe(state, capture0)
                        def clone():
                            value_122 = capture0.get()
                            value_123 = _Cell(value_122)
                            return value_121(value_123)
                        return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe), (state, capture0,))
                    value_124 = _roots.keep(value_121(value_120))
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_117, value_118, value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_127)
                    value_129 = not (value_128)
                    value_114 = value_129
                if value_114:
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l24137_a29829d20f_0.get()
                        _stmt_stack[-1].append(value_130)
                        if value_130 is None:
                            raise PortableFault(1, None)
                        value_131 = value_130.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = (value_131._fields[4].get() if value_131._addressed & (1 << 4) else value_131._fields[4])
                        _stmt_stack[-1].append(value_132)
                        if value_132 is None:
                            raise PortableFault(1, None)
                        value_133 = value_132.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = (value_133._fields[3].get() if value_133._addressed & (1 << 3) else value_133._fields[3])
                        _stmt_stack[-1].append(value_134)
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.invoke()
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l24140_1dee6d079c_23.value = _storage._store_722c8d56560652(local_t2p_l24140_1dee6d079c_23.value, value_135)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_136 = local_t2p_l24140_1dee6d079c_23.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _storage._copy_722c8d56560652(value_136, False)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_138)
                        value_140 = not (value_139)
                        value_141 = value_140
                        if value_140:
                            value_142 = local_t2p_l24146_e2c23fb621_107
                            value_143 = _storage._copy_722c8d56560652(value_142, False)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_144)
                            value_141 = value_145
                        value_146 = value_141
                        if value_141:
                            value_147 = local_t2p_l24146_e2c23fb621_107
                            value_148 = _storage._copy_722c8d56560652(value_147, False)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell("length")
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_149, value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_152)
                            value_154 = value_153 > 0.0
                            value_146 = value_154
                        if value_146:
                            _stmt_stack.append([])
                            try:
                                value_155 = local_t2p_l24146_e2c23fb621_107
                                value_156 = _storage._copy_722c8d56560652(value_155, False)
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(0.0)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_157, value_158)
                                _stmt_stack[-1].append(value_159)
                                local_t2p_l24140_1dee6d079c_23.value = _storage._store_722c8d56560652(local_t2p_l24140_1dee6d079c_23.value, value_159)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_160 = local_t2p_l24140_1dee6d079c_23.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _storage._copy_722c8d56560652(value_160, False)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_162)
                        value_164 = not (value_163)
                        if value_164:
                            _stmt_stack.append([])
                            try:
                                value_165 = _Cell("Cannot open Menu without a BaseWindow present")
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, value_165)
                                _stmt_stack[-1].append(value_166)
                                _roots.operands[0].append(value_166)
                                return value_166
                            except (_Return, _Thrown) as _stmt_error:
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
                value_167 = local_t2p_l24138_a90a66ef72_1.get()
                _stmt_stack[-1].append(value_167)
                value_168 = _storage._copy_722c8d56560652(value_167, False)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("popupAt")
                _stmt_stack[-1].append(value_170)
                value_171 = _roots.keep(local_t2p_l24139_febe16a968_2)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _roots.keep(local_t2p_l24140_1dee6d079c_23)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _roots.keep(local_t2p_l24141_bb8b4ec250_29)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _roots.keep(local_t2p_l24142_16246e0bef_35)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _roots.keep(local_t2p_l24143_ae3ee70520_41)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _roots.keep(local_t2p_l24144_317d63cf12_47)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = _roots.keep(local_t2p_l24145_738f5d1026_53)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                def value_185(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke():
                        return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                    def clone():
                        value_186 = capture0.get()
                        value_187 = _Cell(value_186)
                        value_188 = capture1.get()
                        value_189 = _Cell(value_188)
                        value_190 = capture2.get()
                        value_191 = _Cell(value_190)
                        value_192 = capture3.get()
                        value_193 = _Cell(value_192)
                        value_194 = capture4.get()
                        value_195 = _Cell(value_194)
                        value_196 = capture5.get()
                        value_197 = _Cell(value_196)
                        value_198 = capture6.get()
                        value_199 = _Cell(value_198)
                        return value_185(value_187, value_189, value_191, value_193, value_195, value_197, value_199)
                    return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_200 = _roots.keep(value_185(value_172, value_174, value_176, value_178, value_180, value_182, value_184))
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_169, value_170, value_201)
                _stmt_stack[-1].append(value_202)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = [_Cell(item) for item in ("browserWindow", "x", "y", "position",)]
                        value_204 = _Vector(value_203, 4)
                        local_t2p_l24147_d37c8d1ae6_204 = _roots.bind(_Cell(value_204))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_206 = _roots.keep(local_t2p_l24147_d37c8d1ae6_204)
                    value_207 = value_206
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                with _roots.heap.scope_context:
                    try:
                        value_209 = local_t2p_l24140_1dee6d079c_23.get()
                        value_210 = _storage._copy_722c8d56560652(value_209, False)
                        value_211 = _Cell(value_210)
                        value_212 = local_t2p_l24141_bb8b4ec250_29.get()
                        value_213 = _storage._copy_722c8d56560652(value_212, False)
                        value_214 = _Cell(value_213)
                        value_215 = local_t2p_l24142_16246e0bef_35.get()
                        value_216 = _storage._copy_722c8d56560652(value_215, False)
                        value_217 = _Cell(value_216)
                        value_218 = local_t2p_l24143_ae3ee70520_41.get()
                        value_219 = _storage._copy_722c8d56560652(value_218, False)
                        value_220 = _Cell(value_219)
                        value_221 = _Vector([value_211, value_214, value_217, value_220], 4)
                        local_t2p_l24148_7590a29ba8_221 = _roots.bind(_Cell(value_221))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_223 = _roots.keep(local_t2p_l24148_7590a29ba8_221)
                    value_224 = value_223
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_208, value_225)
                _stmt_stack[-1].append(value_226)
                _roots.operands[0].append(value_226)
                return value_226
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e(state, local_t2p_l24214_393ab99799_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e = True
    with state._heap.frame(state, (local_t2p_l24214_393ab99799_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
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
            try:
                return False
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198(state, local_t2p_l24219_1f5af01cce_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198"
    with state._heap.frame(state, (local_t2p_l24219_1f5af01cce_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24219_1f5af01cce_0.get()
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l24220_f01ced99ea_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l24220_f01ced99ea_5)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b(state, local_t2p_l24260_c85851503e_0, local_t2p_l24261_49af7b216a_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b, unit_a3f5c78ce292, unit_b1f6539e7382, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b = True
    with state._heap.frame(state, (local_t2p_l24260_c85851503e_0, local_t2p_l24261_49af7b216a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("type")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24260_c85851503e_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l24261_49af7b216a_1.get()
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
                        if value_14:
                            value_15 = "checkbox"
                        else:
                            value_15 = "normal"
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_5, value_18], 2))
                        local_t2p_l24262_0af14fb267_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l24262_0af14fb267_19)
                    value_22 = value_21
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("icon")
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _roots.keep(_Vector([value_3], 1))
                        local_t2p_l24268_9dd205ff58_4 = _roots.bind(_Cell(value_4))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l24268_9dd205ff58_4)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be(state, local_t2p_l24322_f409340398_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be = True
    with state._heap.frame(state, (local_t2p_l24322_f409340398_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24322_f409340398_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = local_t2p_l24322_f409340398_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("checked")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_4, value_10], 2))
                        local_t2p_l24323_415d773333_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l24323_415d773333_11)
                    value_14 = value_13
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4(state, local_t2p_l24382_5024a2c8dd_0, local_t2p_l24383_e670be7f96_1, local_t2p_l24384_e62f0cc91e_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4, unit_628c875e6a60, unit_c2a8bed8a9b9
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4 = True
    with state._heap.frame(state, (local_t2p_l24382_5024a2c8dd_0, local_t2p_l24383_e670be7f96_1, local_t2p_l24384_e62f0cc91e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24383_e670be7f96_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("append")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24382_5024a2c8dd_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24384_e62f0cc91e_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1):
                    def invoke():
                        return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e(state, capture0, capture1)
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        value_16 = capture1.get()
                        value_17 = _storage._copy_722c8d56560652(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_13(value_15, value_18)
                    return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e), (state, capture0, capture1,))
                value_19 = _roots.keep(value_13(value_9, value_12))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_6, value_7, value_20)
                _stmt_stack[-1].append(value_21)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_21_a92139c589"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24397_b9130166dc_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24397_b9130166dc_1)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece(state, local_t2p_l24486_57a3f50349_0, local_t2p_l24487_0178e88459_1, local_t2p_l24488_55bd6c9928_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece = True
    with state._heap.frame(state, (local_t2p_l24486_57a3f50349_0, local_t2p_l24487_0178e88459_1, local_t2p_l24488_55bd6c9928_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l24487_0178e88459_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(0.0)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l24488_55bd6c9928_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l24486_57a3f50349_0.get()
                        _stmt_stack[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.invoke()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _roots.keep(_Vector([value_8, value_11, value_18], 3))
                        local_t2p_l24489_4e86dd0ba8_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l24489_4e86dd0ba8_19)
                    value_22 = value_21
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_3a960dd0ae"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l24502_307d83c0cc_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l24502_307d83c0cc_1)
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
