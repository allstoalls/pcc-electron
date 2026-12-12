# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a = False
def fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a(state, local_t2p_l12970_09c9da6977_0, local_t2p_l12971_24a1d08dcf_1, local_t2p_l12972_68ece5a931_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a"
    global _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a, unit_014c0c98be34, unit_73e301235121, unit_8bbb157562b1, unit_c2a8bed8a9b9
    if not _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a:
        from pcc_electron.runtime.units.runtime_source import electron_menu_metadata_11315281d0 as unit_014c0c98be34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_7 as unit_c2a8bed8a9b9
        _linked_fn_t2p_rt_electron_menu_ts_method_3521____3a3cb8852a = True
    with state._heap.frame(state, (local_t2p_l12970_09c9da6977_0, local_t2p_l12971_24a1d08dcf_1, local_t2p_l12972_68ece5a931_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_014c0c98be34.fn_t2p_rt_electron_menu_metadata_ts_jsMenuC_1994da7e5c(state)
                _roots.operands[-1].append(value_4)
                local_t2p_l12973_bf7da7c525_4 = _roots.bind(_Cell(value_4))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l12974_afc3a54ec9_5 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_7 = local_t2p_l12974_afc3a54ec9_5
                            value_8 = local_t2p_l12973_bf7da7c525_4.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_7 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l12973_bf7da7c525_4.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = local_t2p_l12974_afc3a54ec9_5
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
                                    local_t2p_l12975_c62e672e1b_20 = _roots.bind(_Cell(value_20))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l12975_c62e672e1b_20.get()
                                    _roots.operands[-1].append(value_22)
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _roots.operands[-1].append(value_23)
                                    value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                                    value_25 = local_t2p_l12971_24a1d08dcf_1.get()
                                    value_26 = value_24 == value_25
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l12974_afc3a54ec9_5
                                            with _roots.heap.statement_context:
                                                value_28 = local_t2p_l12975_c62e672e1b_20.get()
                                                _roots.operands[-1].append(value_28)
                                                if value_28 is None:
                                                    raise PortableFault(1, None)
                                                value_29 = value_28.get()
                                                _roots.operands[-1].append(value_29)
                                                value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                                                value_31 = _Cell(value_30)
                                                _roots.operands[-1].append(value_31)
                                                value_32 = local_t2p_l12975_c62e672e1b_20.get()
                                                _roots.operands[-1].append(value_32)
                                                if value_32 is None:
                                                    raise PortableFault(1, None)
                                                value_33 = value_32.get()
                                                _roots.operands[-1].append(value_33)
                                                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                                                value_35 = _Cell(value_34)
                                                _roots.operands[-1].append(value_35)
                                                value_36 = local_t2p_l12975_c62e672e1b_20.get()
                                                _roots.operands[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _roots.operands[-1].append(value_37)
                                                value_38 = (value_37._fields[6].get() if value_37._addressed & (1 << 6) else value_37._fields[6])
                                                value_39 = _Cell(value_38)
                                                _roots.operands[-1].append(value_39)
                                                value_40 = local_t2p_l12975_c62e672e1b_20.get()
                                                _roots.operands[-1].append(value_40)
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                _roots.operands[-1].append(value_41)
                                                value_42 = (value_41._fields[7].get() if value_41._addressed & (1 << 7) else value_41._fields[7])
                                                value_43 = _Cell(value_42)
                                                _roots.operands[-1].append(value_43)
                                                value_44 = _Cell(True)
                                                _roots.operands[-1].append(value_44)
                                                value_45 = local_t2p_l12970_09c9da6977_0.get()
                                                _roots.operands[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _roots.operands[-1].append(value_46)
                                                value_47 = local_t2p_l12972_68ece5a931_2.get()
                                                _roots.operands[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _roots.operands[-1].append(value_48)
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
                                                _roots.operands[-1].append(value_56)
                                                value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_31, value_35, value_39, value_43, value_44, value_56)
                                                _roots.operands[-1].append(value_57)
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
                                value_58 = local_t2p_l12974_afc3a54ec9_5
                                value_59 = value_58 + 1.0
                                local_t2p_l12974_afc3a54ec9_5 = value_59
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_60 = local_t2p_l12971_24a1d08dcf_1.get()
                value_61 = "t2p: missing original Menu callable metadata: " + value_60
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_62)
                _roots.operands[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119 = False
def fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119(state, local_t2p_l12982_f7d00f8733_0, local_t2p_l12983_95cdd8a91d_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119"
    global _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119, unit_48c1dcfe8c6f, unit_51fda80c043a, unit_628c875e6a60, unit_6d494b0c8e2e, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_1 as unit_48c1dcfe8c6f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_overridesCheck_4_1f42321119 = True
    with state._heap.frame(state, (local_t2p_l12982_f7d00f8733_0, local_t2p_l12983_95cdd8a91d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12982_f7d00f8733_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l12983_95cdd8a91d_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, value_4, value_7)
                value_9 = value_8
                if value_8:
                    value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                    _roots.operands[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell("hasOwn")
                    _roots.operands[-1].append(value_12)
                    value_13 = local_t2p_l12982_f7d00f8733_0.get()
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _roots.operands[-1].append(value_14)
                    value_15 = local_t2p_l12983_95cdd8a91d_1.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    def value_18(capture0, capture1):
                        def invoke():
                            return unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788(state, capture0, capture1)
                        def clone():
                            value_19 = capture0.get()
                            value_20 = _Cell(value_19)
                            value_21 = capture1.get()
                            value_22 = _storage._copy_37f69ecb266d05(value_21, True)
                            value_23 = _Cell(value_22)
                            return value_18(value_20, value_23)
                        return _Function(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788, invoke, clone, state._function_code(unit_48c1dcfe8c6f.fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788), (state, capture0, capture1,))
                    value_24 = _roots.keep(value_18(value_14, value_17))
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_11, value_12, value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_27)
                    value_9 = value_28
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70(state, local_t2p_l13185_eaf2983e83_0, local_t2p_l13186_a233d950b9_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70, unit_42844f8c6129, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_96e779cd70 = True
    with state._heap.frame(state, (local_t2p_l13185_eaf2983e83_0, local_t2p_l13186_a233d950b9_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("accelerator")
                        _roots.operands[-1].append(value_3)
                        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13185_eaf2983e83_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = local_t2p_l13186_a233d950b9_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("role")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_defaultAccelerat_cc436458b5(state, value_7, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_5, value_15], 2))
                        local_t2p_l13187_0554d3d80f_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l13187_0554d3d80f_16)
                    value_19 = _roots.keep(value_18)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_166239ebb1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("visible")
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(True)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _roots.keep(_Vector([value_3, value_6], 2))
                        local_t2p_l13196_322214c78c_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l13196_322214c78c_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816(state, local_t2p_l13202_6368d49fc1_0, local_t2p_l13203_78cea51cf0_1, local_t2p_l13204_029f4a2c86_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_4bb5857816"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l13202_6368d49fc1_0.get()
            if value_4 is None:
                raise PortableFault(1, None)
            value_5 = value_4.get()
            value_6 = _storage._copy_37f69ecb266d05(value_5, False)
            _leaf_result = value_6
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l13202_6368d49fc1_0, local_t2p_l13203_78cea51cf0_1, local_t2p_l13204_029f4a2c86_2, _leaf_result))

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8(state, local_t2p_l13220_2a048377bd_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_12_80260d2ce8 = True
    with state._heap.frame(state, (local_t2p_l13220_2a048377bd_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l13220_2a048377bd_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("commandId")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l13221_bf6a60cb8e_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l13221_bf6a60cb8e_8)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256(state, local_t2p_l13269_8cb89adb21_0, local_t2p_l13270_e11b69b4d0_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_47022c3256 = True
    with state._heap.frame(state, (local_t2p_l13269_8cb89adb21_0, local_t2p_l13270_e11b69b4d0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13269_8cb89adb21_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13270_e11b69b4d0_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("commandId")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l13270_e11b69b4d0_1.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("label")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_5, value_11, value_17], 3))
                        local_t2p_l13271_d8e85df6d8_18 = _roots.bind(_Cell(value_18))
                    value_20 = _roots.keep(local_t2p_l13271_d8e85df6d8_18)
                    value_21 = _roots.keep(value_20)
                _roots.operands[0].append(value_21)
                return value_21
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6(state, local_t2p_l13324_c10354347b_0, local_t2p_l13325_b5474920a0_1, local_t2p_l13326_69da4f9ce2_2, local_t2p_l13327_3f6c9eecd5_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4dbbdc08c6 = True
    with state._heap.frame(state, (local_t2p_l13324_c10354347b_0, local_t2p_l13325_b5474920a0_1, local_t2p_l13326_69da4f9ce2_2, local_t2p_l13327_3f6c9eecd5_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13324_c10354347b_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[4].get() if value_6._addressed & (1 << 4) else value_6._fields[4])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13325_b5474920a0_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_11)
                _roots.operands[-1].append(value_12)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_13 = value_9.invoke(value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9(state, local_t2p_l13331_2f88d43cbe_0, local_t2p_l13332_f65ebc96dd_1, local_t2p_l13333_9a3a1d5392_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_3416dfc7a9 = True
    with state._heap.frame(state, (local_t2p_l13331_2f88d43cbe_0, local_t2p_l13332_f65ebc96dd_1, local_t2p_l13333_9a3a1d5392_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13331_2f88d43cbe_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13332_f65ebc96dd_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_menuInit_20779___6af9c59a3b(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0(state, local_t2p_l13337_febd98147b_0, local_t2p_l13338_015160e663_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0, unit_63d147cc25ef, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_0 as unit_63d147cc25ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_24_23166d7aa0 = True
    with state._heap.frame(state, (local_t2p_l13337_febd98147b_0, local_t2p_l13338_015160e663_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13337_febd98147b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13338_015160e663_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l13338_015160e663_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(1.0)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_12, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_63d147cc25ef.fn_t2p_rt_electron_menu_ts_override_7371____49f69219ff(state, value_5, value_10, value_15)
            with _roots.heap.statement_context:
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a(state, local_t2p_l13368_0d28a73044_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_aa465ad26a"
    with state._heap.frame(state, (local_t2p_l13368_0d28a73044_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l13368_0d28a73044_0.get()
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l13369_c89afe09c8_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l13369_c89afe09c8_5)
                    value_8 = _roots.keep(value_7)
                _roots.operands[0].append(value_8)
                return value_8
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc(state, local_t2p_l13389_e9411e7676_0, local_t2p_l13390_c639b8bbbc_1, local_t2p_l13391_ac14cd6d19_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc, unit_2d0000460530, unit_51fda80c043a, unit_628c875e6a60, unit_8bbb157562b1, unit_bc6881a8b4aa, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_6 as unit_2d0000460530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_c2b53be0cc = True
    with state._heap.frame(state, (local_t2p_l13389_e9411e7676_0, local_t2p_l13390_c639b8bbbc_1, local_t2p_l13391_ac14cd6d19_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("keys")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13390_c639b8bbbc_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0):
                    def invoke():
                        return unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a(state, capture0)
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, True)
                        value_13 = _Cell(value_12)
                        return value_10(value_13)
                    return _Function(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a, invoke, clone, state._function_code(unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_957e33cf1a), (state, capture0,))
                value_14 = _roots.keep(value_10(value_9))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_5, value_6, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l13389_e9411e7676_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l13390_c639b8bbbc_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1):
                    def invoke(argument2):
                        return unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _storage._copy_37f69ecb266d05(value_26, True)
                        value_28 = _Cell(value_27)
                        return value_23(value_25, value_28)
                    return _Function(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979, invoke, clone, state._function_code(unit_2d0000460530.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_978df4d979), (state, capture0, capture1,))
                value_29 = _roots.keep(value_23(value_19, value_22))
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_17, value_30)
            with _roots.heap.statement_context:
                value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27(state, local_t2p_l13398_cc5a42b8d1_0, local_t2p_l13399_506eedaf36_1, local_t2p_l13400_6a77340106_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27, unit_7d7329cf44ae, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a023c2aa27 = True
    with state._heap.frame(state, (local_t2p_l13398_cc5a42b8d1_0, local_t2p_l13399_506eedaf36_1, local_t2p_l13400_6a77340106_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13398_cc5a42b8d1_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13399_506eedaf36_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l13400_6a77340106_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_popup_19301____a8d18d1b42(state, value_5, value_8, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a(state, local_t2p_l13430_3f70b8c7f6_0, local_t2p_l13431_a1b280c34c_1, local_t2p_l13432_a1c912836d_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a, unit_978244ecfe9e, unit_c88a2e835aed
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_c as unit_c88a2e835aed
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_29_f5cd4e0e6a = True
    with state._heap.frame(state, (local_t2p_l13430_3f70b8c7f6_0, local_t2p_l13431_a1b280c34c_1, local_t2p_l13432_a1c912836d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13430_3f70b8c7f6_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l13432_a1c912836d_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_c88a2e835aed.fn_t2p_rt_electron_menu_ts_build_18211____f583ebe06b(state, value_5, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_31_2189686573"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l13438_e4394bc5ca_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l13438_e4394bc5ca_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value
