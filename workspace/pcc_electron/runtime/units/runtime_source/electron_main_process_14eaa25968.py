# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a = False
def fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a(state) -> bool:
    "Generated function: fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a"
    global _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a, unit_afafec92a2a5
    if not _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a:
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a = True
    try:
        value_1 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessPlatfo_dcb0449d84(state)
        value_2 = value_1 == "macos"
        return value_2
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90 = False
def fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90(state):
    "Generated function: fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90"
    global _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90, unit_232313f05355, unit_35b2b64fa375, unit_754d3101d69a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_afafec92a2a5, unit_b2847abc238c, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import node_environment_6e3c00263a as unit_35b2b64fa375
        from pcc_node_runtime.runtime.units.runtime_source import node_child_process_metadata_009583a66b as unit_754d3101d69a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_node_runtime.runtime.units.runtime_source import node_process_versions_7350766dba as unit_b2847abc238c
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_process_ts_jsElectr_6f71e1ab90 = True
    try:
        value_1 = state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = value_1.tag
        value_3 = value_2 != 0
        if value_3:
            value_4 = state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95
            value_4 = value_4._value if not value_4._state else value_4.get()
            return value_4
        else:
            pass
        value_5 = fn_t2p_rt_electron_main_process_ts_jsElectr_68568ed03a(state)
        value_6 = not (value_5)
        if value_6:
            value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: Electron main process requires its qualified executing platform", True)
            return value_7
        else:
            pass
        value_8 = [_Cell(item) for item in ("versions", "platform", "stdout", "env", "type", "pid",)]
        value_9 = _Vector(value_8, 6)
        local_t2p_l0_f2d30b3280_9 = _Cell(value_9)
        value_11 = local_t2p_l0_f2d30b3280_9
        value_12 = value_11
        local_t2p_l1_135d58562b_12 = value_12
        value_14 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(7, (value_15,))
        value_17 = _Vector([], 0)
        local_t2p_l2_2f5406a576_17 = _Cell(value_17)
        value_19 = local_t2p_l2_2f5406a576_17
        value_20 = value_19
        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_16, "Node EventEmitter.prototype", value_20, False, True)
        local_t2p_l3_4724bf89c3_21 = value_21
        value_23 = local_t2p_l3_4724bf89c3_21
        value_24 = _Vector([], 0)
        local_t2p_l4_683efe3e44_24 = _Cell(value_24)
        value_26 = local_t2p_l4_683efe3e44_24
        value_27 = value_26
        value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_23, "Node process.prototype", value_27, False, True)
        local_t2p_l5_b0cb50bf84_28 = value_28
        value_30 = local_t2p_l5_b0cb50bf84_28
        value_31 = local_t2p_l1_135d58562b_12
        value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_30, "Electron main process", value_31, False, True)
        local_t2p_l6_67104717c4_32 = value_32
        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l7_cf2c831fd4_34 = value_34
        value_36 = local_t2p_l6_67104717c4_32
        value_37 = value_36.tag
        value_38 = value_37 != 7
        value_39 = value_38
        if not value_38:
            value_40 = local_t2p_l7_cf2c831fd4_34
            value_41 = value_40.tag
            value_42 = value_41 != 7
            value_39 = value_42
        if value_39:
            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: missing Electron main process object", True)
            return value_43
        else:
            pass
        value_44 = local_t2p_l6_67104717c4_32
        value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l8_73d7c64049_47 = _Cell(value_47)
        value_49 = local_t2p_l8_73d7c64049_47
        value_50 = value_49
        value_51 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsAdmitSymbolKeys_23798___72e798ed64(state, value_44, value_50, True)
        value_52 = local_t2p_l6_67104717c4_32
        state.global_t2p_rt_electron_main_process_ts_mainProc_cb3b010f95.value = value_52
        local_t2p_l9_48b1474cb7_52 = 0.0
        while True:
            value_54 = local_t2p_l9_48b1474cb7_52
            value_55 = state.global_t2p_rt_node_process_versions_ts_processV_6ae26e38af
            value_55 = value_55._value if not value_55._state else value_55.get()
            if value_55 is None:
                raise PortableFault(1, None)
            value_56 = value_55._value if not value_55._state else value_55.get()
            value_57 = len(value_56.cells)
            value_58 = int(value_57) & ((1 << 64) - 1)
            value_59 = float(value_58)
            value_60 = value_54 < value_59
            value_61 = value_60
            if not value_61:
                break
            try:
                value_62 = state.global_t2p_rt_node_process_versions_ts_processV_6ae26e38af
                value_62 = value_62._value if not value_62._state else value_62.get()
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62._value if not value_62._state else value_62.get()
                value_64 = local_t2p_l9_48b1474cb7_52
                value_65 = value_64
                if math.isnan(value_65):
                    value_65 = 0
                elif math.isinf(value_65):
                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                else:
                    value_65 = int(value_65)
                value_66 = int(value_65) & ((1 << 64) - 1)
                if value_66 < 0 or value_66 >= len(value_63.cells):
                    raise PortableFault(1, None)
                value_67 = value_63.cells[value_66]
                value_67 = value_67._value if not value_67._state else value_67.get()
                local_t2p_l10_bfb1783f2d_67 = value_67
                value_69 = local_t2p_l7_cf2c831fd4_34
                if value_69.tag != 7:
                    raise PortableFault(1, None)
                value_70 = (value_69._payload[0] if type(value_69._payload) is tuple else value_69._payload[0].get())
                value_71 = local_t2p_l10_bfb1783f2d_67
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71._value if not value_71._state else value_71.get()
                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                value_74 = local_t2p_l10_bfb1783f2d_67
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74._value if not value_74._state else value_74.get()
                value_76 = (value_75._fields[1].get() if value_75._addressed & (1 << 1) else value_75._fields[1])
                value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_76, True)
                value_78 = local_t2p_l10_bfb1783f2d_67
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78._value if not value_78._state else value_78.get()
                value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                value_81 = local_t2p_l10_bfb1783f2d_67
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81._value if not value_81._state else value_81.get()
                value_83 = (value_82._fields[3].get() if value_82._addressed & (1 << 3) else value_82._fields[3])
                value_84 = local_t2p_l10_bfb1783f2d_67
                if value_84 is None:
                    raise PortableFault(1, None)
                value_85 = value_84._value if not value_84._state else value_84.get()
                value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_70, value_73, value_77, value_80, value_83, value_86, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_88 = local_t2p_l9_48b1474cb7_52
                value_89 = value_88 + 1.0
                local_t2p_l9_48b1474cb7_52 = value_89
            except _Continue:
                continue
            except _Break:
                break
        value_90 = local_t2p_l6_67104717c4_32
        if value_90.tag != 7:
            raise PortableFault(1, None)
        value_91 = (value_90._payload[0] if type(value_90._payload) is tuple else value_90._payload[0].get())
        value_92 = local_t2p_l7_cf2c831fd4_34
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_91, "versions", value_92, True, False, True, True)
        value_94 = local_t2p_l6_67104717c4_32
        if value_94.tag != 7:
            raise PortableFault(1, None)
        value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
        value_96 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "darwin", True)
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_95, "platform", value_96, True, False, True, True)
        value_98 = state.global_t2p_rt_node_child_process_metadata_ts_no_12fd4cd73d
        value_98 = value_98._value if not value_98._state else value_98.get()
        local_t2p_l11_3de17e38ad_98 = value_98
        value_100 = local_t2p_l6_67104717c4_32
        if value_100.tag != 7:
            raise PortableFault(1, None)
        value_101 = (value_100._payload[0] if type(value_100._payload) is tuple else value_100._payload[0].get())
        value_102 = local_t2p_l11_3de17e38ad_98
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = (value_103._fields[0].get() if value_103._addressed & (1 << 0) else value_103._fields[0])
        value_105 = local_t2p_l11_3de17e38ad_98
        if value_105 is None:
            raise PortableFault(1, None)
        value_106 = value_105._value if not value_105._state else value_105.get()
        value_107 = (value_106._fields[1].get() if value_106._addressed & (1 << 1) else value_106._fields[1])
        value_108 = local_t2p_l11_3de17e38ad_98
        if value_108 is None:
            raise PortableFault(1, None)
        value_109 = value_108._value if not value_108._state else value_108.get()
        value_110 = (value_109._fields[2].get() if value_109._addressed & (1 << 2) else value_109._fields[2])
        def value_111():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_111()
            return _Function(fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677, invoke, clone, state._function_code(fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677), (state, ))
        value_112 = value_111()
        value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_104, value_107, value_110, False, True, value_112, True)
        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_101, "stdout", value_113, value_114, True, True)
        value_116 = local_t2p_l6_67104717c4_32
        if value_116.tag != 7:
            raise PortableFault(1, None)
        value_117 = (value_116._payload[0] if type(value_116._payload) is tuple else value_116._payload[0].get())
        value_118 = unit_35b2b64fa375.fn_t2p_rt_node_environment_ts_jsNodeEnviron_cd364bde36(state)
        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_117, "env", value_118, True, True, True, True)
        value_120 = local_t2p_l6_67104717c4_32
        if value_120.tag != 7:
            raise PortableFault(1, None)
        value_121 = (value_120._payload[0] if type(value_120._payload) is tuple else value_120._payload[0].get())
        value_122 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "browser", True)
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_121, "type", value_122, True, False, True, True)
        value_124 = local_t2p_l6_67104717c4_32
        if value_124.tag != 7:
            raise PortableFault(1, None)
        value_125 = (value_124._payload[0] if type(value_124._payload) is tuple else value_124._payload[0].get())
        value_126 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessId_553_8426ab8a8e(state)
        value_127 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_126, True)
        value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_125, "pid", value_127, True, False, True, True)
        value_129 = None
        try:
            value_131 = local_t2p_l6_67104717c4_32
            if value_131.tag != 7:
                raise PortableFault(1, None)
            value_132 = (value_131._payload[0] if type(value_131._payload) is tuple else value_131._payload[0].get())
            if value_132 is None:
                raise PortableFault(1, None)
            value_133 = value_132._value if not value_132._state else value_132.get()
            value_130 = value_133
        except PortableFault as value_134:
            value_129 = value_134
            value_130 = None
        if value_129 is not None:
            raise value_129
        value_130._cell(8).value = "process"
        value_135 = local_t2p_l6_67104717c4_32
        if value_135.tag != 7:
            raise PortableFault(1, None)
        value_136 = (value_135._payload[0] if type(value_135._payload) is tuple else value_135._payload[0].get())
        value_137 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, "toStringTag", True)
        value_138 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "process", True)
        value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineDataKey_32843____a4391b817c(state, value_136, value_137, value_138, False, True, False, True)
        value_140 = local_t2p_l6_67104717c4_32
        return value_140
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677 = False
def fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3):
    "Generated function: fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677"
    global _linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677, unit_dc669b8bd2cf
    if not _linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677:
        from pcc_node_runtime.runtime.units.runtime_source.node_net_socket_46540c9c6b.functions import part_7 as unit_dc669b8bd2cf
        _linked_fn_t2p_rt_electron_main_process_ts_t2p_stat_59a2a14677 = True
    try:
        value_5 = unit_dc669b8bd2cf.fn_t2p_rt_node_net_socket_ts_jsNodeProcessS_5af1ec7288(state)
        return value_5
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad = False
def fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad(state):
    "Generated function: fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad"
    global _linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_main_process_ts_mainProc_9c2b943bad = True
    try:
        value_1 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
