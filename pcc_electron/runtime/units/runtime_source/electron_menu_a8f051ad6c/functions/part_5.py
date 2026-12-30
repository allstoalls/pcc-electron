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
                        local_t2p_l24033_7919c56581_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l24033_7919c56581_19)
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
def fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, local_t2p_l24034_2539c336c9_0, local_t2p_l24035_d3800a6eee_1, local_t2p_l24036_3a28549200_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273"
    global _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273 = True
    with state._heap.frame(state, (local_t2p_l24034_2539c336c9_0, local_t2p_l24035_d3800a6eee_1, local_t2p_l24036_3a28549200_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24034_2539c336c9_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24035_d3800a6eee_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l24037_d7ed7d1fba_9 = value_9
                _roots.scopes[-1].append(local_t2p_l24037_d7ed7d1fba_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l24037_d7ed7d1fba_9
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l24034_2539c336c9_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l24036_3a28549200_2.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.invoke()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l24035_d3800a6eee_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_16, value_19, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, local_t2p_l24039_b78e391495_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135"
    global _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135 = True
    with state._heap.frame(state, (local_t2p_l24039_b78e391495_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l24039_b78e391495_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_7)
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
def fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc(state, local_t2p_l24067_4c51c0a6bb_0, local_t2p_l24068_a5c13454db_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc"
    global _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc, unit_3d0c4d3b503e, unit_6d494b0c8e2e, unit_7d7329cf44ae, unit_a3f5c78ce292, unit_c88a2e835aed, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc = True
    with state._heap.frame(state, (local_t2p_l24067_4c51c0a6bb_0, local_t2p_l24068_a5c13454db_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24067_4c51c0a6bb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l24068_a5c13454db_1.get()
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
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_10)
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
                value_11 = local_t2p_l24067_4c51c0a6bb_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[10].get() if value_12._addressed & (1 << 10) else value_12._fields[10])
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l24068_a5c13454db_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("submenu")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l24069_d9ce8139a0_22 = value_22
                _roots.scopes[-1].append(local_t2p_l24069_d9ce8139a0_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l24069_d9ce8139a0_22
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, value_26)
                if value_27:
                    value_29 = local_t2p_l24069_d9ce8139a0_22
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell("filter")
                    _stmt_stack[-1].append(value_32)
                    def value_33():
                        def invoke():
                            return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643(state)
                        def clone():
                            return value_33()
                        return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643), (state, ))
                    value_34 = _roots.keep(value_33())
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_31, value_32, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_28 = value_36
                else:
                    value_37 = local_t2p_l24069_d9ce8139a0_22
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_28 = value_38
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
def fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9(state, local_t2p_l24072_39f84081b2_0, local_t2p_l24073_ff1c5c5f96_1, local_t2p_l24074_fd8699a175_2, local_t2p_l24075_5f6c8f5ba2_3) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9"
    global _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9, unit_3d0c4d3b503e, unit_42844f8c6129, unit_6d494b0c8e2e, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9 = True
    with state._heap.frame(state, (local_t2p_l24072_39f84081b2_0, local_t2p_l24073_ff1c5c5f96_1, local_t2p_l24074_fd8699a175_2, local_t2p_l24075_5f6c8f5ba2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24072_39f84081b2_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24073_ff1c5c5f96_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_6, value_9)
                value_11 = not (value_10)
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l24072_39f84081b2_0.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = (value_14._fields[10].get() if value_14._addressed & (1 << 10) else value_14._fields[10])
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l24073_ff1c5c5f96_1.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_17, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell("nonNativeMacOSRole")
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25)
                    value_27 = not (value_26)
                    value_12 = value_27
                if value_12:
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
                value_28 = local_t2p_l24072_39f84081b2_0.get()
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
                value_33 = local_t2p_l24073_ff1c5c5f96_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_32, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l24076_6a32dcc171_36 = value_36
                _roots.scopes[-1].append(local_t2p_l24076_6a32dcc171_36)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l24077_91c75ec16b_37 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_39 = local_t2p_l24077_91c75ec16b_37
                            value_40 = local_t2p_l24072_39f84081b2_0.get()
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = (value_41._fields[9].get() if value_41._addressed & (1 << 9) else value_41._fields[9])
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            value_44 = len(value_43.cells)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            value_46 = float(value_45)
                            value_47 = value_39 < value_46
                            value_48 = value_47
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_48:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_49 = local_t2p_l24072_39f84081b2_0.get()
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = (value_50._fields[9].get() if value_50._addressed & (1 << 9) else value_50._fields[9])
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = local_t2p_l24077_91c75ec16b_37
                                    value_54 = value_53
                                    if math.isnan(value_54):
                                        value_54 = 0
                                    elif math.isinf(value_54):
                                        value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                    else:
                                        value_54 = int(value_54)
                                    value_55 = int(value_54) & ((1 << 64) - 1)
                                    if value_55 < 0 or value_55 >= len(value_52.cells):
                                        raise PortableFault(1, None)
                                    value_56 = value_52.cells[value_55].get()
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                    local_t2p_l24078_f12d3f40a4_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l24076_6a32dcc171_36
                                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l24072_39f84081b2_0.get()
                                    _stmt_stack[-1].append(value_63)
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = (value_64._fields[10].get() if value_64._addressed & (1 << 10) else value_64._fields[10])
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _storage._copy_722c8d56560652(value_65, False)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l24078_f12d3f40a4_58.get()
                                    _stmt_stack[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_62, value_73)
                                    if value_74:
                                        def value_75():
                                            nonlocal local_t2p_l24077_91c75ec16b_37
                                            try:
                                                value_76 = local_t2p_l24078_f12d3f40a4_58.get()
                                                if value_76 is None:
                                                    raise PortableFault(1, None)
                                                value_77 = value_76.get()
                                                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                                local_t2p_l24079_55aeaad04c_78 = value_78
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_80 = local_t2p_l24079_55aeaad04c_78
                                                value_81 = value_80 == "quit"
                                                if value_81:
                                                    with _roots.heap.statement_context:
                                                        value_82 = local_t2p_l24072_39f84081b2_0.get()
                                                        _stmt_stack[-1].append(value_82)
                                                        if value_82 is None:
                                                            raise PortableFault(1, None)
                                                        value_83 = value_82.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                                                        _stmt_stack[-1].append(value_84)
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = (value_85._fields[8].get() if value_85._addressed & (1 << 8) else value_85._fields[8])
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = local_t2p_l24079_55aeaad04c_78
                                                        value_88 = _Cell(value_87)
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = local_t2p_l24074_fd8699a175_2.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _storage._copy_722c8d56560652(value_90, False)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = local_t2p_l24075_5f6c8f5ba2_3.get()
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = _storage._copy_722c8d56560652(value_92, False)
                                                        _stmt_stack[-1].append(value_93)
                                                        if value_86 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_86.invoke(value_89, value_91, value_93)
                                                        raise _Return(value_94)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_95 = local_t2p_l24079_55aeaad04c_78
                                                value_96 = value_95 == "close"
                                                value_97 = value_96
                                                if not value_96:
                                                    value_98 = local_t2p_l24079_55aeaad04c_78
                                                    value_99 = value_98 == "minimize"
                                                    value_97 = value_99
                                                value_100 = value_97
                                                if not value_97:
                                                    value_101 = local_t2p_l24079_55aeaad04c_78
                                                    value_102 = value_101 == "togglefullscreen"
                                                    value_100 = value_102
                                                if value_100:
                                                    with _roots.heap.statement_context:
                                                        value_103 = local_t2p_l24074_fd8699a175_2.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _storage._copy_722c8d56560652(value_103, False)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_105)
                                                        value_107 = not (value_106)
                                                        value_108 = value_107
                                                        if value_107:
                                                            value_109 = local_t2p_l24072_39f84081b2_0.get()
                                                            _stmt_stack[-1].append(value_109)
                                                            if value_109 is None:
                                                                raise PortableFault(1, None)
                                                            value_110 = value_109.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = (value_110._fields[4].get() if value_110._addressed & (1 << 4) else value_110._fields[4])
                                                            _stmt_stack[-1].append(value_111)
                                                            if value_111 is None:
                                                                raise PortableFault(1, None)
                                                            value_112 = value_111.get()
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = (value_112._fields[8].get() if value_112._addressed & (1 << 8) else value_112._fields[8])
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = local_t2p_l24079_55aeaad04c_78
                                                            value_115 = _Cell(value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = local_t2p_l24074_fd8699a175_2.get()
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = _storage._copy_722c8d56560652(value_117, False)
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = local_t2p_l24075_5f6c8f5ba2_3.get()
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = _storage._copy_722c8d56560652(value_119, False)
                                                            _stmt_stack[-1].append(value_120)
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_121 = value_113.invoke(value_116, value_118, value_120)
                                                            value_108 = value_121
                                                        raise _Return(value_108)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_122 = local_t2p_l24079_55aeaad04c_78
                                                value_123 = value_122 == "copy"
                                                value_124 = value_123
                                                if not value_123:
                                                    value_125 = local_t2p_l24079_55aeaad04c_78
                                                    value_126 = value_125 == "cut"
                                                    value_124 = value_126
                                                value_127 = value_124
                                                if not value_124:
                                                    value_128 = local_t2p_l24079_55aeaad04c_78
                                                    value_129 = value_128 == "delete"
                                                    value_127 = value_129
                                                value_130 = value_127
                                                if not value_127:
                                                    value_131 = local_t2p_l24079_55aeaad04c_78
                                                    value_132 = value_131 == "paste"
                                                    value_130 = value_132
                                                value_133 = value_130
                                                if not value_130:
                                                    value_134 = local_t2p_l24079_55aeaad04c_78
                                                    value_135 = value_134 == "pasteandmatchstyle"
                                                    value_133 = value_135
                                                value_136 = value_133
                                                if not value_133:
                                                    value_137 = local_t2p_l24079_55aeaad04c_78
                                                    value_138 = value_137 == "redo"
                                                    value_136 = value_138
                                                value_139 = value_136
                                                if not value_136:
                                                    value_140 = local_t2p_l24079_55aeaad04c_78
                                                    value_141 = value_140 == "selectall"
                                                    value_139 = value_141
                                                value_142 = value_139
                                                if not value_139:
                                                    value_143 = local_t2p_l24079_55aeaad04c_78
                                                    value_144 = value_143 == "undo"
                                                    value_142 = value_144
                                                value_145 = value_142
                                                if not value_142:
                                                    value_146 = local_t2p_l24079_55aeaad04c_78
                                                    value_147 = _Cell(value_146)
                                                    _stmt_stack[-1].append(value_147)
                                                    value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_147)
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = _Cell(value_148)
                                                    _stmt_stack[-1].append(value_149)
                                                    value_150 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, value_149)
                                                    value_145 = value_150
                                                if value_145:
                                                    with _roots.heap.statement_context:
                                                        value_151 = local_t2p_l24075_5f6c8f5ba2_3.get()
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _storage._copy_722c8d56560652(value_151, False)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = _Cell(value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_153)
                                                        value_155 = not (value_154)
                                                        value_156 = value_155
                                                        if value_155:
                                                            value_157 = local_t2p_l24072_39f84081b2_0.get()
                                                            _stmt_stack[-1].append(value_157)
                                                            if value_157 is None:
                                                                raise PortableFault(1, None)
                                                            value_158 = value_157.get()
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = (value_158._fields[4].get() if value_158._addressed & (1 << 4) else value_158._fields[4])
                                                            _stmt_stack[-1].append(value_159)
                                                            if value_159 is None:
                                                                raise PortableFault(1, None)
                                                            value_160 = value_159.get()
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = (value_160._fields[8].get() if value_160._addressed & (1 << 8) else value_160._fields[8])
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = local_t2p_l24079_55aeaad04c_78
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = local_t2p_l24074_fd8699a175_2.get()
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = _storage._copy_722c8d56560652(value_165, False)
                                                            _stmt_stack[-1].append(value_166)
                                                            value_167 = local_t2p_l24075_5f6c8f5ba2_3.get()
                                                            _stmt_stack[-1].append(value_167)
                                                            value_168 = _storage._copy_722c8d56560652(value_167, False)
                                                            _stmt_stack[-1].append(value_168)
                                                            if value_161 is None:
                                                                raise PortableFault(1, None)
                                                            value_169 = value_161.invoke(value_164, value_166, value_168)
                                                            value_156 = value_169
                                                        raise _Return(value_156)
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
                                        value_75()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_170 = local_t2p_l24077_91c75ec16b_37
                                value_171 = value_170 + 1.0
                                local_t2p_l24077_91c75ec16b_37 = value_171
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
def fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7(state, local_t2p_l24205_825fe73faa_0, local_t2p_l24206_d623805d88_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7 = True
    with state._heap.frame(state, (local_t2p_l24205_825fe73faa_0, local_t2p_l24206_d623805d88_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24205_825fe73faa_0.get()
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
                    except (_Return, _Thrown) as _stmt_error:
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
                    value_11 = local_t2p_l24205_825fe73faa_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l24206_d623805d88_1.get()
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce(state, local_t2p_l24232_c7cb6e8562_0, local_t2p_l24233_a305032027_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce"
    with state._heap.frame(state, (local_t2p_l24232_c7cb6e8562_0, local_t2p_l24233_a305032027_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l24232_c7cb6e8562_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        value_7 = _Cell(value_6)
                        value_8 = local_t2p_l24233_a305032027_1.get()
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        value_10 = _Cell(value_9)
                        value_11 = _Vector([value_7, value_10], 2)
                        local_t2p_l24234_0e52dbea64_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l24234_0e52dbea64_11)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634(state, local_t2p_l24238_0d58d4899c_0, local_t2p_l24239_af5e96ecfc_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634, unit_51fda80c043a, unit_94fcf8ebe408, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = True
    with state._heap.frame(state, (local_t2p_l24238_0d58d4899c_0, local_t2p_l24239_af5e96ecfc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24239_af5e96ecfc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_7)
                value_9 = not (value_8)
                value_10 = _Cell(value_9)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073(state, local_t2p_l24289_4c323313bc_0, local_t2p_l24290_7fd8e5e815_1, local_t2p_l24291_828bd9bf9d_2, local_t2p_l24292_7b4065d24f_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073, unit_2d0000460530, unit_51fda80c043a, unit_94fcf8ebe408, unit_a3f5c78ce292, unit_c2a8bed8a9b9, unit_c5fed1039dd5, unit_c88a2e835aed, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = True
    with state._heap.frame(state, (local_t2p_l24289_4c323313bc_0, local_t2p_l24290_7fd8e5e815_1, local_t2p_l24291_828bd9bf9d_2, local_t2p_l24292_7b4065d24f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24292_7b4065d24f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l24293_be35718063_8 = value_8
                _roots.scopes[-1].append(local_t2p_l24293_be35718063_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l24293_be35718063_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l24290_7fd8e5e815_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l24293_be35718063_8
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_17)
                if value_18:
                    value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l24293_be35718063_8
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_19 = value_22
                if value_14 is None:
                    raise PortableFault(1, None)
                value_14.value = _storage._store_722c8d56560652(value_14.value, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l24289_4c323313bc_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._copy_722c8d56560652(value_23, False)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("menu")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28)
                if value_29:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l24289_4c323313bc_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _storage._copy_722c8d56560652(value_30, False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("menu")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell("getIndexOfCommandId")
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l24289_4c323313bc_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            def value_40(capture0):
                                def invoke():
                                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786(state, capture0)
                                def clone():
                                    value_41 = capture0.get()
                                    value_42 = _storage._copy_722c8d56560652(value_41, True)
                                    value_43 = _Cell(value_42)
                                    return value_40(value_43)
                                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786), (state, capture0,))
                            value_44 = _roots.keep(value_40(value_39))
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_35, value_36, value_45)
                            _stmt_stack[-1].append(value_46)
                            local_t2p_l24294_2c311fc346_46 = value_46
                            _roots.scopes[-1].append(local_t2p_l24294_2c311fc346_46)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_48 = local_t2p_l24294_2c311fc346_46
                            value_49 = _storage._copy_722c8d56560652(value_48, False)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = -(1.0)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_50, value_54)
                            value_56 = not (value_55)
                            if value_56:
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l24289_4c323313bc_0.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("menu")
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell("setBadge")
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l24290_7fd8e5e815_1.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l24294_2c311fc346_46
                                    value_67 = _storage._copy_722c8d56560652(value_66, False)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    def value_69(capture0, capture1):
                                        def invoke():
                                            return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, capture0, capture1)
                                        def clone():
                                            value_70 = capture0.get()
                                            value_71 = _Cell(value_70)
                                            value_72 = capture1.get()
                                            value_73 = _storage._copy_722c8d56560652(value_72, True)
                                            value_74 = _Cell(value_73)
                                            return value_69(value_71, value_74)
                                        return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4), (state, capture0, capture1,))
                                    value_75 = _roots.keep(value_69(value_65, value_68))
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_62, value_63, value_76)
                                    _stmt_stack[-1].append(value_77)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_78)
                _roots.operands[0].append(value_78)
                return value_78
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034(state, local_t2p_l24301_259fbc7df2_0, local_t2p_l24302_4a33c49e48_1, local_t2p_l24303_9ff82fa891_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034, unit_a3f5c78ce292, unit_b1f6539e7382, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034 = True
    with state._heap.frame(state, (local_t2p_l24301_259fbc7df2_0, local_t2p_l24302_4a33c49e48_1, local_t2p_l24303_9ff82fa891_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24301_259fbc7df2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("menu")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9)
                if value_10:
                    value_12 = local_t2p_l24301_259fbc7df2_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._copy_722c8d56560652(value_12, False)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell("menu")
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell("_getUserAcceleratorAt")
                    _stmt_stack[-1].append(value_18)
                    value_19 = local_t2p_l24301_259fbc7df2_0.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _storage._copy_722c8d56560652(value_19, False)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    def value_22(capture0):
                        def invoke():
                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8(state, capture0)
                        def clone():
                            value_23 = capture0.get()
                            value_24 = _storage._copy_722c8d56560652(value_23, True)
                            value_25 = _Cell(value_24)
                            return value_22(value_25)
                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8), (state, capture0,))
                    value_26 = _roots.keep(value_22(value_21))
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_17, value_18, value_27)
                    _stmt_stack[-1].append(value_28)
                    value_11 = value_28
                else:
                    value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                    _stmt_stack[-1].append(value_29)
                    value_11 = value_29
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f(state, local_t2p_l24304_2ef9539fa9_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = True
    with state._heap.frame(state, (local_t2p_l24304_2ef9539fa9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l24304_2ef9539fa9_0.get()
                        _stmt_stack[-1].append(value_2)
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("selector")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l24305_80187a08da_8 = _roots.bind(_Cell(value_8))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l24305_80187a08da_8)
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

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, local_t2p_l24320_7dae82b924_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7"
    with state._heap.frame(state, (local_t2p_l24320_7dae82b924_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l24320_7dae82b924_0.get()
                        value_3 = _storage._copy_722c8d56560652(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l24321_dab120c602_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l24321_dab120c602_5)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, local_t2p_l24326_2691a621d4_0, local_t2p_l24327_96231374e3_1, local_t2p_l24328_45d51170ad_2, local_t2p_l24329_5deee358e1_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, unit_94fcf8ebe408
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = True
    with state._heap.frame(state, (local_t2p_l24326_2691a621d4_0, local_t2p_l24327_96231374e3_1, local_t2p_l24328_45d51170ad_2, local_t2p_l24329_5deee358e1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24326_2691a621d4_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("get")
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l24327_96231374e3_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke():
                        return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59(state, capture0)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_722c8d56560652(value_15, True)
                        value_17 = _Cell(value_16)
                        return value_14(value_17)
                    return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59), (state, capture0,))
                value_18 = _roots.keep(value_14(value_13))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_9, value_10, value_19)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, local_t2p_l24365_26181c8b1a_0, local_t2p_l24366_26bc641afe_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = True
    with state._heap.frame(state, (local_t2p_l24365_26181c8b1a_0, local_t2p_l24366_26bc641afe_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l24365_26181c8b1a_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l24366_26bc641afe_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("role")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l24367_ab3a1c28cc_12 = _roots.bind(_Cell(value_12))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l24367_ab3a1c28cc_12)
                    value_15 = value_14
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849(state, local_t2p_l24413_71831f5896_0, local_t2p_l24414_97235d652c_1, local_t2p_l24415_92dc860d5b_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849, unit_51fda80c043a, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = True
    with state._heap.frame(state, (local_t2p_l24413_71831f5896_0, local_t2p_l24414_97235d652c_1, local_t2p_l24415_92dc860d5b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24413_71831f5896_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24414_97235d652c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24415_92dc860d5b_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_item_9053____e46407f470(state, value_5, value_8, value_13)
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a(state, local_t2p_l24423_2d02f01bed_0, local_t2p_l24424_2e43adf2cf_1, local_t2p_l24425_c6c2c27819_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a, unit_2d0000460530, unit_a3f5c78ce292, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = True
    with state._heap.frame(state, (local_t2p_l24423_2d02f01bed_0, local_t2p_l24424_2e43adf2cf_1, local_t2p_l24425_c6c2c27819_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24423_2d02f01bed_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l24424_2e43adf2cf_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("role")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_5, value_11)
                if value_12:
                    value_14 = local_t2p_l24423_2d02f01bed_0.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l24424_2e43adf2cf_1.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _storage._copy_722c8d56560652(value_16, False)
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell("role")
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_2d0000460530.fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, value_15, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_13 = value_22
                else:
                    value_23 = local_t2p_l24424_2e43adf2cf_1.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell("checked")
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, value_26)
                    _stmt_stack[-1].append(value_27)
                    value_13 = value_27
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

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9(state, local_t2p_l24458_94f6864bb5_0, local_t2p_l24459_07a74293b8_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = True
    with state._heap.frame(state, (local_t2p_l24458_94f6864bb5_0, local_t2p_l24459_07a74293b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24459_07a74293b8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("checked")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8)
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
