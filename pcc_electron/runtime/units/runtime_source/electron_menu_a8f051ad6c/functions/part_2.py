# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689 = False
def fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689"
    global _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689, unit_232313f05355, unit_76da72ea933b, unit_c2ac3f5fb2c9, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_b as unit_76da72ea933b
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_jsElectronMenu_2_566fc32689 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("Electron Menu EventEmitter prototype")
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = [_Cell(item) for item in ("constructor", "on", "once", "emit", "addListener", "removeListener", "removeAllListeners", "off", "eventNames", "listenerCount", "listeners", "rawListeners", "setMaxListeners", "getMaxListeners", "prependListener", "prependOnceListener",)]
                        value_7 = _Vector(value_6, 16)
                        local_t2p_l13077_74bacd6290_7 = _roots.bind(_Cell(value_7))
                    finally:
                        _roots.heap.poll()
                    value_9 = _roots.keep(local_t2p_l13077_74bacd6290_7)
                    value_10 = _roots.keep(value_9)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsPartialHostObject_18344_8d13d140af(state, value_4, value_5, value_11)
                _roots.operands[-1].append(value_12)
                local_t2p_l13078_d0806049a8_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l13078_d0806049a8_12.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_76da72ea933b.fn_t2p_rt_electron_menu_ts_jsElectronMenuWi_cb8538b675(state, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb(state, local_t2p_l13179_26c56d617b_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_97_c3a65ac4cb = True
    with state._heap.frame(state, (local_t2p_l13179_26c56d617b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l13179_26c56d617b_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell("submenu")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_4, value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _roots.keep(_Vector([value_7], 1))
                        local_t2p_l13180_1fd09ab3cd_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l13180_1fd09ab3cd_8)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_10_aa43eaa9fd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("submenu")
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_1)
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _roots.keep(_Vector([value_3], 1))
                        local_t2p_l13188_ac7581a245_4 = _roots.bind(_Cell(value_4))
                    value_6 = _roots.keep(local_t2p_l13188_ac7581a245_4)
                    value_7 = _roots.keep(value_6)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1(state, local_t2p_l13310_19eeabae3f_0, local_t2p_l13311_23093895fe_1, local_t2p_l13312_e3fa991a3e_2, local_t2p_l13313_737085744f_3, local_t2p_l13314_8ab38657b2_4, local_t2p_l13315_209902cabe_5, local_t2p_l13316_1665ecdd56_6):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_20_dd93e974e1 = True
    with state._heap.frame(state, (local_t2p_l13310_19eeabae3f_0, local_t2p_l13311_23093895fe_1, local_t2p_l13312_e3fa991a3e_2, local_t2p_l13313_737085744f_3, local_t2p_l13314_8ab38657b2_4, local_t2p_l13315_209902cabe_5, local_t2p_l13316_1665ecdd56_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l13311_23093895fe_1.get()
                        _roots.operands[-1].append(value_8)
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l13310_19eeabae3f_0.get()
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("frame")
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_15, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l13312_e3fa991a3e_2.get()
                        _roots.operands[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l13313_737085744f_3.get()
                        _roots.operands[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l13314_8ab38657b2_4.get()
                        _roots.operands[-1].append(value_27)
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l13315_209902cabe_5.get()
                        _roots.operands[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = local_t2p_l13316_1665ecdd56_6.get()
                        _roots.operands[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = _roots.keep(_Vector([value_11, value_18, value_22, value_26, value_30, value_34, value_38], 7))
                        local_t2p_l13317_c456476752_39 = _roots.bind(_Cell(value_39))
                    value_41 = _roots.keep(local_t2p_l13317_c456476752_39)
                    value_42 = _roots.keep(value_41)
                _roots.operands[0].append(value_42)
                return value_42
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6(state, local_t2p_l13396_3980aefaed_0, local_t2p_l13397_ee97bdc65a_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6, unit_5a475095fe6b, unit_628c875e6a60, unit_8bbb157562b1, unit_978244ecfe9e, unit_bc6881a8b4aa
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_3 as unit_5a475095fe6b
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_menu_order_e37e6d9dd5 as unit_bc6881a8b4aa
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_3e250c34a6 = True
    with state._heap.frame(state, (local_t2p_l13396_3980aefaed_0, local_t2p_l13397_ee97bdc65a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l13396_3980aefaed_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("delegate")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_8)
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l13396_3980aefaed_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("delegate")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell("menuWillShow")
                        _roots.operands[-1].append(value_16)
                        value_17 = local_t2p_l13396_3980aefaed_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        def value_20(capture0):
                            def invoke():
                                return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64(state, capture0)
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _storage._copy_37f69ecb266d05(value_21, True)
                                value_23 = _Cell(value_22)
                                return value_20(value_23)
                            return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_a7c1c2cd64), (state, capture0,))
                        value_24 = _roots.keep(value_20(value_19))
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_15, value_16, value_25)
                        _roots.operands[-1].append(value_26)
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l13396_3980aefaed_0.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell("items")
                _roots.operands[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_29, value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                def value_33():
                    def invoke(argument0):
                        return unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4(state, _Cell(argument0))
                    def clone():
                        return value_33()
                    return _Function(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4, invoke, clone, state._function_code(unit_5a475095fe6b.fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_c4d0fd1fe4), (state, ))
                value_34 = _roots.keep(value_33())
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_bc6881a8b4aa.fn_t2p_rt_electron_menu_order_ts_jsMenuEach_d62281a65a(state, value_32, value_35)
            with _roots.heap.statement_context:
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
