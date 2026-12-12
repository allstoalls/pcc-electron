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
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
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
                        local_t2p_l12954_892e2e1425_19 = _roots.bind(_Cell(value_19))
                    value_21 = _roots.keep(local_t2p_l12954_892e2e1425_19)
                    value_22 = _roots.keep(value_21)
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273 = False
def fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, local_t2p_l12955_1e175d5bb4_0, local_t2p_l12956_72bff5a7a2_1, local_t2p_l12957_86417ff2ed_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273"
    global _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273 = True
    with state._heap.frame(state, (local_t2p_l12955_1e175d5bb4_0, local_t2p_l12956_72bff5a7a2_1, local_t2p_l12957_86417ff2ed_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l12955_1e175d5bb4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l12956_72bff5a7a2_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l12958_d246897342_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l12958_d246897342_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l12955_1e175d5bb4_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l12957_86417ff2ed_2.get()
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.invoke()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l12956_72bff5a7a2_1.get()
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(True)
                _roots.operands[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_13, value_16, value_19, value_21, value_22)
                _roots.operands[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135 = False
def fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135(state, local_t2p_l12960_91d565e99b_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135"
    global _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135, unit_8bbb157562b1, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_error_2896____70f8b20135 = True
    with state._heap.frame(state, (local_t2p_l12960_91d565e99b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l12960_91d565e99b_0.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsErrorNew_87612____b471b6c104(state, value_3, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_7)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc = False
def fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc(state, local_t2p_l12988_4a596e3d9f_0, local_t2p_l12989_03db96ae70_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc"
    global _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc, unit_6d494b0c8e2e, unit_7d7329cf44ae, unit_8bbb157562b1, unit_c88a2e835aed, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_defaultSubmenu_5_8f89a0d7cc = True
    with state._heap.frame(state, (local_t2p_l12988_4a596e3d9f_0, local_t2p_l12989_03db96ae70_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12988_4a596e3d9f_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l12989_03db96ae70_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                value_9 = _roots.keep(not (value_8))
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l12988_4a596e3d9f_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[10].get() if value_12._addressed & (1 << 10) else value_12._fields[10])
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l12989_03db96ae70_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_15, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell("submenu")
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                local_t2p_l12990_eabb3a0045_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l12990_eabb3a0045_22.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_array_2987____0a46696450(state, value_26)
                if value_27:
                    value_29 = local_t2p_l12990_eabb3a0045_22.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell("filter")
                    _roots.operands[-1].append(value_32)
                    def value_33():
                        def invoke():
                            return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643(state)
                        def clone():
                            return value_33()
                        return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_fe844fe643), (state, ))
                    value_34 = _roots.keep(value_33())
                    value_35 = _Cell(value_34)
                    _roots.operands[-1].append(value_35)
                    value_36 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_31, value_32, value_35)
                    _roots.operands[-1].append(value_36)
                    value_28 = value_36
                else:
                    value_37 = local_t2p_l12990_eabb3a0045_22.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                    _roots.operands[-1].append(value_38)
                    value_28 = value_38
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9 = False
def fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9(state, local_t2p_l12993_457c4d8e26_0, local_t2p_l12994_5f85d0cbd9_1, local_t2p_l12995_902ffc5f84_2, local_t2p_l12996_36c42ce938_3) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9"
    global _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9, unit_232313f05355, unit_42844f8c6129, unit_6d494b0c8e2e, unit_8bbb157562b1, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_executeRole_6259_3f64b3c5e9 = True
    with state._heap.frame(state, (local_t2p_l12993_457c4d8e26_0, local_t2p_l12994_5f85d0cbd9_1, local_t2p_l12995_902ffc5f84_2, local_t2p_l12996_36c42ce938_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12993_457c4d8e26_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l12994_5f85d0cbd9_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_6, value_9)
                value_11 = _roots.keep(not (value_10))
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l12993_457c4d8e26_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[10].get() if value_14._addressed & (1 << 10) else value_14._fields[10])
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l12994_5f85d0cbd9_1.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_17, value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = _Cell("nonNativeMacOSRole")
                    _roots.operands[-1].append(value_23)
                    value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_25)
                    value_27 = _roots.keep(not (value_26))
                    value_12 = value_27
                if value_12:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l12993_457c4d8e26_0.get()
                _roots.operands[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _roots.operands[-1].append(value_29)
                value_30 = (value_29._fields[10].get() if value_29._addressed & (1 << 10) else value_29._fields[10])
                _roots.operands[-1].append(value_30)
                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l12994_5f85d0cbd9_1.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_32, value_35)
                _roots.operands[-1].append(value_36)
                local_t2p_l12997_5076bf419d_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12998_374a98b6af_37 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_39 = local_t2p_l12998_374a98b6af_37
                            value_40 = local_t2p_l12993_457c4d8e26_0.get()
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
                            _roots.heap.poll()
                        if not value_48:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_49 = local_t2p_l12993_457c4d8e26_0.get()
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = (value_50._fields[9].get() if value_50._addressed & (1 << 9) else value_50._fields[9])
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = local_t2p_l12998_374a98b6af_37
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
                                    local_t2p_l12999_e76501015a_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l12997_5076bf419d_36.get()
                                    _roots.operands[-1].append(value_60)
                                    value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = local_t2p_l12993_457c4d8e26_0.get()
                                    _roots.operands[-1].append(value_63)
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    _roots.operands[-1].append(value_64)
                                    value_65 = (value_64._fields[10].get() if value_64._addressed & (1 << 10) else value_64._fields[10])
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = local_t2p_l12999_e76501015a_58.get()
                                    _roots.operands[-1].append(value_68)
                                    if value_68 is None:
                                        raise PortableFault(1, None)
                                    value_69 = value_68.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_67, value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _roots.operands[-1].append(value_73)
                                    value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_62, value_73)
                                    if value_74:
                                        def value_75():
                                            nonlocal local_t2p_l12998_374a98b6af_37
                                            try:
                                                value_76 = local_t2p_l12999_e76501015a_58.get()
                                                if value_76 is None:
                                                    raise PortableFault(1, None)
                                                value_77 = value_76.get()
                                                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                                                local_t2p_l13000_51f1f8370a_78 = value_78
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_80 = local_t2p_l13000_51f1f8370a_78
                                                value_81 = value_80 == "quit"
                                                if value_81:
                                                    with _roots.heap.statement_context:
                                                        value_82 = local_t2p_l12993_457c4d8e26_0.get()
                                                        _roots.operands[-1].append(value_82)
                                                        if value_82 is None:
                                                            raise PortableFault(1, None)
                                                        value_83 = value_82.get()
                                                        _roots.operands[-1].append(value_83)
                                                        value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                                                        _roots.operands[-1].append(value_84)
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        _roots.operands[-1].append(value_85)
                                                        value_86 = (value_85._fields[8].get() if value_85._addressed & (1 << 8) else value_85._fields[8])
                                                        _roots.operands[-1].append(value_86)
                                                        value_87 = local_t2p_l13000_51f1f8370a_78
                                                        value_88 = _Cell(value_87)
                                                        _roots.operands[-1].append(value_88)
                                                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_88)
                                                        _roots.operands[-1].append(value_89)
                                                        value_90 = local_t2p_l12995_902ffc5f84_2.get()
                                                        _roots.operands[-1].append(value_90)
                                                        value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                                        _roots.operands[-1].append(value_91)
                                                        value_92 = local_t2p_l12996_36c42ce938_3.get()
                                                        _roots.operands[-1].append(value_92)
                                                        value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                                        _roots.operands[-1].append(value_93)
                                                        if value_86 is None:
                                                            raise PortableFault(1, None)
                                                        value_94 = value_86.invoke(value_89, value_91, value_93)
                                                        raise _Return(value_94)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_95 = local_t2p_l13000_51f1f8370a_78
                                                value_96 = value_95 == "close"
                                                value_97 = value_96
                                                if not value_96:
                                                    value_98 = local_t2p_l13000_51f1f8370a_78
                                                    value_99 = value_98 == "minimize"
                                                    value_97 = value_99
                                                value_100 = value_97
                                                if not value_97:
                                                    value_101 = local_t2p_l13000_51f1f8370a_78
                                                    value_102 = value_101 == "togglefullscreen"
                                                    value_100 = value_102
                                                if value_100:
                                                    with _roots.heap.statement_context:
                                                        value_103 = local_t2p_l12995_902ffc5f84_2.get()
                                                        _roots.operands[-1].append(value_103)
                                                        value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                                                        _roots.operands[-1].append(value_104)
                                                        value_105 = _Cell(value_104)
                                                        _roots.operands[-1].append(value_105)
                                                        value_106 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_105)
                                                        value_107 = _roots.keep(not (value_106))
                                                        value_108 = value_107
                                                        if value_107:
                                                            value_109 = local_t2p_l12993_457c4d8e26_0.get()
                                                            _roots.operands[-1].append(value_109)
                                                            if value_109 is None:
                                                                raise PortableFault(1, None)
                                                            value_110 = value_109.get()
                                                            _roots.operands[-1].append(value_110)
                                                            value_111 = (value_110._fields[4].get() if value_110._addressed & (1 << 4) else value_110._fields[4])
                                                            _roots.operands[-1].append(value_111)
                                                            if value_111 is None:
                                                                raise PortableFault(1, None)
                                                            value_112 = value_111.get()
                                                            _roots.operands[-1].append(value_112)
                                                            value_113 = (value_112._fields[8].get() if value_112._addressed & (1 << 8) else value_112._fields[8])
                                                            _roots.operands[-1].append(value_113)
                                                            value_114 = local_t2p_l13000_51f1f8370a_78
                                                            value_115 = _Cell(value_114)
                                                            _roots.operands[-1].append(value_115)
                                                            value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_115)
                                                            _roots.operands[-1].append(value_116)
                                                            value_117 = local_t2p_l12995_902ffc5f84_2.get()
                                                            _roots.operands[-1].append(value_117)
                                                            value_118 = _storage._copy_37f69ecb266d05(value_117, False)
                                                            _roots.operands[-1].append(value_118)
                                                            value_119 = local_t2p_l12996_36c42ce938_3.get()
                                                            _roots.operands[-1].append(value_119)
                                                            value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                                            _roots.operands[-1].append(value_120)
                                                            if value_113 is None:
                                                                raise PortableFault(1, None)
                                                            value_121 = value_113.invoke(value_116, value_118, value_120)
                                                            value_108 = value_121
                                                        raise _Return(value_108)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_122 = local_t2p_l13000_51f1f8370a_78
                                                value_123 = value_122 == "copy"
                                                value_124 = value_123
                                                if not value_123:
                                                    value_125 = local_t2p_l13000_51f1f8370a_78
                                                    value_126 = value_125 == "cut"
                                                    value_124 = value_126
                                                value_127 = value_124
                                                if not value_124:
                                                    value_128 = local_t2p_l13000_51f1f8370a_78
                                                    value_129 = value_128 == "delete"
                                                    value_127 = value_129
                                                value_130 = value_127
                                                if not value_127:
                                                    value_131 = local_t2p_l13000_51f1f8370a_78
                                                    value_132 = value_131 == "paste"
                                                    value_130 = value_132
                                                value_133 = value_130
                                                if not value_130:
                                                    value_134 = local_t2p_l13000_51f1f8370a_78
                                                    value_135 = value_134 == "pasteandmatchstyle"
                                                    value_133 = value_135
                                                value_136 = value_133
                                                if not value_133:
                                                    value_137 = local_t2p_l13000_51f1f8370a_78
                                                    value_138 = value_137 == "redo"
                                                    value_136 = value_138
                                                value_139 = value_136
                                                if not value_136:
                                                    value_140 = local_t2p_l13000_51f1f8370a_78
                                                    value_141 = value_140 == "selectall"
                                                    value_139 = value_141
                                                value_142 = value_139
                                                if not value_139:
                                                    value_143 = local_t2p_l13000_51f1f8370a_78
                                                    value_144 = value_143 == "undo"
                                                    value_142 = value_144
                                                value_145 = value_142
                                                if not value_142:
                                                    value_146 = local_t2p_l13000_51f1f8370a_78
                                                    value_147 = _Cell(value_146)
                                                    _roots.operands[-1].append(value_147)
                                                    value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_147)
                                                    _roots.operands[-1].append(value_148)
                                                    value_149 = _Cell(value_148)
                                                    _roots.operands[-1].append(value_149)
                                                    value_150 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_executesRole_533_ae9eb29197(state, value_149)
                                                    value_145 = value_150
                                                if value_145:
                                                    with _roots.heap.statement_context:
                                                        value_151 = local_t2p_l12996_36c42ce938_3.get()
                                                        _roots.operands[-1].append(value_151)
                                                        value_152 = _storage._copy_37f69ecb266d05(value_151, False)
                                                        _roots.operands[-1].append(value_152)
                                                        value_153 = _Cell(value_152)
                                                        _roots.operands[-1].append(value_153)
                                                        value_154 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_153)
                                                        value_155 = _roots.keep(not (value_154))
                                                        value_156 = value_155
                                                        if value_155:
                                                            value_157 = local_t2p_l12993_457c4d8e26_0.get()
                                                            _roots.operands[-1].append(value_157)
                                                            if value_157 is None:
                                                                raise PortableFault(1, None)
                                                            value_158 = value_157.get()
                                                            _roots.operands[-1].append(value_158)
                                                            value_159 = (value_158._fields[4].get() if value_158._addressed & (1 << 4) else value_158._fields[4])
                                                            _roots.operands[-1].append(value_159)
                                                            if value_159 is None:
                                                                raise PortableFault(1, None)
                                                            value_160 = value_159.get()
                                                            _roots.operands[-1].append(value_160)
                                                            value_161 = (value_160._fields[8].get() if value_160._addressed & (1 << 8) else value_160._fields[8])
                                                            _roots.operands[-1].append(value_161)
                                                            value_162 = local_t2p_l13000_51f1f8370a_78
                                                            value_163 = _Cell(value_162)
                                                            _roots.operands[-1].append(value_163)
                                                            value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_163)
                                                            _roots.operands[-1].append(value_164)
                                                            value_165 = local_t2p_l12995_902ffc5f84_2.get()
                                                            _roots.operands[-1].append(value_165)
                                                            value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                                                            _roots.operands[-1].append(value_166)
                                                            value_167 = local_t2p_l12996_36c42ce938_3.get()
                                                            _roots.operands[-1].append(value_167)
                                                            value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                                                            _roots.operands[-1].append(value_168)
                                                            if value_161 is None:
                                                                raise PortableFault(1, None)
                                                            value_169 = value_161.invoke(value_164, value_166, value_168)
                                                            value_156 = value_169
                                                        raise _Return(value_156)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                raise _Return(False)
                                        value_75()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_170 = local_t2p_l12998_374a98b6af_37
                                value_171 = value_170 + 1.0
                                local_t2p_l12998_374a98b6af_37 = value_171
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7(state, local_t2p_l13126_a669dacab5_0, local_t2p_l13127_fde5d1f20a_1) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenuBi_a7b99b44d7 = True
    with state._heap.frame(state, (local_t2p_l13126_a669dacab5_0, local_t2p_l13127_fde5d1f20a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13126_a669dacab5_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[12].get() if value_4._addressed & (1 << 12) else value_4._fields[12])
                value_6 = _roots.keep(not (value_5))
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = _Cell("t2p: Electron Menu owner has retired")
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                        _roots.operands[-1].append(value_8)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_9 = None
                try:
                    value_11 = local_t2p_l13126_a669dacab5_0.get()
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l13127_fde5d1f20a_1.get()
                if value_9 is not None:
                    raise value_9
                value_10._cell(4).value = value_14
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce(state, local_t2p_l13153_6e3550ff89_0, local_t2p_l13154_a59aa25a0c_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce"
    with state._heap.frame(state, (local_t2p_l13153_6e3550ff89_0, local_t2p_l13154_a59aa25a0c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l13153_6e3550ff89_0.get()
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        value_7 = _Cell(value_6)
                        value_8 = local_t2p_l13154_a59aa25a0c_1.get()
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        value_10 = _Cell(value_9)
                        value_11 = _Vector([value_7, value_10], 2)
                        local_t2p_l13155_4f8a554d50_11 = _roots.bind(_Cell(value_11))
                    finally:
                        _roots.heap.poll()
                    value_13 = _roots.keep(local_t2p_l13155_4f8a554d50_11)
                    value_14 = _roots.keep(value_13)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634(state, local_t2p_l13159_7cc004e31c_0, local_t2p_l13160_55baaeaffc_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634, unit_94fcf8ebe408, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_58_c1095a1634 = True
    with state._heap.frame(state, (local_t2p_l13159_7cc004e31c_0, local_t2p_l13160_55baaeaffc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13160_55baaeaffc_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_7)
                value_9 = _roots.keep(not (value_8))
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073(state, local_t2p_l13210_ef0f9427e2_0, local_t2p_l13211_3a449d0e39_1, local_t2p_l13212_be156618cd_2, local_t2p_l13213_3993b25fd1_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073, unit_232313f05355, unit_2d0000460530, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_94fcf8ebe408, unit_978244ecfe9e, unit_c2a8bed8a9b9, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3213e58073 = True
    with state._heap.frame(state, (local_t2p_l13210_ef0f9427e2_0, local_t2p_l13211_3a449d0e39_1, local_t2p_l13212_be156618cd_2, local_t2p_l13213_3993b25fd1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13213_3993b25fd1_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l13214_057c66d52a_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l13214_057c66d52a_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_c2a8bed8a9b9.fn_t2p_rt_electron_menu_ts_badge_7871____97e8bbfe7e(state, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l13211_3a449d0e39_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l13214_057c66d52a_8.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_nullable_2801____c9bed858f5(state, value_17)
                if value_18:
                    value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                    _roots.operands[-1].append(value_20)
                    value_19 = value_20
                else:
                    value_21 = local_t2p_l13214_057c66d52a_8.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                    _roots.operands[-1].append(value_22)
                    value_19 = value_22
                if value_14 is None:
                    raise PortableFault(1, None)
                value_14.value = _storage._store_37f69ecb266d05(value_14.value, value_19)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l13210_ef0f9427e2_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("menu")
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_28)
                if value_29:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l13210_ef0f9427e2_0.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("menu")
                            _roots.operands[-1].append(value_33)
                            value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_32, value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("getIndexOfCommandId")
                            _roots.operands[-1].append(value_36)
                            value_37 = local_t2p_l13210_ef0f9427e2_0.get()
                            _roots.operands[-1].append(value_37)
                            value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            def value_40(capture0):
                                def invoke():
                                    return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786(state, capture0)
                                def clone():
                                    value_41 = capture0.get()
                                    value_42 = _storage._copy_37f69ecb266d05(value_41, True)
                                    value_43 = _Cell(value_42)
                                    return value_40(value_43)
                                return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_5ee5232786), (state, capture0,))
                            value_44 = _roots.keep(value_40(value_39))
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_35, value_36, value_45)
                            _roots.operands[-1].append(value_46)
                            local_t2p_l13215_4e772cd69e_46 = _roots.bind(_Cell(value_46))
                        with _roots.heap.statement_context:
                            value_48 = local_t2p_l13215_4e772cd69e_46.get()
                            _roots.operands[-1].append(value_48)
                            value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            value_51 = _roots.keep(-(1.0))
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_50, value_54)
                            value_56 = _roots.keep(not (value_55))
                            if value_56:
                                with _roots.heap.statement_context:
                                    value_57 = local_t2p_l13210_ef0f9427e2_0.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell("menu")
                                    _roots.operands[-1].append(value_60)
                                    value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_59, value_60)
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell("setBadge")
                                    _roots.operands[-1].append(value_63)
                                    value_64 = local_t2p_l13211_3a449d0e39_1.get()
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = local_t2p_l13215_4e772cd69e_46.get()
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _roots.operands[-1].append(value_68)
                                    def value_69(capture0, capture1):
                                        def invoke():
                                            return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4(state, capture0, capture1)
                                        def clone():
                                            value_70 = capture0.get()
                                            value_71 = _Cell(value_70)
                                            value_72 = capture1.get()
                                            value_73 = _storage._copy_37f69ecb266d05(value_72, True)
                                            value_74 = _Cell(value_73)
                                            return value_69(value_71, value_74)
                                        return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_cbf791d8e4), (state, capture0, capture1,))
                                    value_75 = _roots.keep(value_69(value_65, value_68))
                                    value_76 = _Cell(value_75)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_62, value_63, value_76)
                                    _roots.operands[-1].append(value_77)
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_78)
                _roots.operands[0].append(value_78)
                return value_78
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034(state, local_t2p_l13222_d78053cfd7_0, local_t2p_l13223_891c1ea4b0_1, local_t2p_l13224_86229a4229_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_41414d8034 = True
    with state._heap.frame(state, (local_t2p_l13222_d78053cfd7_0, local_t2p_l13223_891c1ea4b0_1, local_t2p_l13224_86229a4229_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13222_d78053cfd7_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("menu")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_9)
                if value_10:
                    value_12 = local_t2p_l13222_d78053cfd7_0.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell("menu")
                    _roots.operands[-1].append(value_15)
                    value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell("_getUserAcceleratorAt")
                    _roots.operands[-1].append(value_18)
                    value_19 = local_t2p_l13222_d78053cfd7_0.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    def value_22(capture0):
                        def invoke():
                            return unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8(state, capture0)
                        def clone():
                            value_23 = capture0.get()
                            value_24 = _storage._copy_37f69ecb266d05(value_23, True)
                            value_25 = _Cell(value_24)
                            return value_22(value_25)
                        return _Function(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8, invoke, clone, state._function_code(unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8), (state, capture0,))
                    value_26 = _roots.keep(value_22(value_21))
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_17, value_18, value_27)
                    _roots.operands[-1].append(value_28)
                    value_11 = value_28
                else:
                    value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                    _roots.operands[-1].append(value_29)
                    value_11 = value_29
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f(state, local_t2p_l13225_8a519c577d_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_13_6a7a75ed4f = True
    with state._heap.frame(state, (local_t2p_l13225_8a519c577d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l13225_8a519c577d_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("selector")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l13226_2b859f7f32_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l13226_2b859f7f32_8)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7(state, local_t2p_l13241_ef17260155_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_59fc3d2bf7"
    with state._heap.frame(state, (local_t2p_l13241_ef17260155_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l13241_ef17260155_0.get()
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l13242_bb8492e426_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l13242_bb8492e426_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76(state, local_t2p_l13247_650c14e8cb_0, local_t2p_l13248_8b066b2d32_1, local_t2p_l13249_c50c0e9cb4_2, local_t2p_l13250_7bde77841f_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76, unit_94fcf8ebe408
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_15_1a1b696d76 = True
    with state._heap.frame(state, (local_t2p_l13247_650c14e8cb_0, local_t2p_l13248_8b066b2d32_1, local_t2p_l13249_c50c0e9cb4_2, local_t2p_l13250_7bde77841f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13247_650c14e8cb_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("get")
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13248_8b066b2d32_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0):
                    def invoke():
                        return unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59(state, capture0)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_37f69ecb266d05(value_15, True)
                        value_17 = _Cell(value_16)
                        return value_14(value_17)
                    return _Function(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59, invoke, clone, state._function_code(unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_7a136abb59), (state, capture0,))
                value_18 = _roots.keep(value_14(value_13))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_9, value_10, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203(state, local_t2p_l13286_5a80be00b8_0, local_t2p_l13287_4fd872eac3_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_415aba5203 = True
    with state._heap.frame(state, (local_t2p_l13286_5a80be00b8_0, local_t2p_l13287_4fd872eac3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13286_5a80be00b8_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13287_4fd872eac3_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("role")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l13288_5d2ad5930e_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l13288_5d2ad5930e_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849(state, local_t2p_l13334_df0dda46b8_0, local_t2p_l13335_df6973c802_1, local_t2p_l13336_7f54b1302e_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849, unit_978244ecfe9e, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_e21c860849 = True
    with state._heap.frame(state, (local_t2p_l13334_df0dda46b8_0, local_t2p_l13335_df6973c802_1, local_t2p_l13336_7f54b1302e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13334_df0dda46b8_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13335_df6973c802_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l13336_7f54b1302e_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_item_9053____e46407f470(state, value_5, value_8, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a(state, local_t2p_l13344_f6bff8bf0e_0, local_t2p_l13345_5ca2ac2146_1, local_t2p_l13346_c0856bbc63_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a, unit_2d0000460530, unit_8bbb157562b1, unit_b1f6539e7382
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_8 as unit_b1f6539e7382
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_64cf6b9e7a = True
    with state._heap.frame(state, (local_t2p_l13344_f6bff8bf0e_0, local_t2p_l13345_5ca2ac2146_1, local_t2p_l13346_c0856bbc63_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13344_f6bff8bf0e_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13345_5ca2ac2146_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("role")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_b1f6539e7382.fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, value_5, value_11)
                if value_12:
                    value_14 = local_t2p_l13344_f6bff8bf0e_0.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _roots.operands[-1].append(value_15)
                    value_16 = local_t2p_l13345_5ca2ac2146_1.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = _Cell("role")
                    _roots.operands[-1].append(value_19)
                    value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_18, value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _roots.operands[-1].append(value_21)
                    value_22 = unit_2d0000460530.fn_t2p_rt_electron_menu_ts_roleCheckStatus__770b317506(state, value_15, value_21)
                    _roots.operands[-1].append(value_22)
                    value_13 = value_22
                else:
                    value_23 = local_t2p_l13345_5ca2ac2146_1.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell("checked")
                    _roots.operands[-1].append(value_26)
                    value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_25, value_26)
                    _roots.operands[-1].append(value_27)
                    value_13 = value_27
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9(state, local_t2p_l13379_b3b710fd61_0, local_t2p_l13380_49c6c052a3_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_04c6585cd9 = True
    with state._heap.frame(state, (local_t2p_l13379_b3b710fd61_0, local_t2p_l13380_49c6c052a3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13380_49c6c052a3_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(0.0)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("checked")
                _roots.operands[-1].append(value_8)
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value
