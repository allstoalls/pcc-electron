# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6 = False
def fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6, unit_3f8271ac03cf, unit_978244ecfe9e, unit_ac2a4879f67a, unit_afafec92a2a5, unit_c5fed1039dd5, unit_f352d4d30781
    if not _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6:
        from pcc_electron.runtime.units.runtime_source import electron_path_metadata_51428a3807 as unit_3f8271ac03cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source import electron_main_metadata_5cbf3b28a1 as unit_f352d4d30781
        _linked_fn_t2p_rt_electron_path_ts_jsElectronPathBi_55f89d5ba6 = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2 == "delimiter"
        if value_3:
            value_4 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
            value_5 = value_4 != "macos"
            if value_5:
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron path.delimiter requires its qualified executing platform", True)
                return value_6
            else:
                pass
            value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, ":", True)
            return value_7
        else:
            pass
        value_8 = local_t2p_l0_f2d30b3280_0
        value_9 = value_8 == "join"
        if value_9:
            value_10 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
            value_11 = value_10 != "macos"
            if value_11:
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron path.join requires its qualified executing platform", True)
                return value_12
            else:
                pass
            value_13 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a
            value_13 = value_13._value if not value_13._state else value_13.get()
            value_14 = value_13.tag
            value_15 = value_14 == 0
            if value_15:
                value_16 = unit_f352d4d30781.fn_t2p_rt_electron_main_metadata_ts_jsMainC_b340404dd5(state, "join", True)
                local_t2p_l1_135d58562b_16 = value_16
                value_18 = local_t2p_l1_135d58562b_16
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                value_21 = local_t2p_l1_135d58562b_16
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21._value if not value_21._state else value_21.get()
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = local_t2p_l1_135d58562b_16
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                value_27 = local_t2p_l0_f2d30b3280_0
                value_28 = _Cell(value_27)
                def value_29(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_30 = capture0._value if not capture0._state else capture0.get()
                        value_31 = _Cell(value_30)
                        return value_29(value_31)
                    return _Function(fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5, invoke, clone, state._function_code(fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5), (state, capture0,))
                value_32 = value_29(value_28)
                value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_20, value_23, value_26, False, True, value_32, True)
                state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a.value = value_33
                value_34 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a
                value_34 = value_34._value if not value_34._state else value_34.get()
                value_35 = value_34.tag
                value_36 = value_35 == 7
                if value_36:
                    value_37 = None
                    try:
                        value_39 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a
                        value_39 = value_39._value if not value_39._state else value_39.get()
                        if value_39.tag != 7:
                            raise PortableFault(1, None)
                        value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40._value if not value_40._state else value_40.get()
                        value_38 = value_41
                    except PortableFault as value_42:
                        value_37 = value_42
                        value_38 = None
                    if value_37 is not None:
                        raise value_37
                    value_38._cell(2).value = "node:path.join requires its original nonconstructor diagnostic"
                else:
                    pass
            else:
                pass
            value_43 = state.global_t2p_rt_electron_path_ts_joinValue_528____6cbecf089a
            value_43 = value_43._value if not value_43._state else value_43.get()
            return value_43
        else:
            pass
        value_44 = local_t2p_l0_f2d30b3280_0
        value_45 = value_44 != "dirname"
        if value_45:
            value_46 = local_t2p_l0_f2d30b3280_0
            value_47 = "t2p: Electron path export needs its source runtime: " + value_46
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_47, True)
            return value_48
        else:
            pass
        value_49 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
        value_50 = value_49 != "macos"
        if value_50:
            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron dirname requires its qualified executing platform", True)
            return value_51
        else:
            pass
        value_52 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = value_52.tag
        value_54 = value_53 == 0
        if value_54:
            value_55 = state.global_t2p_rt_electron_path_metadata_ts_electro_cbfafc6989
            value_55 = value_55._value if not value_55._state else value_55.get()
            local_t2p_l2_2f5406a576_55 = value_55
            value_57 = local_t2p_l2_2f5406a576_55
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
            value_60 = local_t2p_l2_2f5406a576_55
            if value_60 is None:
                raise PortableFault(1, None)
            value_61 = value_60._value if not value_60._state else value_60.get()
            value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
            value_63 = local_t2p_l2_2f5406a576_55
            if value_63 is None:
                raise PortableFault(1, None)
            value_64 = value_63._value if not value_63._state else value_63.get()
            value_65 = (value_64._fields[3].get() if value_64._addressed & (1 << 3) else value_64._fields[3])
            value_66 = local_t2p_l2_2f5406a576_55
            if value_66 is None:
                raise PortableFault(1, None)
            value_67 = value_66._value if not value_66._state else value_66.get()
            value_68 = (value_67._fields[4].get() if value_67._addressed & (1 << 4) else value_67._fields[4])
            value_69 = local_t2p_l0_f2d30b3280_0
            value_70 = _Cell(value_69)
            def value_71(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_72 = capture0._value if not capture0._state else capture0.get()
                    value_73 = _Cell(value_72)
                    return value_71(value_73)
                return _Function(fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821, invoke, clone, state._function_code(fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821), (state, capture0,))
            value_74 = value_71(value_70)
            value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_59, value_62, value_65, value_68, True, value_74, True)
            state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b.value = value_75
            value_76 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b
            value_76 = value_76._value if not value_76._state else value_76.get()
            value_77 = value_76.tag
            value_78 = value_77 == 7
            if value_78:
                value_79 = None
                try:
                    value_81 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b
                    value_81 = value_81._value if not value_81._state else value_81.get()
                    if value_81.tag != 7:
                        raise PortableFault(1, None)
                    value_82 = (value_81._payload[0] if type(value_81._payload) is tuple else value_81._payload[0].get())
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82._value if not value_82._state else value_82.get()
                    value_80 = value_83
                except PortableFault as value_84:
                    value_79 = value_84
                    value_80 = None
                if value_79 is not None:
                    raise value_79
                value_80._cell(2).value = "node:path.dirname requires its original nonconstructor diagnostic"
            else:
                pass
        else:
            pass
        value_85 = state.global_t2p_rt_electron_path_ts_dirnameValue_489_568c5b076b
        value_85 = value_85._value if not value_85._state else value_85.get()
        return value_85
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5 = False
def fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l7_cf2c831fd4_4 = local_t2p_l7_cf2c831fd4_4._value if not local_t2p_l7_cf2c831fd4_4._state else local_t2p_l7_cf2c831fd4_4.get()
    global _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5, unit_c1eb4adb27b5
    if not _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c1eb4adb27b5
        _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_12_5feae08dd5 = True
    try:
        value_6 = local_t2p_l3_4724bf89c3_0
        value_7 = local_t2p_l7_cf2c831fd4_4
        value_8 = unit_c1eb4adb27b5.fn_t2p_rt_node_path_ts_jsNodePathCall_4537__12f335e65a(state, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821 = False
def fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821"
    if not _by_value:
        local_t2p_l8_73d7c64049_0 = local_t2p_l8_73d7c64049_0._value if not local_t2p_l8_73d7c64049_0._state else local_t2p_l8_73d7c64049_0.get()
        local_t2p_l12_ce5cecb714_4 = local_t2p_l12_ce5cecb714_4._value if not local_t2p_l12_ce5cecb714_4._state else local_t2p_l12_ce5cecb714_4.get()
    global _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821, unit_c1eb4adb27b5
    if not _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821:
        from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c1eb4adb27b5
        _linked_fn_t2p_rt_electron_path_ts_t2p_static_fn_19_76abc55821 = True
    try:
        value_6 = local_t2p_l8_73d7c64049_0
        value_7 = local_t2p_l12_ce5cecb714_4
        value_8 = unit_c1eb4adb27b5.fn_t2p_rt_node_path_ts_jsNodePathCall_4537__12f335e65a(state, value_6, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c = False
def fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c(state):
    "Generated function: fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c"
    global _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_path_ts_dirnameValue_489_63fdb3b45c = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c = False
def fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c(state):
    "Generated function: fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c"
    global _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_path_ts_joinValue_528____19f6e9518c = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
