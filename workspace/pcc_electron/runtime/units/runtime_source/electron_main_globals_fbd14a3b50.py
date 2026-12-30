# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082 = False
def fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082(state, local_t2p_l0_f2d30b3280_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082 = True
    try:
        value_2 = state.global_t2p_rt_electron_main_globals_ts_wrapperT_c39f181136
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = local_t2p_l0_f2d30b3280_0
        value_4 = _Cell(value_3)
        def value_5(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_6 = capture0._value if not capture0._state else capture0.get()
                value_7 = _Cell(value_6)
                return value_5(value_7)
            return _Function(fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7, invoke, clone, state._function_code(fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7), (state, capture0,))
        value_8 = value_5(value_4)
        value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, value_2, True, True, value_8, True)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51 = False
def fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51(state, local_t2p_l1_135d58562b_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51, unit_2c6c4e2fd794
    if not _linked_fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51:
        from pcc_electron.runtime.units.runtime_source import electron_main_process_14eaa25968 as unit_2c6c4e2fd794
        _linked_fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51 = True
    try:
        value_2 = local_t2p_l1_135d58562b_0
        value_3 = value_2 == "process"
        if value_3:
            value_4 = unit_2c6c4e2fd794.fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state)
            return value_4
        else:
            pass
        value_5 = local_t2p_l1_135d58562b_0
        value_6 = value_5 == "setTimeout"
        if value_6:
            value_7 = state.global_t2p_rt_electron_main_globals_ts_setTimeo_88f072a41a
            value_7 = value_7._value if not value_7._state else value_7.get()
            value_8 = value_7.tag
            value_9 = value_8 == 0
            if value_9:
                value_10 = local_t2p_l1_135d58562b_0
                value_11 = fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082(state, value_10, True)
                state.global_t2p_rt_electron_main_globals_ts_setTimeo_88f072a41a.value = value_11
            else:
                pass
            value_12 = state.global_t2p_rt_electron_main_globals_ts_setTimeo_88f072a41a
            value_12 = value_12._value if not value_12._state else value_12.get()
            return value_12
        else:
            pass
        value_13 = local_t2p_l1_135d58562b_0
        value_14 = value_13 == "setInterval"
        if value_14:
            value_15 = state.global_t2p_rt_electron_main_globals_ts_setInter_c7a5f09170
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = value_15.tag
            value_17 = value_16 == 0
            if value_17:
                value_18 = local_t2p_l1_135d58562b_0
                value_19 = fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082(state, value_18, True)
                state.global_t2p_rt_electron_main_globals_ts_setInter_c7a5f09170.value = value_19
            else:
                pass
            value_20 = state.global_t2p_rt_electron_main_globals_ts_setInter_c7a5f09170
            value_20 = value_20._value if not value_20._state else value_20.get()
            return value_20
        else:
            pass
        value_21 = state.global_t2p_rt_electron_main_globals_ts_setImmed_a7182797a5
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = value_21.tag
        value_23 = value_22 == 0
        if value_23:
            value_24 = local_t2p_l1_135d58562b_0
            value_25 = fn_t2p_rt_electron_main_globals_ts_wrapper__c96ed9d082(state, value_24, True)
            state.global_t2p_rt_electron_main_globals_ts_setImmed_a7182797a5.value = value_25
        else:
            pass
        value_26 = state.global_t2p_rt_electron_main_globals_ts_setImmed_a7182797a5
        value_26 = value_26._value if not value_26._state else value_26.get()
        return value_26
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9 = False
def fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9"
    global _linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9, unit_85c028eaea59, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9:
        from pcc_node_runtime.runtime.units.runtime_source import node_global_installation_72added7b0 as unit_85c028eaea59
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9 = True
    try:
        def value_1():
            def invoke(argument0):
                return fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51(state, _Cell(argument0))
            def clone():
                return value_1()
            return _Function(fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51, invoke, clone, state._function_code(fn_t2p_rt_electron_main_globals_ts_mainValu_868564dd51), (state, ))
        value_2 = value_1()
        value_3 = unit_85c028eaea59.fn_t2p_rt_node_global_installation_ts_jsSel_77767986af(state, value_2, True)
        local_t2p_l2_2f5406a576_3 = value_3
        value_5 = local_t2p_l2_2f5406a576_3
        value_6 = value_5.tag
        value_7 = value_6 != 0
        if value_7:
            value_8 = local_t2p_l2_2f5406a576_3
            return value_8
        else:
            pass
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalObject_4444____3334c9707a(state)
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_4e354076c0 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_4e354076c0(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_4e354076c0"
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_4e354076c0, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_4e354076c0:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_4e354076c0 = True
    try:
        value_1 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_2 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalObject_4444____3334c9707a(state)
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_72b7b4a98a = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_72b7b4a98a(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_72b7b4a98a"
    if not _by_value:
        local_t2p_l3_4724bf89c3_0 = local_t2p_l3_4724bf89c3_0._value if not local_t2p_l3_4724bf89c3_0._state else local_t2p_l3_4724bf89c3_0.get()
        local_t2p_l4_683efe3e44_1 = local_t2p_l4_683efe3e44_1._value if not local_t2p_l4_683efe3e44_1._state else local_t2p_l4_683efe3e44_1.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_72b7b4a98a, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_72b7b4a98a:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_72b7b4a98a = True
    try:
        value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_4 = local_t2p_l3_4724bf89c3_0
        value_5 = local_t2p_l4_683efe3e44_1
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalResolve_4730___b48fe24100(state, value_4, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_66cbc4a957 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_66cbc4a957(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_66cbc4a957"
    if not _by_value:
        local_t2p_l5_b0cb50bf84_0 = local_t2p_l5_b0cb50bf84_0._value if not local_t2p_l5_b0cb50bf84_0._state else local_t2p_l5_b0cb50bf84_0.get()
        local_t2p_l6_67104717c4_1 = local_t2p_l6_67104717c4_1._value if not local_t2p_l6_67104717c4_1._state else local_t2p_l6_67104717c4_1.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_66cbc4a957, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_66cbc4a957:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_66cbc4a957 = True
    try:
        value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_4 = local_t2p_l5_b0cb50bf84_0
        value_5 = local_t2p_l6_67104717c4_1
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalRead_6303____6f93ce14bc(state, value_4, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_5193abc6f1 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_5193abc6f1(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_5193abc6f1"
    if not _by_value:
        local_t2p_l7_cf2c831fd4_0 = local_t2p_l7_cf2c831fd4_0._value if not local_t2p_l7_cf2c831fd4_0._state else local_t2p_l7_cf2c831fd4_0.get()
        local_t2p_l8_73d7c64049_1 = local_t2p_l8_73d7c64049_1._value if not local_t2p_l8_73d7c64049_1._state else local_t2p_l8_73d7c64049_1.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_5193abc6f1, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_5193abc6f1:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_5193abc6f1 = True
    try:
        value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_4 = local_t2p_l7_cf2c831fd4_0
        value_5 = local_t2p_l8_73d7c64049_1
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalTypeof_6576____b08ccd9a46(state, value_4, value_5, True)
        return value_6
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_15b99a2df5 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_15b99a2df5(state, local_t2p_l9_48b1474cb7_0, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_15b99a2df5"
    if not _by_value:
        local_t2p_l9_48b1474cb7_0 = local_t2p_l9_48b1474cb7_0._value if not local_t2p_l9_48b1474cb7_0._state else local_t2p_l9_48b1474cb7_0.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_15b99a2df5, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_15b99a2df5:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_15b99a2df5 = True
    try:
        value_2 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_3 = local_t2p_l9_48b1474cb7_0
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalDelete_6860____13875594e1(state, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_46d7128ec3 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_46d7128ec3(state, local_t2p_l10_bfb1783f2d_0, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_46d7128ec3"
    if not _by_value:
        local_t2p_l10_bfb1783f2d_0 = local_t2p_l10_bfb1783f2d_0._value if not local_t2p_l10_bfb1783f2d_0._state else local_t2p_l10_bfb1783f2d_0.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_46d7128ec3, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_46d7128ec3:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_46d7128ec3 = True
    try:
        value_2 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_3 = local_t2p_l10_bfb1783f2d_0
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalReferenceRead__6441b93e9e(state, value_3, True)
        return value_4
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b66079ee55 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_b66079ee55(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_b66079ee55"
    if not _by_value:
        local_t2p_l11_3de17e38ad_0 = local_t2p_l11_3de17e38ad_0._value if not local_t2p_l11_3de17e38ad_0._state else local_t2p_l11_3de17e38ad_0.get()
        local_t2p_l12_ce5cecb714_1 = local_t2p_l12_ce5cecb714_1._value if not local_t2p_l12_ce5cecb714_1._state else local_t2p_l12_ce5cecb714_1.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b66079ee55, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b66079ee55:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_b66079ee55 = True
    try:
        value_3 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_4 = local_t2p_l11_3de17e38ad_0
        value_5 = local_t2p_l12_ce5cecb714_1
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalReferenceWrite_8843a486e6(state, value_4, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_02f44f0ca8 = False
def fn_t2p_rt_electron_main_globals_ts_jsElectr_02f44f0ca8(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_jsElectr_02f44f0ca8"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
        local_t2p_l15_c11a0aeb31_2 = local_t2p_l15_c11a0aeb31_2._value if not local_t2p_l15_c11a0aeb31_2._state else local_t2p_l15_c11a0aeb31_2.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_02f44f0ca8, unit_9cf40e83cb9a
    if not _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_02f44f0ca8:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        _linked_fn_t2p_rt_electron_main_globals_ts_jsElectr_02f44f0ca8 = True
    try:
        value_4 = fn_t2p_rt_electron_main_globals_ts_mainGlob_b7eb04cdf9(state)
        value_5 = local_t2p_l13_7c5e0b83ce_0
        value_6 = local_t2p_l14_1e0578a88a_1
        value_7 = local_t2p_l15_c11a0aeb31_2
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsGlobalUpdate_6980____ad1b0824b1(state, value_5, value_6, value_7, True)
        return value_8
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7 = False
def fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, _by_value=False):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l19_4c1a73dcb3_3 = local_t2p_l19_4c1a73dcb3_3._value if not local_t2p_l19_4c1a73dcb3_3._state else local_t2p_l19_4c1a73dcb3_3.get()
        local_t2p_l20_414de710bd_4 = local_t2p_l20_414de710bd_4._value if not local_t2p_l20_414de710bd_4._state else local_t2p_l20_414de710bd_4.get()
    global _linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7, unit_91e9aeb49396, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7:
        from pcc_node_runtime.runtime.units.runtime_source import node_global_timers_5ce92fd58a as unit_91e9aeb49396
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_main_globals_ts_t2p_stat_bece70a4a7 = True
    try:
        value_6 = local_t2p_l16_0ee134e0ea_0
        value_7 = unit_91e9aeb49396.fn_t2p_rt_node_global_timers_ts_jsNodeGloba_f9bff5dc6f(state, value_6, True)
        value_8 = local_t2p_l19_4c1a73dcb3_3
        value_9 = local_t2p_l20_414de710bd_4
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_8, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_electron_main_globals_ts_wrapperT_784110a6a0(state) -> str:
    "Generated function: fn_t2p_rt_electron_main_globals_ts_wrapperT_784110a6a0"
    _leaf_result = None
    _leaf_result = "function(...t){return process.activateUvLoop(),e.apply(this,t)}"
    return _leaf_result

_linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_d8f259e703 = False
def fn_t2p_rt_electron_main_globals_ts_setTimeo_d8f259e703(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_setTimeo_d8f259e703"
    global _linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_d8f259e703, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_d8f259e703:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_globals_ts_setTimeo_d8f259e703 = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_setInter_4145078bda = False
def fn_t2p_rt_electron_main_globals_ts_setInter_4145078bda(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_setInter_4145078bda"
    global _linked_fn_t2p_rt_electron_main_globals_ts_setInter_4145078bda, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_globals_ts_setInter_4145078bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_globals_ts_setInter_4145078bda = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_globals_ts_setImmed_c5ad4770ee = False
def fn_t2p_rt_electron_main_globals_ts_setImmed_c5ad4770ee(state):
    "Generated function: fn_t2p_rt_electron_main_globals_ts_setImmed_c5ad4770ee"
    global _linked_fn_t2p_rt_electron_main_globals_ts_setImmed_c5ad4770ee, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_globals_ts_setImmed_c5ad4770ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_globals_ts_setImmed_c5ad4770ee = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
