# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58 = False
def fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
    global _linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58 = True
    try:
        local_t2p_l2_2f5406a576_2 = 0.0
        while True:
            value_4 = local_t2p_l2_2f5406a576_2
            value_5 = state.global_t2p_rt_electron_session_native_ts_method_f9265a4271
            value_5 = value_5._value if not value_5._state else value_5.get()
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_4 < value_9
            value_11 = value_10
            if not value_11:
                break
            try:
                value_12 = state.global_t2p_rt_electron_session_native_ts_method_f9265a4271
                value_12 = value_12._value if not value_12._state else value_12.get()
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12._value if not value_12._state else value_12.get()
                value_14 = local_t2p_l2_2f5406a576_2
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_13.cells):
                    raise PortableFault(1, None)
                value_17 = value_13.cells[value_16]
                value_17 = value_17._value if not value_17._state else value_17.get()
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17._value if not value_17._state else value_17.get()
                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                value_20 = local_t2p_l0_f2d30b3280_0
                value_21 = value_19 == value_20
                if value_21:
                    value_22 = state.global_t2p_rt_electron_session_native_ts_method_f9265a4271
                    value_22 = value_22._value if not value_22._state else value_22.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22._value if not value_22._state else value_22.get()
                    value_24 = local_t2p_l2_2f5406a576_2
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_23.cells):
                        raise PortableFault(1, None)
                    value_27 = value_23.cells[value_26]
                    value_27 = value_27._value if not value_27._state else value_27.get()
                    value_28 = local_t2p_l1_135d58562b_1
                    value_29 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_27, value_28, True)
                    return value_29
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_30 = local_t2p_l2_2f5406a576_2
                value_31 = value_30 + 1.0
                local_t2p_l2_2f5406a576_2 = value_31
            except _Continue:
                continue
            except _Break:
                break
        value_32 = local_t2p_l0_f2d30b3280_0
        value_33 = "t2p: missing Electron session callable metadata for " + value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_33, True)
        return value_34
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_session_native_ts_jsSess_4db1198d14(state, local_t2p_l3_4724bf89c3_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_native_ts_jsSess_4db1198d14"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
    try:
        local_t2p_l4_683efe3e44_1 = _Cell(False)
        value_3 = local_t2p_l3_4724bf89c3_0
        value_4 = _Cell(value_3)
        value_5 = local_t2p_l4_683efe3e44_1
        value_6 = _Cell(value_5)
        def value_7(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = value_8.clone() if value_8 is not None else None
                value_10 = _Cell(value_9)
                value_11 = capture1._value if not capture1._state else capture1.get()
                value_12 = _Cell(value_11)
                return value_7(value_10, value_12)
            return _Function(fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf, invoke, clone, state._function_code(fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf), (state, capture0, capture1,))
        value_13 = value_7(value_4, value_6)
        value_14 = fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, "Native.reply", value_13, True)
        return value_14
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4 = False
def fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, local_t2p_l7_cf2c831fd4_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
        local_t2p_l7_cf2c831fd4_2 = local_t2p_l7_cf2c831fd4_2._value if not local_t2p_l7_cf2c831fd4_2._state else local_t2p_l7_cf2c831fd4_2.get()
    global _linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4, unit_6ec0dbd18efc, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4 = True
    try:
        local_t2p_l8_73d7c64049_3 = 0.0
        while True:
            value_5 = local_t2p_l8_73d7c64049_3
            value_6 = state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2
            value_6 = value_6._value if not value_6._state else value_6.get()
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6._value if not value_6._state else value_6.get()
            value_8 = len(value_7.cells)
            value_9 = int(value_8) & ((1 << 64) - 1)
            value_10 = float(value_9)
            value_11 = value_5 < value_10
            value_12 = value_11
            if not value_12:
                break
            try:
                value_13 = state.global_t2p_rt_electron_session_native_ts_proper_8e5f2289b2
                value_13 = value_13._value if not value_13._state else value_13.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13._value if not value_13._state else value_13.get()
                value_15 = local_t2p_l8_73d7c64049_3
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
                value_18 = value_14.cells[value_17]
                value_18 = value_18._value if not value_18._state else value_18.get()
                local_t2p_l9_48b1474cb7_18 = value_18
                value_20 = local_t2p_l9_48b1474cb7_18
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20._value if not value_20._state else value_20.get()
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                value_23 = local_t2p_l6_67104717c4_1
                value_24 = value_22 != value_23
                if value_24:
                    raise _Continue()
                else:
                    pass
                value_25 = local_t2p_l9_48b1474cb7_18
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25._value if not value_25._state else value_25.get()
                value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                if value_27:
                    value_28 = local_t2p_l9_48b1474cb7_18
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[7].get() if value_29._addressed & (1 << 7) else value_29._fields[7])
                    if value_30:
                        value_32 = local_t2p_l7_cf2c831fd4_2
                        value_33 = local_t2p_l9_48b1474cb7_18
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33._value if not value_33._state else value_33.get()
                        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                        value_36 = value_35 + ".get"
                        if value_32 is None:
                            raise PortableFault(1, None)
                        value_37 = value_32.invoke(value_36)
                        value_31 = value_37
                    else:
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        value_31 = value_38
                    local_t2p_l10_bfb1783f2d_38 = value_31
                    value_40 = local_t2p_l9_48b1474cb7_18
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40._value if not value_40._state else value_40.get()
                    value_42 = (value_41._fields[8].get() if value_41._addressed & (1 << 8) else value_41._fields[8])
                    if value_42:
                        value_44 = local_t2p_l7_cf2c831fd4_2
                        value_45 = local_t2p_l9_48b1474cb7_18
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45._value if not value_45._state else value_45.get()
                        value_47 = (value_46._fields[1].get() if value_46._addressed & (1 << 1) else value_46._fields[1])
                        value_48 = value_47 + ".set"
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_49 = value_44.invoke(value_48)
                        value_43 = value_49
                    else:
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        value_43 = value_50
                    local_t2p_l11_3de17e38ad_50 = value_43
                    value_52 = local_t2p_l5_b0cb50bf84_0
                    value_53 = local_t2p_l9_48b1474cb7_18
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                    value_56 = local_t2p_l10_bfb1783f2d_38
                    value_57 = local_t2p_l11_3de17e38ad_50
                    value_58 = local_t2p_l9_48b1474cb7_18
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                    value_61 = local_t2p_l9_48b1474cb7_18
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61._value if not value_61._state else value_61.get()
                    value_63 = (value_62._fields[3].get() if value_62._addressed & (1 << 3) else value_62._fields[3])
                    value_64 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_52, value_55, value_56, value_57, value_60, value_63, True)
                else:
                    value_65 = local_t2p_l9_48b1474cb7_18
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65._value if not value_65._state else value_65.get()
                    value_67 = (value_66._fields[6].get() if value_66._addressed & (1 << 6) else value_66._fields[6])
                    value_68 = value_67 == "number"
                    if value_68:
                        value_70 = local_t2p_l9_48b1474cb7_18
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70._value if not value_70._state else value_70.get()
                        value_72 = (value_71._fields[9].get() if value_71._addressed & (1 << 9) else value_71._fields[9])
                        value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_72, True)
                        value_69 = value_73
                    else:
                        value_74 = local_t2p_l7_cf2c831fd4_2
                        value_75 = local_t2p_l9_48b1474cb7_18
                        if value_75 is None:
                            raise PortableFault(1, None)
                        value_76 = value_75._value if not value_75._state else value_75.get()
                        value_77 = (value_76._fields[1].get() if value_76._addressed & (1 << 1) else value_76._fields[1])
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_78 = value_74.invoke(value_77)
                        value_69 = value_78
                    local_t2p_l12_ce5cecb714_78 = value_69
                    value_80 = local_t2p_l5_b0cb50bf84_0
                    value_81 = local_t2p_l9_48b1474cb7_18
                    if value_81 is None:
                        raise PortableFault(1, None)
                    value_82 = value_81._value if not value_81._state else value_81.get()
                    value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                    value_84 = local_t2p_l12_ce5cecb714_78
                    value_85 = local_t2p_l9_48b1474cb7_18
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85._value if not value_85._state else value_85.get()
                    value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                    value_88 = local_t2p_l9_48b1474cb7_18
                    if value_88 is None:
                        raise PortableFault(1, None)
                    value_89 = value_88._value if not value_88._state else value_88.get()
                    value_90 = (value_89._fields[4].get() if value_89._addressed & (1 << 4) else value_89._fields[4])
                    value_91 = local_t2p_l9_48b1474cb7_18
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = (value_92._fields[3].get() if value_92._addressed & (1 << 3) else value_92._fields[3])
                    value_94 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_80, value_83, value_84, value_87, value_90, value_93, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_95 = local_t2p_l8_73d7c64049_3
                value_96 = value_95 + 1.0
                local_t2p_l8_73d7c64049_3 = value_96
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf = False
def fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l16_0ee134e0ea_3, local_t2p_l17_abcbcd630c_4, local_t2p_l18_8601e4b9fd_5, _by_value=False):
    "Generated function: fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
        local_t2p_l18_8601e4b9fd_5 = local_t2p_l18_8601e4b9fd_5._value if not local_t2p_l18_8601e4b9fd_5._state else local_t2p_l18_8601e4b9fd_5.get()
    global _linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_session_native_ts_t2p_st_5f88d2c2cf = True
    try:
        value_7 = local_t2p_l14_1e0578a88a_1
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        if value_8:
            value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, "One-time callback was called more than once", True)
            return value_9
        else:
            pass
        value_10 = local_t2p_l14_1e0578a88a_1
        if value_10 is None:
            raise PortableFault(1, None)
        value_10._value = True
        value_10._state = 0
        value_11 = local_t2p_l13_7c5e0b83ce_0
        value_12 = local_t2p_l18_8601e4b9fd_5
        if value_11 is None:
            raise PortableFault(1, None)
        value_13 = value_11.invoke(value_12)
        return value_13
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
    try:
        value_1 = unit_7e7b5bdadb17.fn_t2p_rt_electron_session_metadata_ts_jsSe_087bc910b5(state)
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
    try:
        value_1 = unit_7e7b5bdadb17.fn_t2p_rt_electron_session_metadata_ts_jsSe_2a1e439ccf(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
