# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58 = False
def fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, local_t2p_l11080_25cb45869c_0, local_t2p_l11081_be37285e1b_1):
    "Generated function: fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58"
    global _linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58, unit_6ec0dbd18efc, unit_73e301235121
    if not _linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58 = True
    with state._heap.frame(state, (local_t2p_l11080_25cb45869c_0, local_t2p_l11081_be37285e1b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11082_c2afec0379_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l11082_c2afec0379_2
                            value_5 = state.global_t2p_rt_electron_session_native_ts_method_f9265a4271.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            _roots.heap.poll()
                        if not value_11:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_12 = state.global_t2p_rt_electron_session_native_ts_method_f9265a4271.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l11082_c2afec0379_2
                                value_15 = _roots.keep(value_14)
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                value_20 = local_t2p_l11080_25cb45869c_0.get()
                                value_21 = value_19 == value_20
                                if value_21:
                                    with _roots.heap.statement_context:
                                        value_22 = state.global_t2p_rt_electron_session_native_ts_method_f9265a4271.get()
                                        _roots.operands[-1].append(value_22)
                                        if value_22 is None:
                                            raise PortableFault(1, None)
                                        value_23 = value_22.get()
                                        _roots.operands[-1].append(value_23)
                                        value_24 = local_t2p_l11082_c2afec0379_2
                                        value_25 = _roots.keep(value_24)
                                        if math.isnan(value_25):
                                            value_25 = 0
                                        elif math.isinf(value_25):
                                            value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                        else:
                                            value_25 = int(value_25)
                                        value_26 = int(value_25) & ((1 << 64) - 1)
                                        if value_26 < 0 or value_26 >= len(value_23.cells):
                                            raise PortableFault(1, None)
                                        value_27 = value_23.cells[value_26].get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = _Cell(value_27)
                                        _roots.operands[-1].append(value_28)
                                        value_29 = local_t2p_l11081_be37285e1b_1.get()
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_28, value_30)
                                        _roots.operands[-1].append(value_31)
                                        _roots.operands[0].append(value_31)
                                        return value_31
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_32 = local_t2p_l11082_c2afec0379_2
                                value_33 = value_32 + 1.0
                                local_t2p_l11082_c2afec0379_2 = value_33
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_34 = local_t2p_l11080_25cb45869c_0.get()
                value_35 = "t2p: missing Electron session callable metadata for " + value_34
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_session_native_ts_jsSess_4db1198d14(state, local_t2p_l11083_cc0b753c61_0):
    "Generated function: fn_t2p_rt_electron_session_native_ts_jsSess_4db1198d14"
    with state._heap.frame(state, (local_t2p_l11083_cc0b753c61_0,)) as _roots:
        try:
            try:
                local_t2p_l11084_3f233e93fe_1 = _roots.bind(_Cell(False))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_3 = _Cell("Native.reply")
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l11083_cc0b753c61_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _roots.keep(local_t2p_l11084_3f233e93fe_1)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = value_9.clone() if value_9 is not None else None
                        value_11 = _Cell(value_10)
                        value_12 = capture1.get()
                        value_13 = _Cell(value_12)
                        return value_8(value_11, value_13)
                    return _Function(fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf, invoke, clone, state._function_code(fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf), (state, capture0, capture1,))
                value_14 = _roots.keep(value_8(value_5, value_7))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_3, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4 = False
def fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, local_t2p_l11085_9a77cf42d7_0, local_t2p_l11086_b91753d4ae_1, local_t2p_l11087_1b9ee65861_2) -> None:
    "Generated function: fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4"
    global _linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4, unit_232313f05355, unit_6ec0dbd18efc, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4 = True
    with state._heap.frame(state, (local_t2p_l11085_9a77cf42d7_0, local_t2p_l11086_b91753d4ae_1, local_t2p_l11087_1b9ee65861_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11088_b0ef432f45_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l11088_b0ef432f45_3
                            value_6 = state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            _roots.heap.poll()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_13 = state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2.get()
                                    if value_13 is None:
                                        raise PortableFault(1, None)
                                    value_14 = value_13.get()
                                    value_15 = local_t2p_l11088_b0ef432f45_3
                                    value_16 = value_15
                                    if math.isnan(value_16):
                                        value_16 = 0
                                    elif math.isinf(value_16):
                                        value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                                    else:
                                        value_16 = int(value_16)
                                    value_17 = int(value_16) & ((1 << 64) - 1)
                                    if value_17 < 0 or value_17 >= len(value_14.cells):
                                        raise PortableFault(1, None)
                                    value_18 = value_14.cells[value_17].get()
                                    local_t2p_l11089_c120bb55a6_18 = _roots.bind(_Cell(value_18))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_20 = local_t2p_l11089_c120bb55a6_18.get()
                                    _roots.operands[-1].append(value_20)
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    _roots.operands[-1].append(value_21)
                                    value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                    value_23 = local_t2p_l11086_b91753d4ae_1.get()
                                    value_24 = value_22 != value_23
                                    if value_24:
                                        def value_25():
                                            nonlocal local_t2p_l11088_b0ef432f45_3
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_25()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_26 = local_t2p_l11089_c120bb55a6_18.get()
                                    _roots.operands[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _roots.operands[-1].append(value_27)
                                    value_28 = (value_27._fields[5].get() if value_27._addressed & (1 << 5) else value_27._fields[5])
                                    if value_28:
                                        def value_29():
                                            nonlocal local_t2p_l11088_b0ef432f45_3
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_30 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_30)
                                                    if value_30 is None:
                                                        raise PortableFault(1, None)
                                                    value_31 = value_30.get()
                                                    _roots.operands[-1].append(value_31)
                                                    value_32 = (value_31._fields[7].get() if value_31._addressed & (1 << 7) else value_31._fields[7])
                                                    if value_32:
                                                        value_34 = local_t2p_l11087_1b9ee65861_2.get()
                                                        _roots.operands[-1].append(value_34)
                                                        value_35 = local_t2p_l11089_c120bb55a6_18.get()
                                                        _roots.operands[-1].append(value_35)
                                                        if value_35 is None:
                                                            raise PortableFault(1, None)
                                                        value_36 = value_35.get()
                                                        _roots.operands[-1].append(value_36)
                                                        value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                                                        value_38 = value_37 + ".get"
                                                        if value_34 is None:
                                                            raise PortableFault(1, None)
                                                        value_39 = value_34.invoke(value_38)
                                                        _roots.operands[-1].append(value_39)
                                                        value_33 = value_39
                                                    else:
                                                        value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _roots.operands[-1].append(value_40)
                                                        value_33 = value_40
                                                    local_t2p_l11090_ecf1779b1c_40 = _roots.bind(_Cell(value_33))
                                                with _roots.heap.statement_context:
                                                    value_42 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_42)
                                                    if value_42 is None:
                                                        raise PortableFault(1, None)
                                                    value_43 = value_42.get()
                                                    _roots.operands[-1].append(value_43)
                                                    value_44 = (value_43._fields[8].get() if value_43._addressed & (1 << 8) else value_43._fields[8])
                                                    if value_44:
                                                        value_46 = local_t2p_l11087_1b9ee65861_2.get()
                                                        _roots.operands[-1].append(value_46)
                                                        value_47 = local_t2p_l11089_c120bb55a6_18.get()
                                                        _roots.operands[-1].append(value_47)
                                                        if value_47 is None:
                                                            raise PortableFault(1, None)
                                                        value_48 = value_47.get()
                                                        _roots.operands[-1].append(value_48)
                                                        value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                        value_50 = value_49 + ".set"
                                                        if value_46 is None:
                                                            raise PortableFault(1, None)
                                                        value_51 = value_46.invoke(value_50)
                                                        _roots.operands[-1].append(value_51)
                                                        value_45 = value_51
                                                    else:
                                                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                                        _roots.operands[-1].append(value_52)
                                                        value_45 = value_52
                                                    local_t2p_l11091_a317524c89_52 = _roots.bind(_Cell(value_45))
                                                with _roots.heap.statement_context:
                                                    value_54 = local_t2p_l11085_9a77cf42d7_0.get()
                                                    _roots.operands[-1].append(value_54)
                                                    value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                                    _roots.operands[-1].append(value_55)
                                                    value_56 = _Cell(value_55)
                                                    _roots.operands[-1].append(value_56)
                                                    value_57 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_57)
                                                    if value_57 is None:
                                                        raise PortableFault(1, None)
                                                    value_58 = value_57.get()
                                                    _roots.operands[-1].append(value_58)
                                                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                                                    value_60 = _Cell(value_59)
                                                    _roots.operands[-1].append(value_60)
                                                    value_61 = local_t2p_l11090_ecf1779b1c_40.get()
                                                    _roots.operands[-1].append(value_61)
                                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                                    _roots.operands[-1].append(value_62)
                                                    value_63 = _Cell(value_62)
                                                    _roots.operands[-1].append(value_63)
                                                    value_64 = local_t2p_l11091_a317524c89_52.get()
                                                    _roots.operands[-1].append(value_64)
                                                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                                                    _roots.operands[-1].append(value_65)
                                                    value_66 = _Cell(value_65)
                                                    _roots.operands[-1].append(value_66)
                                                    value_67 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_67)
                                                    if value_67 is None:
                                                        raise PortableFault(1, None)
                                                    value_68 = value_67.get()
                                                    _roots.operands[-1].append(value_68)
                                                    value_69 = (value_68._fields[2].get() if value_68._addressed & (1 << 2) else value_68._fields[2])
                                                    value_70 = _Cell(value_69)
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_71)
                                                    if value_71 is None:
                                                        raise PortableFault(1, None)
                                                    value_72 = value_71.get()
                                                    _roots.operands[-1].append(value_72)
                                                    value_73 = (value_72._fields[3].get() if value_72._addressed & (1 << 3) else value_72._fields[3])
                                                    value_74 = _Cell(value_73)
                                                    _roots.operands[-1].append(value_74)
                                                    value_75 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_56, value_60, value_63, value_66, value_70, value_74)
                                        value_29()
                                    else:
                                        def value_76():
                                            nonlocal local_t2p_l11088_b0ef432f45_3
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_77 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_77)
                                                    if value_77 is None:
                                                        raise PortableFault(1, None)
                                                    value_78 = value_77.get()
                                                    _roots.operands[-1].append(value_78)
                                                    value_79 = (value_78._fields[6].get() if value_78._addressed & (1 << 6) else value_78._fields[6])
                                                    value_80 = value_79 == "number"
                                                    if value_80:
                                                        value_82 = local_t2p_l11089_c120bb55a6_18.get()
                                                        _roots.operands[-1].append(value_82)
                                                        if value_82 is None:
                                                            raise PortableFault(1, None)
                                                        value_83 = value_82.get()
                                                        _roots.operands[-1].append(value_83)
                                                        value_84 = (value_83._fields[9].get() if value_83._addressed & (1 << 9) else value_83._fields[9])
                                                        value_85 = _Cell(value_84)
                                                        _roots.operands[-1].append(value_85)
                                                        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_85)
                                                        _roots.operands[-1].append(value_86)
                                                        value_81 = value_86
                                                    else:
                                                        value_87 = local_t2p_l11087_1b9ee65861_2.get()
                                                        _roots.operands[-1].append(value_87)
                                                        value_88 = local_t2p_l11089_c120bb55a6_18.get()
                                                        _roots.operands[-1].append(value_88)
                                                        if value_88 is None:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88.get()
                                                        _roots.operands[-1].append(value_89)
                                                        value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_91 = value_87.invoke(value_90)
                                                        _roots.operands[-1].append(value_91)
                                                        value_81 = value_91
                                                    local_t2p_l11092_f743e1d3e2_91 = _roots.bind(_Cell(value_81))
                                                with _roots.heap.statement_context:
                                                    value_93 = local_t2p_l11085_9a77cf42d7_0.get()
                                                    _roots.operands[-1].append(value_93)
                                                    value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                                                    _roots.operands[-1].append(value_94)
                                                    value_95 = _Cell(value_94)
                                                    _roots.operands[-1].append(value_95)
                                                    value_96 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_96)
                                                    if value_96 is None:
                                                        raise PortableFault(1, None)
                                                    value_97 = value_96.get()
                                                    _roots.operands[-1].append(value_97)
                                                    value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                                                    value_99 = _Cell(value_98)
                                                    _roots.operands[-1].append(value_99)
                                                    value_100 = local_t2p_l11092_f743e1d3e2_91.get()
                                                    _roots.operands[-1].append(value_100)
                                                    value_101 = _storage._copy_37f69ecb266d05(value_100, False)
                                                    _roots.operands[-1].append(value_101)
                                                    value_102 = _Cell(value_101)
                                                    _roots.operands[-1].append(value_102)
                                                    value_103 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_103)
                                                    if value_103 is None:
                                                        raise PortableFault(1, None)
                                                    value_104 = value_103.get()
                                                    _roots.operands[-1].append(value_104)
                                                    value_105 = (value_104._fields[2].get() if value_104._addressed & (1 << 2) else value_104._fields[2])
                                                    value_106 = _Cell(value_105)
                                                    _roots.operands[-1].append(value_106)
                                                    value_107 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_107)
                                                    if value_107 is None:
                                                        raise PortableFault(1, None)
                                                    value_108 = value_107.get()
                                                    _roots.operands[-1].append(value_108)
                                                    value_109 = (value_108._fields[4].get() if value_108._addressed & (1 << 4) else value_108._fields[4])
                                                    value_110 = _Cell(value_109)
                                                    _roots.operands[-1].append(value_110)
                                                    value_111 = local_t2p_l11089_c120bb55a6_18.get()
                                                    _roots.operands[-1].append(value_111)
                                                    if value_111 is None:
                                                        raise PortableFault(1, None)
                                                    value_112 = value_111.get()
                                                    _roots.operands[-1].append(value_112)
                                                    value_113 = (value_112._fields[3].get() if value_112._addressed & (1 << 3) else value_112._fields[3])
                                                    value_114 = _Cell(value_113)
                                                    _roots.operands[-1].append(value_114)
                                                    value_115 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_95, value_99, value_102, value_106, value_110, value_114)
                                        value_76()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_116 = local_t2p_l11088_b0ef432f45_3
                                value_117 = value_116 + 1.0
                                local_t2p_l11088_b0ef432f45_3 = value_117
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf = False
def fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf(state, local_t2p_l11093_f06afa1a29_0, local_t2p_l11094_3bba2d1d31_1, local_t2p_l11095_0652172ced_2, local_t2p_l11096_2fcbd066b8_3, local_t2p_l11097_9369f87c4c_4, local_t2p_l11098_da18395524_5):
    "Generated function: fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf"
    global _linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf = True
    with state._heap.frame(state, (local_t2p_l11093_f06afa1a29_0, local_t2p_l11094_3bba2d1d31_1, local_t2p_l11095_0652172ced_2, local_t2p_l11096_2fcbd066b8_3, local_t2p_l11097_9369f87c4c_4, local_t2p_l11098_da18395524_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l11094_3bba2d1d31_1.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("One-time callback was called more than once")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_9)
                        _roots.operands[-1].append(value_10)
                        _roots.operands[0].append(value_10)
                        return value_10
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l11094_3bba2d1d31_1.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_11.value = True
            with _roots.heap.statement_context:
                value_12 = local_t2p_l11093_f06afa1a29_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l11098_da18395524_5.get()
                _roots.operands[-1].append(value_13)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_14 = value_12.invoke(value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3 = False
def fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3(state):
    "Generated function: fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3"
    global _linked_fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3, unit_7e7b5bdadb17
    if not _linked_fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3:
        from pcc_electron.runtime.units.runtime_source import electron_session_metadata_1e22eea41a as unit_7e7b5bdadb17
        _linked_fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_7e7b5bdadb17.fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_session_native_ts_proper_309a30b043 = False
def fn_t2p_rt_electron_session_native_ts_proper_309a30b043(state):
    "Generated function: fn_t2p_rt_electron_session_native_ts_proper_309a30b043"
    global _linked_fn_t2p_rt_electron_session_native_ts_proper_309a30b043, unit_7e7b5bdadb17
    if not _linked_fn_t2p_rt_electron_session_native_ts_proper_309a30b043:
        from pcc_electron.runtime.units.runtime_source import electron_session_metadata_1e22eea41a as unit_7e7b5bdadb17
        _linked_fn_t2p_rt_electron_session_native_ts_proper_309a30b043 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_7e7b5bdadb17.fn_t2p_rt_electron_session_metadata_ts_jsSe_2a1e439ccf(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_session_native_ts_t2p_u7_d0e8ad0066(state):
    "Generated function: fn_t2p_rt_electron_session_native_ts_t2p_u7_d0e8ad0066"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_session_native_ts_method_8fed5dafd3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_session_native_ts_t2p_u7_7bb0f5ce1c(state):
    "Generated function: fn_t2p_rt_electron_session_native_ts_t2p_u7_7bb0f5ce1c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_electron_session_native_ts_proper_309a30b043(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
