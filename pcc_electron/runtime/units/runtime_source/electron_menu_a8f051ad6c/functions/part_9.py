# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd(state):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_11_3bc32801fd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("acceleratorWorksWhenHidden")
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
                        local_t2p_l13198_c22c54ae0a_7 = _roots.bind(_Cell(value_7))
                    value_9 = _roots.keep(local_t2p_l13198_c22c54ae0a_7)
                    value_10 = _roots.keep(value_9)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded(state, local_t2p_l13263_ded7ab5c33_0, local_t2p_l13264_38aba6b3fd_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_16_ba0590fded = True
    with state._heap.frame(state, (local_t2p_l13263_ded7ab5c33_0, local_t2p_l13264_38aba6b3fd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13263_ded7ab5c33_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13264_38aba6b3fd_1.get()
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
                        value_12 = local_t2p_l13264_38aba6b3fd_1.get()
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
                        value_18 = local_t2p_l13264_38aba6b3fd_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("groupId")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_20, value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_5, value_11, value_17, value_23], 4))
                        local_t2p_l13265_d543e8b5b7_24 = _roots.bind(_Cell(value_24))
                    value_26 = _roots.keep(local_t2p_l13265_d543e8b5b7_24)
                    value_27 = _roots.keep(value_26)
                _roots.operands[0].append(value_27)
                return value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d(state, local_t2p_l13272_fd0d561bee_0, local_t2p_l13273_0e390956b6_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_dd5140c17d = True
    with state._heap.frame(state, (local_t2p_l13272_fd0d561bee_0, local_t2p_l13273_0e390956b6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13272_fd0d561bee_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13273_0e390956b6_1.get()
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
                        value_12 = local_t2p_l13273_0e390956b6_1.get()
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
                        local_t2p_l13274_4aa5936d21_18 = _roots.bind(_Cell(value_18))
                    value_20 = _roots.keep(local_t2p_l13274_4aa5936d21_18)
                    value_21 = _roots.keep(value_20)
                _roots.operands[0].append(value_21)
                return value_21
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77(state, local_t2p_l13283_89eeca1633_0, local_t2p_l13284_ceee2d94cb_1):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_17_454db2ef77 = True
    with state._heap.frame(state, (local_t2p_l13283_89eeca1633_0, local_t2p_l13284_ceee2d94cb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l13283_89eeca1633_0.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = local_t2p_l13284_ceee2d94cb_1.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("icon")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _roots.keep(_Vector([value_5, value_11], 2))
                        local_t2p_l13285_c06cb13176_12 = _roots.bind(_Cell(value_12))
                    value_14 = _roots.keep(local_t2p_l13285_c06cb13176_12)
                    value_15 = _roots.keep(value_14)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376 = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376(state, local_t2p_l13319_66e9009f24_0, local_t2p_l13320_9e54179e77_1, local_t2p_l13321_3304c73842_2, local_t2p_l13322_4f2d4d6bb1_3):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376, unit_a3f5c78ce292, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_22_c0e2637376 = True
    with state._heap.frame(state, (local_t2p_l13319_66e9009f24_0, local_t2p_l13320_9e54179e77_1, local_t2p_l13321_3304c73842_2, local_t2p_l13322_4f2d4d6bb1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l13319_66e9009f24_0.get()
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
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.invoke()
                _roots.operands[-1].append(value_10)
                local_t2p_l13323_5b0835680c_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l13320_9e54179e77_1.get()
                value_13 = value_12 == "appmenu"
                if value_13:
                    try:
                        value_14 = local_t2p_l13323_5b0835680c_10.get()
                        value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                        _roots.operands[0].append(value_15)
                        return value_15
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l13320_9e54179e77_1.get()
                value_17 = value_16 == "about"
                if value_17:
                    value_18 = "About "
                else:
                    value_19 = local_t2p_l13320_9e54179e77_1.get()
                    value_20 = value_19 == "hide"
                    if value_20:
                        value_21 = "Hide "
                    else:
                        value_21 = "Quit "
                    value_18 = value_21
                value_22 = local_t2p_l13323_5b0835680c_10.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_24)
                value_26 = value_18 + value_25
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_27)
                _roots.operands[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f = False
def fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f(state, local_t2p_l13411_85078de97b_0, local_t2p_l13412_2f8d2c74b0_1, local_t2p_l13413_39296010c1_2):
    "Generated function: fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f"
    global _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f, unit_628c875e6a60, unit_7d7329cf44ae, unit_8bbb157562b1, unit_978244ecfe9e, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f:
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_5 as unit_628c875e6a60
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_4 as unit_7d7329cf44ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_menu_ts_t2p_static_fn_27_18e5bf764f = True
    with state._heap.frame(state, (local_t2p_l13411_85078de97b_0, local_t2p_l13412_2f8d2c74b0_1, local_t2p_l13413_39296010c1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l13412_2f8d2c74b0_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("commandsMap")
                _roots.operands[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l13413_39296010c1_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(1.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_9, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l13414_b568b95cfa_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l13414_b568b95cfa_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_19)
                if value_20:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l13411_85078de97b_0.get()
                            _roots.operands[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = (value_22._fields[4].get() if value_22._addressed & (1 << 4) else value_22._fields[4])
                            _roots.operands[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                            _roots.operands[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.invoke()
                            _roots.operands[-1].append(value_26)
                            local_t2p_l13415_1531f46d7e_26 = _roots.bind(_Cell(value_26))
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l13414_b568b95cfa_15.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell("click")
                            _roots.operands[-1].append(value_31)
                            value_32 = local_t2p_l13411_85078de97b_0.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = local_t2p_l13413_39296010c1_2.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = local_t2p_l13415_1531f46d7e_26.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            def value_39(capture0, capture1, capture2):
                                def invoke():
                                    return unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece(state, capture0, capture1, capture2)
                                def clone():
                                    value_40 = capture0.get()
                                    value_41 = _Cell(value_40)
                                    value_42 = capture1.get()
                                    value_43 = _Cell(value_42)
                                    value_44 = capture2.get()
                                    value_45 = _storage._copy_37f69ecb266d05(value_44, True)
                                    value_46 = _Cell(value_45)
                                    return value_39(value_41, value_43, value_46)
                                return _Function(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece, invoke, clone, state._function_code(unit_7d7329cf44ae.fn_t2p_rt_electron_menu_ts_t2p_static_fn_28_00a630fece), (state, capture0, capture1, capture2,))
                            value_47 = _roots.keep(value_39(value_33, value_35, value_38))
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_628c875e6a60.fn_t2p_rt_electron_menu_ts_invokeMethod_264_23a1dcc273(state, value_30, value_31, value_48)
                            _roots.operands[-1].append(value_49)
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
