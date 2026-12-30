# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde = False
def fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde"
    global _linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde, unit_0b1c3bff8510, unit_48c1dcfe8c6f, unit_5a475095fe6b, unit_7d7329cf44ae, unit_94fcf8ebe408, unit_be9386bb7eab
    if not _linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c import types as unit_be9386bb7eab
        _linked_fn_t2p_rt_electron_menu_ts_absent_2169____8b5779bcde = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke(argument0):
                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50(state, _Cell(argument0))
                            def clone():
                                return value_1()
                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1, argument2):
                                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                            def clone():
                                return value_3()
                            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_31608e31cf), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134(state)
                            def clone():
                                return value_5()
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_cb0d328134), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke():
                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945(state)
                            def clone():
                                return value_7()
                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945), (state, ))
                        value_8 = _roots.keep(value_7())
                        def value_9():
                            def invoke():
                                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999(state)
                            def clone():
                                return value_9()
                            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_ce98cbb999), (state, ))
                        value_10 = _roots.keep(value_9())
                        def value_11():
                            def invoke(argument0):
                                return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e(state, _Cell(argument0))
                            def clone():
                                return value_11()
                            return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_80d8d6595e), (state, ))
                        value_12 = _roots.keep(value_11())
                        def value_13():
                            def invoke():
                                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99(state)
                            def clone():
                                return value_13()
                            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_b29f1e3f99), (state, ))
                        value_14 = _roots.keep(value_13())
                        def value_15():
                            def invoke(argument0):
                                return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_167d01fb45), (state, ))
                        value_16 = _roots.keep(value_15())
                        def value_17():
                            def invoke(argument0, argument1, argument2):
                                return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                            def clone():
                                return value_17()
                            return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465), (state, ))
                        value_18 = _roots.keep(value_17())
                        value_19 = _roots.keep(unit_be9386bb7eab.Type_t2p_rt_electron_menu_ts_JsMenuHost_1392__0af26c4fa5(value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16, value_18))
                        local_t2p_l0_f2d30b3280_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l0_f2d30b3280_19)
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

_linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273 = False
def fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273"
    global _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l2_2f5406a576_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4_683efe3e44_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4_683efe3e44_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l4_683efe3e44_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3_4724bf89c3_2.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.invoke()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2_2f5406a576_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_16, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135 = False
def fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, local_t2p_l6_67104717c4_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135"
    global _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135, unit_232313f05355, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l6_67104717c4_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_7)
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

_linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc = False
def fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc"
    global _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc, unit_6d494b0c8e2e, unit_7d7329cf44ae, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc = True
    with state._heap.frame(state, (local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_6)
                value_8 = not (value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
                value_10 = local_t2p_l34_ff37ecc8ca_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[10].get() if value_11._addressed & (1 << 10) else value_11._fields[10])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35_b2aa569bbd_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("submenu")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l36_817f2a98e4_19 = value_19
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l36_817f2a98e4_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, value_22)
                if value_23:
                    value_25 = local_t2p_l36_817f2a98e4_19
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell("filter")
                    _stmt_stack[-1].append(value_27)
                    def value_28():
                        def invoke():
                            return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643(state)
                        def clone():
                            return value_28()
                        return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643), (state, ))
                    value_29 = _roots.keep(value_28())
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_26, value_27, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_24 = value_31
                else:
                    value_32 = local_t2p_l36_817f2a98e4_19
                    value_24 = value_32
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9 = False
def fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9"
    global _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9, unit_42844f8c6129, unit_51fda80c043a, unit_6d494b0c8e2e, unit_94fcf8ebe408, unit_978244ecfe9e, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9 = True
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1, local_t2p_l41_2e65edf862_2, local_t2p_l42_cf6373f4d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_6, value_8)
                value_10 = not (value_9)
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l39_f5e4bdac94_0.get()
                    _stmt_stack[-1].append(value_12)
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[10].get() if value_13._addressed & (1 << 10) else value_13._fields[10])
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l40_8779ef86a9_1.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_15, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell("nonNativeMacOSRole")
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                    value_24 = not (value_23)
                    value_11 = value_24
                if value_11:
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
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[10].get() if value_26._addressed & (1 << 10) else value_26._fields[10])
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l40_8779ef86a9_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l43_afdf41e8b9_31 = value_31
                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_31)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l44_98e87f3811_32 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_34 = local_t2p_l44_98e87f3811_32
                            value_35 = local_t2p_l39_f5e4bdac94_0.get()
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = (value_36._fields[9].get() if value_36._addressed & (1 << 9) else value_36._fields[9])
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = len(value_38.cells)
                            value_40 = int(value_39) & ((1 << 64) - 1)
                            value_41 = float(value_40)
                            value_42 = value_34 < value_41
                            value_43 = value_42
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_43:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = local_t2p_l39_f5e4bdac94_0.get()
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_46 = (value_45._fields[9].get() if value_45._addressed & (1 << 9) else value_45._fields[9])
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    value_48 = local_t2p_l44_98e87f3811_32
                                    value_49 = value_48
                                    if math.isnan(value_49):
                                        value_49 = 0
                                    elif math.isinf(value_49):
                                        value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                    else:
                                        value_49 = int(value_49)
                                    value_50 = int(value_49) & ((1 << 64) - 1)
                                    if value_50 < 0 or value_50 >= len(value_47.cells):
                                        raise PortableFault(1, None)
                                    value_51 = value_47.cells[value_50].get()
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                    local_t2p_l45_43479e4ff3_53 = _roots.bind(_Cell(value_53))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l43_afdf41e8b9_31
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l39_f5e4bdac94_0.get()
                                    _stmt_stack[-1].append(value_57)
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = (value_58._fields[10].get() if value_58._addressed & (1 << 10) else value_58._fields[10])
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l45_43479e4ff3_53.get()
                                    _stmt_stack[-1].append(value_61)
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_56, value_66)
                                    if value_67:
                                        def value_68():
                                            nonlocal local_t2p_l44_98e87f3811_32
                                            try:
                                                value_69 = local_t2p_l45_43479e4ff3_53.get()
                                                if value_69 is None:
                                                    raise PortableFault(1, None)
                                                value_70 = value_69.get()
                                                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                                local_t2p_l46_1d7e83e9bb_71 = value_71
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_73 = local_t2p_l46_1d7e83e9bb_71
                                                value_74 = value_73 == "quit"
                                                if value_74:
                                                    with _roots.heap.statement_context:
                                                        value_75 = local_t2p_l39_f5e4bdac94_0.get()
                                                        _stmt_stack[-1].append(value_75)
                                                        if value_75 is None:
                                                            raise PortableFault(1, None)
                                                        value_76 = value_75.get()
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = (value_76._fields[4].get() if value_76._addressed & (1 << 4) else value_76._fields[4])
                                                        _stmt_stack[-1].append(value_77)
                                                        if value_77 is None:
                                                            raise PortableFault(1, None)
                                                        value_78 = value_77.get()
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = (value_78._fields[8].get() if value_78._addressed & (1 << 8) else value_78._fields[8])
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = local_t2p_l46_1d7e83e9bb_71
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = local_t2p_l41_2e65edf862_2.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = local_t2p_l42_cf6373f4d7_3.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        if value_79 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_79.invoke(value_82, value_83, value_84)
                                                        raise _Return(value_85)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_86 = local_t2p_l46_1d7e83e9bb_71
                                                value_87 = value_86 == "close"
                                                value_88 = value_87
                                                if not value_87:
                                                    value_89 = local_t2p_l46_1d7e83e9bb_71
                                                    value_90 = value_89 == "minimize"
                                                    value_88 = value_90
                                                value_91 = value_88
                                                if not value_88:
                                                    value_92 = local_t2p_l46_1d7e83e9bb_71
                                                    value_93 = value_92 == "togglefullscreen"
                                                    value_91 = value_93
                                                if value_91:
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l41_2e65edf862_2.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_95)
                                                        value_97 = not (value_96)
                                                        value_98 = value_97
                                                        if value_97:
                                                            value_99 = local_t2p_l39_f5e4bdac94_0.get()
                                                            _stmt_stack[-1].append(value_99)
                                                            if value_99 is None:
                                                                raise PortableFault(1, None)
                                                            value_100 = value_99.get()
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = (value_100._fields[4].get() if value_100._addressed & (1 << 4) else value_100._fields[4])
                                                            _stmt_stack[-1].append(value_101)
                                                            if value_101 is None:
                                                                raise PortableFault(1, None)
                                                            value_102 = value_101.get()
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = (value_102._fields[8].get() if value_102._addressed & (1 << 8) else value_102._fields[8])
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = local_t2p_l46_1d7e83e9bb_71
                                                            value_105 = _Cell(value_104)
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = local_t2p_l41_2e65edf862_2.get()
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = local_t2p_l42_cf6373f4d7_3.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            if value_103 is None:
                                                                raise PortableFault(1, None)
                                                            value_109 = value_103.invoke(value_106, value_107, value_108)
                                                            value_98 = value_109
                                                        raise _Return(value_98)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_110 = local_t2p_l46_1d7e83e9bb_71
                                                value_111 = value_110 == "copy"
                                                value_112 = value_111
                                                if not value_111:
                                                    value_113 = local_t2p_l46_1d7e83e9bb_71
                                                    value_114 = value_113 == "cut"
                                                    value_112 = value_114
                                                value_115 = value_112
                                                if not value_112:
                                                    value_116 = local_t2p_l46_1d7e83e9bb_71
                                                    value_117 = value_116 == "delete"
                                                    value_115 = value_117
                                                value_118 = value_115
                                                if not value_115:
                                                    value_119 = local_t2p_l46_1d7e83e9bb_71
                                                    value_120 = value_119 == "paste"
                                                    value_118 = value_120
                                                value_121 = value_118
                                                if not value_118:
                                                    value_122 = local_t2p_l46_1d7e83e9bb_71
                                                    value_123 = value_122 == "pasteandmatchstyle"
                                                    value_121 = value_123
                                                value_124 = value_121
                                                if not value_121:
                                                    value_125 = local_t2p_l46_1d7e83e9bb_71
                                                    value_126 = value_125 == "redo"
                                                    value_124 = value_126
                                                value_127 = value_124
                                                if not value_124:
                                                    value_128 = local_t2p_l46_1d7e83e9bb_71
                                                    value_129 = value_128 == "selectall"
                                                    value_127 = value_129
                                                value_130 = value_127
                                                if not value_127:
                                                    value_131 = local_t2p_l46_1d7e83e9bb_71
                                                    value_132 = value_131 == "undo"
                                                    value_130 = value_132
                                                value_133 = value_130
                                                if not value_130:
                                                    value_134 = local_t2p_l46_1d7e83e9bb_71
                                                    value_135 = _Cell(value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = _Cell(value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, value_137)
                                                    value_133 = value_138
                                                if value_133:
                                                    with _roots.heap.statement_context:
                                                        value_139 = local_t2p_l42_cf6373f4d7_3.get()
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_140)
                                                        value_142 = not (value_141)
                                                        value_143 = value_142
                                                        if value_142:
                                                            value_144 = local_t2p_l39_f5e4bdac94_0.get()
                                                            _stmt_stack[-1].append(value_144)
                                                            if value_144 is None:
                                                                raise PortableFault(1, None)
                                                            value_145 = value_144.get()
                                                            _stmt_stack[-1].append(value_145)
                                                            value_146 = (value_145._fields[4].get() if value_145._addressed & (1 << 4) else value_145._fields[4])
                                                            _stmt_stack[-1].append(value_146)
                                                            if value_146 is None:
                                                                raise PortableFault(1, None)
                                                            value_147 = value_146.get()
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = (value_147._fields[8].get() if value_147._addressed & (1 << 8) else value_147._fields[8])
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = local_t2p_l46_1d7e83e9bb_71
                                                            value_150 = _Cell(value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = local_t2p_l41_2e65edf862_2.get()
                                                            _stmt_stack[-1].append(value_152)
                                                            value_153 = local_t2p_l42_cf6373f4d7_3.get()
                                                            _stmt_stack[-1].append(value_153)
                                                            if value_148 is None:
                                                                raise PortableFault(1, None)
                                                            value_154 = value_148.invoke(value_151, value_152, value_153)
                                                            value_143 = value_154
                                                        raise _Return(value_143)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(False)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_68()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_155 = local_t2p_l44_98e87f3811_32
                                value_156 = value_155 + 1.0
                                local_t2p_l44_98e87f3811_32 = value_156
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

_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7 = True
    with state._heap.frame(state, (local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l172_329f1406cf_0.get()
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
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_7)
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
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l172_329f1406cf_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l173_06567c6827_1.get()
                if value_9 is not None:
                    raise value_9
                value_10._cell(4).value = value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce"
    with state._heap.frame(state, (local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l199_7c77063e68_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                        value_6 = _Cell(value_5)
                        value_7 = local_t2p_l200_41909c15b8_1.get()
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_6, value_8], 2)
                        local_t2p_l201_6cec617665_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l201_6cec617665_9)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634(state, local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = True
    with state._heap.frame(state, (local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l206_5d7f623191_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_7)
                value_9 = not (value_8)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_10)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073(state, local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073, unit_232313f05355, unit_2d0000460530, unit_7b3fe7ddb961, unit_94fcf8ebe408, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = True
    with state._heap.frame(state, (local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, local_t2p_l259_a965fa378c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l259_a965fa378c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l260_14554628c3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l260_14554628c3_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l260_14554628c3_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l257_5f50f1db47_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l260_14554628c3_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_15)
                if value_16:
                    value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_18)
                    value_17 = value_18
                else:
                    value_19 = local_t2p_l260_14554628c3_8
                    value_17 = value_19
                if value_13 is None:
                    raise PortableFault(1, None)
                value_13.value = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l256_f6bd75e590_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("menu")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                if value_25:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l256_f6bd75e590_0.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("menu")
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("getIndexOfCommandId")
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l256_f6bd75e590_0.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            def value_34(capture0):
                                def invoke():
                                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786(state, capture0)
                                def clone():
                                    value_35 = capture0.get()
                                    value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                                    value_37 = _Cell(value_36)
                                    return value_34(value_37)
                                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786), (state, capture0,))
                            value_38 = _roots.keep(value_34(value_33))
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_30, value_31, value_39)
                            _stmt_stack[-1].append(value_40)
                            local_t2p_l261_2cf8e99793_40 = value_40
                            _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_40)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_42 = local_t2p_l261_2cf8e99793_40
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = -(1.0)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_43, value_47)
                            value_49 = not (value_48)
                            if value_49:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l256_f6bd75e590_0.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("menu")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("setBadge")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l257_5f50f1db47_1.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l261_2cf8e99793_40
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    def value_60(capture0, capture1):
                                        def invoke():
                                            return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, capture0, capture1)
                                        def clone():
                                            value_61 = capture0.get()
                                            value_62 = _Cell(value_61)
                                            value_63 = capture1.get()
                                            value_64 = _storage._copy_e18b50ad06c684(value_63, True)
                                            value_65 = _Cell(value_64)
                                            return value_60(value_62, value_65)
                                        return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4), (state, capture0, capture1,))
                                    value_66 = _roots.keep(value_60(value_57, value_59))
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_54, value_55, value_67)
                                    _stmt_stack[-1].append(value_68)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034 = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l268_7121389634_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("menu")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                if value_9:
                    value_11 = local_t2p_l268_7121389634_0.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell("menu")
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell("_getUserAcceleratorAt")
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l268_7121389634_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    def value_19(capture0):
                        def invoke():
                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8(state, capture0)
                        def clone():
                            value_20 = capture0.get()
                            value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                            value_22 = _Cell(value_21)
                            return value_19(value_22)
                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8), (state, capture0,))
                    value_23 = _roots.keep(value_19(value_18))
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_15, value_16, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_10 = value_25
                else:
                    value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                    _stmt_stack[-1].append(value_26)
                    value_10 = value_26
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f(state, local_t2p_l271_bf8de92c10_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = True
    with state._heap.frame(state, (local_t2p_l271_bf8de92c10_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l271_bf8de92c10_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell("selector")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_6], 1))
                        local_t2p_l272_de3e04135b_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l272_de3e04135b_7)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, local_t2p_l287_01dde00aec_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7"
    with state._heap.frame(state, (local_t2p_l287_01dde00aec_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l287_01dde00aec_0.get()
                        value_3 = _Cell(value_2)
                        value_4 = _Vector([value_3], 1)
                        local_t2p_l288_8122bdc4d3_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l288_8122bdc4d3_4)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, local_t2p_l296_e9b6d1fa5b_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, unit_94fcf8ebe408
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = True
    with state._heap.frame(state, (local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, local_t2p_l296_e9b6d1fa5b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l293_f687b2b006_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("get")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l294_45012bf809_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke():
                        return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59(state, capture0)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                        value_15 = _Cell(value_14)
                        return value_12(value_15)
                    return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59), (state, capture0,))
                value_16 = _roots.keep(value_12(value_11))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_8, value_9, value_17)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, local_t2p_l332_2e8e5cea2c_0, local_t2p_l333_c4a0bbdee7_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = True
    with state._heap.frame(state, (local_t2p_l332_2e8e5cea2c_0, local_t2p_l333_c4a0bbdee7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l332_2e8e5cea2c_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = local_t2p_l333_c4a0bbdee7_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("role")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_4, value_9], 2))
                        local_t2p_l334_b526001ead_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l334_b526001ead_10)
                    value_13 = value_12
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849(state, local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1, local_t2p_l382_eec980ca0d_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849, unit_c5fed1039dd5, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = True
    with state._heap.frame(state, (local_t2p_l380_2a14d53fa9_0, local_t2p_l381_1f63369ed3_1, local_t2p_l382_eec980ca0d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l380_2a14d53fa9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l381_1f63369ed3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l382_eec980ca0d_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_item_9053____e46407f470(state, value_5, value_7, value_12)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a(state, local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a, unit_2d0000460530, unit_ac73ed8aef22, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = True
    with state._heap.frame(state, (local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, local_t2p_l392_0156687b58_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l390_a7b6cdc305_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l391_0a6d4143c5_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("role")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_5, value_10)
                if value_11:
                    value_13 = local_t2p_l390_a7b6cdc305_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l391_0a6d4143c5_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell("role")
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_2d0000460530.fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, value_14, value_19)
                    _stmt_stack[-1].append(value_20)
                    value_12 = value_20
                else:
                    value_21 = local_t2p_l391_0a6d4143c5_1.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell("checked")
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_12 = value_24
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9(state, local_t2p_l425_ecf64a3b95_0, local_t2p_l426_7af04a8f4d_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9, unit_ac73ed8aef22, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = True
    with state._heap.frame(state, (local_t2p_l425_ecf64a3b95_0, local_t2p_l426_7af04a8f4d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l426_7af04a8f4d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("checked")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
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
