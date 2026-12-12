# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05 = False
def fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05"
    global _linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p: Electron Menu requires its native desktop host")
                _roots.operands[-1].append(value_1)
                value_2 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_1)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50(state, local_t2p_l13131_79d2468275_0) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_b953b98a50"
    with state._heap.frame(state, (local_t2p_l13131_79d2468275_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _roots.operands[-1].append(value_2)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_23_4716889945"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465(state, local_t2p_l13137_5966c2e2ce_0, local_t2p_l13138_767e9d00d2_1, local_t2p_l13139_9ff340d076_2) -> bool:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_b8e07e4465"
    with state._heap.frame(state, (local_t2p_l13137_5966c2e2ce_0, local_t2p_l13138_767e9d00d2_1, local_t2p_l13139_9ff340d076_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = fn_t2p_rt_electron_menu_ts_missing_2071____3cb1c2ac05(state)
                _roots.operands[-1].append(value_4)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788(state, local_t2p_l13156_080bb3fe1d_0, local_t2p_l13157_7bbc8a96bc_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_47_56235ce788 = True
    with state._heap.frame(state, (local_t2p_l13156_080bb3fe1d_0, local_t2p_l13157_7bbc8a96bc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13156_080bb3fe1d_0.get()
                        _roots.operands[-1].append(value_3)
                        if value_3 is None:
                            raise PortableFault(1, None)
                        value_4 = value_3.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = local_t2p_l13157_7bbc8a96bc_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_7, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("checked")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_12, value_15], 2))
                        local_t2p_l13158_a914d7788d_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l13158_a914d7788d_16)
                    value_19 = _roots.keep(value_18)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea(state, local_t2p_l13166_90cb8a920c_0, local_t2p_l13167_1a0ed0420f_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_76_62f115d3ea"
    with state._heap.frame(state, (local_t2p_l13166_90cb8a920c_0, local_t2p_l13167_1a0ed0420f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l13166_90cb8a920c_0.get()
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        value_5 = _Cell(value_4)
                        value_6 = local_t2p_l13167_1a0ed0420f_1.get()
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        value_8 = _Cell(value_7)
                        value_9 = _Vector([value_5, value_8], 2)
                        local_t2p_l13168_8be94699f5_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l13168_8be94699f5_9)
                    value_12 = _roots.keep(value_11)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73(state, local_t2p_l13253_b0f9de3c1a_0, local_t2p_l13254_f492b81c59_1, local_t2p_l13255_e6d70fa38c_2) -> None:
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73, unit_232313f05355, unit_42844f8c6129, unit_628c875e6a60
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_e as unit_42844f8c6129
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_5ab00a2a73 = True
    with state._heap.frame(state, (local_t2p_l13253_b0f9de3c1a_0, local_t2p_l13254_f492b81c59_1, local_t2p_l13255_e6d70fa38c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13255_e6d70fa38c_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13254_f492b81c59_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_6, value_9)
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l13253_b0f9de3c1a_0.get()
                        _roots.operands[-1].append(value_12)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = (value_13._fields[8].get() if value_13._addressed & (1 << 8) else value_13._fields[8])
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("set")
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l13255_e6d70fa38c_2.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        def value_21(capture0):
                            def invoke():
                                return unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39(state, capture0)
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                                value_24 = _Cell(value_23)
                                return value_21(value_24)
                            return _Function(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39, invoke, clone, state._function_code(unit_42844f8c6129.fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_b357dadd39), (state, capture0,))
                        value_25 = _roots.keep(value_21(value_20))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_16, value_17, value_26)
                        _roots.operands[-1].append(value_27)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4(state, local_t2p_l13266_256ad9e2d7_0, local_t2p_l13267_cc343e080b_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_e8bff3dcf4 = True
    with state._heap.frame(state, (local_t2p_l13266_256ad9e2d7_0, local_t2p_l13267_cc343e080b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13266_256ad9e2d7_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13267_cc343e080b_1.get()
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
                        value_12 = local_t2p_l13267_cc343e080b_1.get()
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
                        value_18 = local_t2p_l13267_cc343e080b_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("submenu")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_5, value_11, value_17, value_23], 4))
                        local_t2p_l13268_2cb6e4906a_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l13268_2cb6e4906a_24)
                    value_27 = _roots.keep(value_26)
                _roots.operands[0].append(value_27)
                return value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160(state, local_t2p_l13366_2cef40ee77_0):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160, unit_0b1c3bff8510, unit_6d494b0c8e2e
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_d as unit_0b1c3bff8510
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_a as unit_6d494b0c8e2e
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_25_ced47cc160 = True
    with state._heap.frame(state, (local_t2p_l13366_2cef40ee77_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = _Cell("")
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(1.0)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("t=>t.id===e")
                        _roots.operands[-1].append(value_4)
                        value_5 = local_t2p_l13366_2cef40ee77_0.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        def value_8(capture0):
                            def invoke(argument1, argument2):
                                return unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_9 = capture0.get()
                                value_10 = _storage._copy_37f69ecb266d05(value_9, True)
                                value_11 = _Cell(value_10)
                                return value_8(value_11)
                            return _Function(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95, invoke, clone, state._function_code(unit_0b1c3bff8510.fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_708a1abb95), (state, capture0,))
                        value_12 = _roots.keep(value_8(value_7))
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_6d494b0c8e2e.fn_t2p_rt_electron_menu_ts_fn_3268____bc4f04e9a2(state, value_2, value_3, value_4, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l13367_f7d9d556ea_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l13367_f7d9d556ea_16)
                    value_19 = _roots.keep(value_18)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10(state, local_t2p_l13382_b30807a377_0, local_t2p_l13383_842c319786_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_26_778af9ed10 = True
    with state._heap.frame(state, (local_t2p_l13382_b30807a377_0, local_t2p_l13383_842c319786_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13382_b30807a377_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("groupsMap")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = local_t2p_l13383_842c319786_1.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_8, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(0.0)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_13, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(True)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_16, value_19], 2))
                        local_t2p_l13384_773cefca3d_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l13384_773cefca3d_20)
                    value_23 = _roots.keep(value_22)
                _roots.operands[0].append(value_23)
                return value_23
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94(state, local_t2p_l13416_b4cd2cb345_0, local_t2p_l13417_1b6b9813d6_1, local_t2p_l13418_75d10482f9_2, local_t2p_l13419_c746323feb_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94, unit_94fcf8ebe408
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_a5ebe78f94 = True
    with state._heap.frame(state, (local_t2p_l13416_b4cd2cb345_0, local_t2p_l13417_1b6b9813d6_1, local_t2p_l13418_75d10482f9_2, local_t2p_l13419_c746323feb_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13416_b4cd2cb345_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l13418_75d10482f9_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13417_1b6b9813d6_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l13419_c746323feb_3.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_commandProperty__9174262fb3(state, value_6, value_9, value_11, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value
