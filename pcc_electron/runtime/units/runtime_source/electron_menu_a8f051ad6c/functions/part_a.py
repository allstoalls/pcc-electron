# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2 = False
def fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, local_t2p_l12966_25878758eb_0, local_t2p_l12967_03cc262c18_1, local_t2p_l12968_cc04db7e96_2, local_t2p_l12969_5d287cf592_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2"
    global _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2, unit_0b1c3bff8510, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2 = True
    with state._heap.frame(state, (local_t2p_l12966_25878758eb_0, local_t2p_l12967_03cc262c18_1, local_t2p_l12968_cc04db7e96_2, local_t2p_l12969_5d287cf592_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l12966_25878758eb_0.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l12967_03cc262c18_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l12968_cc04db7e96_2.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(True)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l12969_5d287cf592_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = value_16.clone() if value_16 is not None else None
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_34_b135072504), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_8, value_10, value_11, value_12, value_20)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999 = False
def fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999(state, local_t2p_l12976_ec0e73fba5_0, local_t2p_l12977_f93e435f95_1) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999"
    global _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999, unit_51fda80c043a, unit_628c875e6a60, unit_8bbb157562b1, unit_978244ecfe9e, unit_bc6881a8b4aa
    if not _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        _linked_fn_t2p_rt_electron_menu_ts_hasRole_4046____935cc3a999 = True
    with state._heap.frame(state, (local_t2p_l12976_ec0e73fba5_0, local_t2p_l12977_f93e435f95_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l12976_ec0e73fba5_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuChec_ab7138ed03(state, value_6, value_8)
            with _roots.heap.statement_context:
                value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("hasOwn")
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l12976_ec0e73fba5_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l12977_f93e435f95_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke():
                        return unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce(state, capture0, capture1)
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _storage._copy_37f69ecb266d05(value_21, True)
                        value_23 = _Cell(value_22)
                        return value_18(value_20, value_23)
                    return _Function(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce, invoke, clone, state._function_code(unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_t2p_static_fn_42_be1fefa7ce), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_14, value_17))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_11, value_12, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_27)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966(state, local_t2p_l13297_e53e726c57_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_18_7a525cb966 = True
    with state._heap.frame(state, (local_t2p_l13297_e53e726c57_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l13297_e53e726c57_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("role")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_4, value_7], 2))
                        local_t2p_l13298_9892dc5167_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l13298_9892dc5167_8)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f(state, local_t2p_l13347_5e6f45cf38_0, local_t2p_l13348_a2c4e0643d_1, local_t2p_l13349_3f73b07fd7_2, local_t2p_l13350_42cf22c0e2_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_8cc0f57f4f"
    with state._heap.frame(state, (local_t2p_l13347_5e6f45cf38_0, local_t2p_l13348_a2c4e0643d_1, local_t2p_l13349_3f73b07fd7_2, local_t2p_l13350_42cf22c0e2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13347_5e6f45cf38_0.get()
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
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13348_a2c4e0643d_1.get()
                value_11 = local_t2p_l13349_3f73b07fd7_2.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l13350_42cf22c0e2_3.get()
                _roots.operands[-1].append(value_13)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_14 = value_9.invoke(value_10, value_12, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value
