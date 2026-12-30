# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450 = False
def fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, local_t2p_l7_cf2c831fd4_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_array_2987____0a46696450"
    global _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450, unit_628c875e6a60, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_array_2987____0a46696450 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayGlobal_362892____636c57d1fb(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("isArray")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198(state, capture0)
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                        value_10 = _Cell(value_9)
                        return value_7(value_10)
                    return _Function(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198, invoke, clone, state._function_code(fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198), (state, capture0,))
                value_11 = _roots.keep(value_7(value_6))
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_3, value_4, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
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

_linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd = False
def fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd"
    global _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd, unit_48c1dcfe8c6f, unit_4d89f1d7a209, unit_628c875e6a60, unit_c2a8bed8a9b9
    if not _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        _linked_fn_t2p_rt_electron_menu_ts_readonly_7559____89a333c2bd = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("overrideProperty")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l54_0591951947_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l55_88de113ff7_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0, capture1):
                    def invoke():
                        return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea(state, capture0, capture1)
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                        value_17 = _Cell(value_16)
                        return value_11(value_14, value_17)
                    return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea), (state, capture0, capture1,))
                value_18 = _roots.keep(value_11(value_8, value_10))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_19)
                _stmt_stack[-1].append(value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l53_5fc9cb59f5_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l54_0591951947_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke():
                        return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02(state, capture0, capture1)
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        return value_28(value_31, value_34)
                    return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_77_e2b2b13b02), (state, capture0, capture1,))
                value_35 = _roots.keep(value_28(value_25, value_27))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_22, value_23, value_36)
                _stmt_stack[-1].append(value_37)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42(state, local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42"
    global _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5a475095fe6b, unit_5ef36eae3f83, unit_628c875e6a60, unit_6d494b0c8e2e, unit_76da72ea933b, unit_7b3fe7ddb961, unit_94fcf8ebe408, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_2 as unit_5ef36eae3f83
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42 = True
    with state._heap.frame(state, (local_t2p_l104_7e36effbcb_0, local_t2p_l105_94afa48e74_1, local_t2p_l106_ce297db04e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 == 0
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l106_ce297db04e_2.value = value_7
                    except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 != 7
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l106_ce297db04e_2.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_13)
                    value_15 = value_14 != "object"
                    value_11 = value_15
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Options must be an object")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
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
                value_18 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("window")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l107_4e12ac27c8_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("x")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l108_d9cd7b3475_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("y")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l109_9cb708f1bd_31 = _roots.bind(_Cell(value_31))
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("positioningItem")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l110_ea352cdc7a_36 = _roots.bind(_Cell(value_36))
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("sourceType")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l111_90fcc95819_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l106_ce297db04e_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("callback")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l112_d2555c70f0_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l112_d2555c70f0_46.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                value_51 = not (value_50)
                value_52 = value_51
                if not value_51:
                    value_53 = local_t2p_l112_d2555c70f0_46.get()
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_54)
                    value_56 = value_55 != "function"
                    value_52 = value_56
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_57 = _Cell("a")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(0.0)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("()=>{}")
                        _stmt_stack[-1].append(value_59)
                        def value_60():
                            def invoke(argument0, argument1):
                                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_60()
                            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_37eab83020), (state, ))
                        value_61 = _roots.keep(value_60())
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_57, value_58, value_59, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l112_d2555c70f0_46.value = value_63
                    except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l108_d9cd7b3475_26.get()
                _stmt_stack[-1].append(value_64)
                value_65 = value_64.tag
                value_66 = value_65 != 3
                if value_66:
                    _stmt_stack.append([])
                    try:
                        value_67 = -(1.0)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l108_d9cd7b3475_26.value = value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l109_9cb708f1bd_31.get()
                _stmt_stack[-1].append(value_70)
                value_71 = value_70.tag
                value_72 = value_71 != 3
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = -(1.0)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l109_9cb708f1bd_31.value = value_75
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l110_ea352cdc7a_36.get()
                _stmt_stack[-1].append(value_76)
                value_77 = value_76.tag
                value_78 = value_77 != 3
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_79 = -(1.0)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l110_ea352cdc7a_36.value = value_81
                    except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l111_90fcc95819_41.get()
                _stmt_stack[-1].append(value_82)
                value_83 = value_82.tag
                value_84 = value_83 != 4
                value_85 = value_84
                if not value_84:
                    value_86 = local_t2p_l111_90fcc95819_41.get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_87)
                    value_89 = not (value_88)
                    value_85 = value_89
                if value_85:
                    _stmt_stack.append([])
                    try:
                        value_90 = _Cell("mouse")
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_90)
                        _stmt_stack[-1].append(value_91)
                        local_t2p_l111_90fcc95819_41.value = value_91
                    except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l104_7e36effbcb_0.get()
                _stmt_stack[-1].append(value_92)
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = (value_93._fields[4].get() if value_93._addressed & (1 << 4) else value_93._fields[4])
                _stmt_stack[-1].append(value_94)
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _stmt_stack[-1].append(value_95)
                value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                _stmt_stack[-1].append(value_96)
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.invoke()
                _stmt_stack[-1].append(value_97)
                local_t2p_l113_2af19f2002_97 = value_97
                _roots.scopes[-1].append(local_t2p_l113_2af19f2002_97)
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = local_t2p_l113_2af19f2002_97
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                value_102 = not (value_101)
                value_103 = value_102
                if not value_102:
                    value_104 = local_t2p_l113_2af19f2002_97
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = _Cell("includes")
                    _stmt_stack[-1].append(value_106)
                    value_107 = _roots.keep(local_t2p_l107_4e12ac27c8_21)
                    value_108 = _Cell(value_107)
                    _stmt_stack[-1].append(value_108)
                    def value_109(capture0):
                        def invoke():
                            return unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe(state, capture0)
                        def clone():
                            value_110 = capture0.get()
                            value_111 = _Cell(value_110)
                            return value_109(value_111)
                        return _Function(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe, invoke, clone, state._function_code(unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_4d86a8edbe), (state, capture0,))
                    value_112 = _roots.keep(value_109(value_108))
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_105, value_106, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_115)
                    value_117 = not (value_116)
                    value_103 = value_117
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l104_7e36effbcb_0.get()
                        _stmt_stack[-1].append(value_118)
                        if value_118 is None:
                            raise PortableFault(1, None)
                        value_119 = value_118.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = (value_119._fields[4].get() if value_119._addressed & (1 << 4) else value_119._fields[4])
                        _stmt_stack[-1].append(value_120)
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = (value_121._fields[3].get() if value_121._addressed & (1 << 3) else value_121._fields[3])
                        _stmt_stack[-1].append(value_122)
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122.invoke()
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l107_4e12ac27c8_21.value = value_123
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_124 = local_t2p_l107_4e12ac27c8_21.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_125)
                        value_127 = not (value_126)
                        value_128 = value_127
                        if value_127:
                            value_129 = local_t2p_l113_2af19f2002_97
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                            value_128 = value_131
                        value_132 = value_128
                        if value_128:
                            value_133 = local_t2p_l113_2af19f2002_97
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell("length")
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_134, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_137)
                            value_139 = value_138 > 0.0
                            value_132 = value_139
                        if value_132:
                            _stmt_stack.append([])
                            try:
                                value_140 = local_t2p_l113_2af19f2002_97
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = _Cell(0.0)
                                _stmt_stack[-1].append(value_142)
                                value_143 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_141, value_142)
                                _stmt_stack[-1].append(value_143)
                                local_t2p_l107_4e12ac27c8_21.value = value_143
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_144 = local_t2p_l107_4e12ac27c8_21.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_145)
                        value_147 = not (value_146)
                        if value_147:
                            _stmt_stack.append([])
                            try:
                                value_148 = _Cell("Cannot open Menu without a BaseWindow present")
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, value_148)
                                _stmt_stack[-1].append(value_149)
                                _roots.operands[0].append(value_149)
                                return value_149
                            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l105_94afa48e74_1.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("popupAt")
                _stmt_stack[-1].append(value_152)
                value_153 = _roots.keep(local_t2p_l106_ce297db04e_2)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _roots.keep(local_t2p_l107_4e12ac27c8_21)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _roots.keep(local_t2p_l108_d9cd7b3475_26)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _roots.keep(local_t2p_l109_9cb708f1bd_31)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _roots.keep(local_t2p_l110_ea352cdc7a_36)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _roots.keep(local_t2p_l111_90fcc95819_41)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _roots.keep(local_t2p_l112_d2555c70f0_46)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                def value_167(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke():
                        return unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                    def clone():
                        value_168 = capture0.get()
                        value_169 = _Cell(value_168)
                        value_170 = capture1.get()
                        value_171 = _Cell(value_170)
                        value_172 = capture2.get()
                        value_173 = _Cell(value_172)
                        value_174 = capture3.get()
                        value_175 = _Cell(value_174)
                        value_176 = capture4.get()
                        value_177 = _Cell(value_176)
                        value_178 = capture5.get()
                        value_179 = _Cell(value_178)
                        value_180 = capture6.get()
                        value_181 = _Cell(value_180)
                        return value_167(value_169, value_171, value_173, value_175, value_177, value_179, value_181)
                    return _Function(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1, invoke, clone, state._function_code(unit_5ef36eae3f83.fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_182 = _roots.keep(value_167(value_154, value_156, value_158, value_160, value_162, value_164, value_166))
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_151, value_152, value_183)
                _stmt_stack[-1].append(value_184)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_185 = [_Cell(item) for item in ("browserWindow", "x", "y", "position",)]
                        value_186 = _Vector(value_185, 4)
                        local_t2p_l114_c1b047f1d0_186 = _roots.bind(_Cell(value_186))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_188 = _roots.keep(local_t2p_l114_c1b047f1d0_186)
                    value_189 = value_188
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                with _roots.heap.scope_context:
                    try:
                        value_191 = local_t2p_l107_4e12ac27c8_21.get()
                        value_192 = _Cell(value_191)
                        value_193 = local_t2p_l108_d9cd7b3475_26.get()
                        value_194 = _Cell(value_193)
                        value_195 = local_t2p_l109_9cb708f1bd_31.get()
                        value_196 = _Cell(value_195)
                        value_197 = local_t2p_l110_ea352cdc7a_36.get()
                        value_198 = _Cell(value_197)
                        value_199 = _Vector([value_192, value_194, value_196, value_198], 4)
                        local_t2p_l115_7d3eede67d_199 = _roots.bind(_Cell(value_199))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_201 = _roots.keep(local_t2p_l115_7d3eede67d_199)
                    value_202 = value_201
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_fields_3105____bb75bca541(state, value_190, value_203)
                _stmt_stack[-1].append(value_204)
                _roots.operands[0].append(value_204)
                return value_204
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e(state, local_t2p_l181_d33c509333_0) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e, unit_48c1dcfe8c6f
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e = True
    with state._heap.frame(state, (local_t2p_l181_d33c509333_0,)) as _roots:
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198(state, local_t2p_l186_9ff616a9ae_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_30_c530d4c198"
    with state._heap.frame(state, (local_t2p_l186_9ff616a9ae_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l186_9ff616a9ae_0.get()
                        value_3 = _Cell(value_2)
                        value_4 = _Vector([value_3], 1)
                        local_t2p_l187_a8ac76b31e_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l187_a8ac76b31e_4)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b, unit_51fda80c043a, unit_ac73ed8aef22, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_02e4a96b5b = True
    with state._heap.frame(state, (local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1,)) as _roots:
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
                        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l227_2d4d13c241_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l228_6a7fb1bc94_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("role")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_7, value_12)
                        if value_13:
                            value_14 = "checkbox"
                        else:
                            value_14 = "normal"
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_5, value_17], 2))
                        local_t2p_l229_5aaa784563_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l229_5aaa784563_18)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_8eca02a1da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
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
                        value_2 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_1)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _roots.keep(_Vector([value_3], 1))
                        local_t2p_l235_26c22d455c_4 = _roots.bind(_Cell(value_4))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l235_26c22d455c_4)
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be(state, local_t2p_l289_4cb4af9464_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_3e153165be = True
    with state._heap.frame(state, (local_t2p_l289_4cb4af9464_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l289_4cb4af9464_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l289_4cb4af9464_0.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("checked")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _roots.keep(_Vector([value_3, value_8], 2))
                        local_t2p_l290_3751000242_9 = _roots.bind(_Cell(value_9))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l290_3751000242_9)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4, unit_628c875e6a60, unit_c2a8bed8a9b9
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_4379cb7af4 = True
    with state._heap.frame(state, (local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l350_8dda48208b_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("append")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l349_5e2d6d5316_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l351_b2d5fd1391_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0, capture1):
                    def invoke():
                        return unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e(state, capture0, capture1)
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        value_14 = capture1.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        return value_11(value_13, value_16)
                    return _Function(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e, invoke, clone, state._function_code(unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_t2p_static_fn_19_5a619b415e), (state, capture0, capture1,))
                value_17 = _roots.keep(value_11(value_8, value_10))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_18)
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
                        local_t2p_l364_986e6144f4_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l364_986e6144f4_1)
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece(state, local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece = True
    with state._heap.frame(state, (local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l454_5c168e2a85_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(0.0)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l455_0676711305_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l453_89415d9cf4_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.invoke()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_8, value_10, value_17], 3))
                        local_t2p_l456_b9221b7e47_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l456_b9221b7e47_18)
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
                        local_t2p_l469_aa49a37ac2_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l469_aa49a37ac2_1)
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
