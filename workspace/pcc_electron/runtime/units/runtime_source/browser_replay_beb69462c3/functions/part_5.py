# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bd641e0cc4 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bd641e0cc4(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bd641e0cc4"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
        local_t2p_l42_cf6373f4d7_1 = local_t2p_l42_cf6373f4d7_1._value if not local_t2p_l42_cf6373f4d7_1._state else local_t2p_l42_cf6373f4d7_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bd641e0cc4, unit_83262983a516, unit_a953c4e1df41
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bd641e0cc4:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3 import types as unit_a953c4e1df41
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bd641e0cc4 = True
    try:
        value_3 = state.global_t2p_rt_browser_replay_ts_operationKeys_6_8d919565f4
        value_3 = value_3._value if not value_3._state else value_3.get()
        if value_3 is None:
            raise PortableFault(1, None)
        value_4 = value_3._value if not value_3._state else value_3.get()
        value_5 = local_t2p_l41_2e65edf862_0
        value_6 = value_4.capacity
        try:
            value_4.cells.append(_Cell(value_5))
            value_7 = len(value_4.cells)
            value_4.capacity = value_6 if value_7 <= value_6 else max(value_7, max(1, value_6 * 2))
            if value_4.capacity != value_6:
                value_4.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_8 = state.global_t2p_rt_browser_replay_ts_serviceChannels_9a614cb950
        value_8 = value_8._value if not value_8._state else value_8.get()
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = local_t2p_l41_2e65edf862_0
        value_11 = local_t2p_l42_cf6373f4d7_1
        value_12 = unit_a953c4e1df41.Type_t2p_rt_browser_replay_ts_ServiceChannel__6ead2cc415(value_10, value_11)
        local_t2p_l43_afdf41e8b9_12 = _Cell(value_12)
        value_14 = local_t2p_l43_afdf41e8b9_12
        value_15 = value_14
        value_16 = value_9.capacity
        try:
            value_9.cells.append(_Cell(value_15))
            value_17 = len(value_9.cells)
            value_9.capacity = value_16 if value_17 <= value_16 else max(value_17, max(1, value_16 * 2))
            if value_9.capacity != value_16:
                value_9.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7b32b232db = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7b32b232db(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, local_t2p_l71_410ee583b3_5, local_t2p_l72_8a8b358134_6, local_t2p_l73_0c46b7f83c_7, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7b32b232db"
    if not _by_value:
        local_t2p_l66_5e235f308e_0 = local_t2p_l66_5e235f308e_0._value if not local_t2p_l66_5e235f308e_0._state else local_t2p_l66_5e235f308e_0.get()
        local_t2p_l67_c324e1f797_1 = local_t2p_l67_c324e1f797_1._value if not local_t2p_l67_c324e1f797_1._state else local_t2p_l67_c324e1f797_1.get()
        local_t2p_l68_7c1e8a52bd_2 = local_t2p_l68_7c1e8a52bd_2._value if not local_t2p_l68_7c1e8a52bd_2._state else local_t2p_l68_7c1e8a52bd_2.get()
        local_t2p_l69_b7c6e616fa_3 = local_t2p_l69_b7c6e616fa_3._value if not local_t2p_l69_b7c6e616fa_3._state else local_t2p_l69_b7c6e616fa_3.get()
        local_t2p_l70_df915044d4_4 = local_t2p_l70_df915044d4_4._value if not local_t2p_l70_df915044d4_4._state else local_t2p_l70_df915044d4_4.get()
        local_t2p_l71_410ee583b3_5 = local_t2p_l71_410ee583b3_5._value if not local_t2p_l71_410ee583b3_5._state else local_t2p_l71_410ee583b3_5.get()
        local_t2p_l72_8a8b358134_6 = local_t2p_l72_8a8b358134_6._value if not local_t2p_l72_8a8b358134_6._state else local_t2p_l72_8a8b358134_6.get()
        local_t2p_l73_0c46b7f83c_7 = local_t2p_l73_0c46b7f83c_7._value if not local_t2p_l73_0c46b7f83c_7._state else local_t2p_l73_0c46b7f83c_7.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7b32b232db, unit_a5245738e9c6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7b32b232db:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7b32b232db = True
    try:
        value_9 = local_t2p_l66_5e235f308e_0
        value_10 = local_t2p_l67_c324e1f797_1
        value_11 = local_t2p_l68_7c1e8a52bd_2
        value_12 = local_t2p_l69_b7c6e616fa_3
        value_13 = local_t2p_l70_df915044d4_4
        value_14 = local_t2p_l71_410ee583b3_5
        value_15 = local_t2p_l72_8a8b358134_6
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l74_dfd2936577_17 = _Cell(value_17)
        value_19 = local_t2p_l74_dfd2936577_17
        value_20 = value_19
        value_21 = local_t2p_l73_0c46b7f83c_7
        value_22 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee(state, value_9, value_10, value_11, value_12, value_13, value_14, value_20, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_hostScroll_2541_3cf5e2ca25 = False
def fn_t2p_rt_browser_replay_ts_hostScroll_2541_3cf5e2ca25(state, local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3, local_t2p_l239_4a1fc9c484_4, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_hostScroll_2541_3cf5e2ca25"
    if not _by_value:
        local_t2p_l235_26c22d455c_0 = local_t2p_l235_26c22d455c_0._value if not local_t2p_l235_26c22d455c_0._state else local_t2p_l235_26c22d455c_0.get()
        local_t2p_l236_fe30b3e5b5_1 = local_t2p_l236_fe30b3e5b5_1._value if not local_t2p_l236_fe30b3e5b5_1._state else local_t2p_l236_fe30b3e5b5_1.get()
        local_t2p_l237_c486ecb3d7_2 = local_t2p_l237_c486ecb3d7_2._value if not local_t2p_l237_c486ecb3d7_2._state else local_t2p_l237_c486ecb3d7_2.get()
        local_t2p_l238_82cc8a8f4f_3 = local_t2p_l238_82cc8a8f4f_3._value if not local_t2p_l238_82cc8a8f4f_3._state else local_t2p_l238_82cc8a8f4f_3.get()
        local_t2p_l239_4a1fc9c484_4 = local_t2p_l239_4a1fc9c484_4._value if not local_t2p_l239_4a1fc9c484_4._state else local_t2p_l239_4a1fc9c484_4.get()
    global _linked_fn_t2p_rt_browser_replay_ts_hostScroll_2541_3cf5e2ca25, unit_0090fdfaaad8, unit_129b7a1e05cc, unit_767dd32693a4, unit_978244ecfe9e, unit_bf1fa2fbb3cc
    if not _linked_fn_t2p_rt_browser_replay_ts_hostScroll_2541_3cf5e2ca25:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        _linked_fn_t2p_rt_browser_replay_ts_hostScroll_2541_3cf5e2ca25 = True
    try:
        value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, "/dev/stdin", 0.0, "r", True)
        local_t2p_l240_b2de68daa3_6 = value_6
        value_8 = local_t2p_l240_b2de68daa3_6
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
        value_11 = value_10 != ""
        if value_11:
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native scrolling unavailable", True)
            value_13 = _Vector([], 0)
            local_t2p_l241_ea025e53d8_13 = _Cell(value_13)
            value_15 = local_t2p_l241_ea025e53d8_13
            value_16 = value_15
            raise _Return(value_16)
        else:
            pass
        value_17 = local_t2p_l240_b2de68daa3_6
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[9].get() if value_18._addressed & (1 << 9) else value_18._fields[9])
        value_20 = local_t2p_l240_b2de68daa3_6
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = (value_21._fields[10].get() if value_21._addressed & (1 << 10) else value_21._fields[10])
        value_23 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_19, value_22)
        local_t2p_l242_b6edf2537f_23 = _Cell(value_23)
        value_25 = local_t2p_l242_b6edf2537f_23
        value_26 = value_25
        local_t2p_l243_ca8ea9adc4_26 = value_26
        value_28 = None
        try:
            try:
                value_30 = local_t2p_l235_26c22d455c_0
                local_t2p_l244_a1c0e986e2_30 = value_30
                value_32 = local_t2p_l244_a1c0e986e2_30
                value_33 = value_32 == 0.0
                if value_33:
                    value_34 = "0"
                else:
                    value_35 = local_t2p_l244_a1c0e986e2_30
                    value_36 = _t2p_float_text(value_35, 64, "Decimal")
                    value_34 = value_36
                value_37 = value_34
                value_38 = "T2_BROWSER_SCROLL " + value_37
                value_39 = value_38 + " "
                value_40 = local_t2p_l236_fe30b3e5b5_1
                local_t2p_l245_2dbae27358_40 = value_40
                value_42 = local_t2p_l245_2dbae27358_40
                value_43 = value_42 == 0.0
                if value_43:
                    value_44 = "0"
                else:
                    value_45 = local_t2p_l245_2dbae27358_40
                    value_46 = _t2p_float_text(value_45, 64, "Decimal")
                    value_44 = value_46
                value_47 = value_44
                value_48 = value_39 + value_47
                value_49 = value_48 + " "
                value_50 = local_t2p_l237_c486ecb3d7_2
                local_t2p_l246_0cb76d6b74_50 = value_50
                value_52 = local_t2p_l246_0cb76d6b74_50
                value_53 = value_52 == 0.0
                if value_53:
                    value_54 = "0"
                else:
                    value_55 = local_t2p_l246_0cb76d6b74_50
                    value_56 = _t2p_float_text(value_55, 64, "Decimal")
                    value_54 = value_56
                value_57 = value_54
                value_58 = value_49 + value_57
                value_59 = value_58 + " "
                value_60 = local_t2p_l238_82cc8a8f4f_3
                local_t2p_l247_8ba40fafca_60 = value_60
                value_62 = local_t2p_l247_8ba40fafca_60
                value_63 = value_62 == 0.0
                if value_63:
                    value_64 = "0"
                else:
                    value_65 = local_t2p_l247_8ba40fafca_60
                    value_66 = _t2p_float_text(value_65, 64, "Decimal")
                    value_64 = value_66
                value_67 = value_64
                value_68 = value_59 + value_67
                value_69 = value_68 + " "
                value_70 = local_t2p_l239_4a1fc9c484_4
                local_t2p_l248_babe08786a_70 = value_70
                value_72 = local_t2p_l248_babe08786a_70
                value_73 = value_72 == 0.0
                if value_73:
                    value_74 = "0"
                else:
                    value_75 = local_t2p_l248_babe08786a_70
                    value_76 = _t2p_float_text(value_75, 64, "Decimal")
                    value_74 = value_76
                value_77 = value_74
                value_78 = value_69 + value_77
                value_79 = value_78
                sys.stdout.write(" ".join([value_79]) + "\n")
                value_80 = local_t2p_l243_ca8ea9adc4_26
                value_81 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_80, 24.0, True)
                local_t2p_l249_fdaedc4341_81 = value_81
                value_83 = local_t2p_l249_fdaedc4341_81
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83._value if not value_83._state else value_83.get()
                value_85 = len(value_84.cells)
                value_86 = int(value_85) & ((1 << 64) - 1)
                value_87 = float(value_86)
                value_88 = value_87 != 24.0
                value_89 = value_88
                if not value_88:
                    value_90 = local_t2p_l249_fdaedc4341_81
                    value_91 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_90, 0.0, True)
                    value_92 = local_t2p_l235_26c22d455c_0
                    value_93 = value_91 != value_92
                    value_89 = value_93
                value_94 = value_89
                if not value_89:
                    value_95 = local_t2p_l249_fdaedc4341_81
                    value_96 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_95, 4.0, True)
                    value_97 = local_t2p_l236_fe30b3e5b5_1
                    value_98 = value_96 != value_97
                    value_94 = value_98
                if value_94:
                    value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native scroll reply", True)
                    def value_100():
                        nonlocal local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3, local_t2p_l239_4a1fc9c484_4
                        value_101 = _Vector([], 0)
                        local_t2p_l250_56655f14ae_101 = _Cell(value_101)
                        value_103 = local_t2p_l250_56655f14ae_101
                        value_104 = value_103
                        return value_104
                    value_105 = value_100()
                    raise _Return(value_105)
                else:
                    pass
                value_106 = local_t2p_l249_fdaedc4341_81
                value_107 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_106, 8.0, True)
                if 64.0 == 0.0:
                    value_108 = float('nan') if value_107 == 0.0 or math.isnan(value_107) else math.copysign(float('inf'), value_107 * math.copysign(1.0, 64.0))
                else:
                    value_108 = value_107 / 64.0
                value_109 = _Cell(value_108)
                value_110 = local_t2p_l249_fdaedc4341_81
                value_111 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_110, 12.0, True)
                if 64.0 == 0.0:
                    value_112 = float('nan') if value_111 == 0.0 or math.isnan(value_111) else math.copysign(float('inf'), value_111 * math.copysign(1.0, 64.0))
                else:
                    value_112 = value_111 / 64.0
                value_113 = _Cell(value_112)
                value_114 = local_t2p_l249_fdaedc4341_81
                value_115 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_114, 16.0, True)
                if 64.0 == 0.0:
                    value_116 = float('nan') if value_115 == 0.0 or math.isnan(value_115) else math.copysign(float('inf'), value_115 * math.copysign(1.0, 64.0))
                else:
                    value_116 = value_115 / 64.0
                value_117 = _Cell(value_116)
                value_118 = local_t2p_l249_fdaedc4341_81
                value_119 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_118, 20.0, True)
                if 64.0 == 0.0:
                    value_120 = float('nan') if value_119 == 0.0 or math.isnan(value_119) else math.copysign(float('inf'), value_119 * math.copysign(1.0, 64.0))
                else:
                    value_120 = value_119 / 64.0
                value_121 = _Cell(value_120)
                value_122 = _Vector([value_109, value_113, value_117, value_121], 4)
                local_t2p_l251_ee109d0e5e_122 = _Cell(value_122)
                value_124 = local_t2p_l251_ee109d0e5e_122
                value_125 = value_124
                raise _Return(value_125)
            except _Thrown as value_29:
                raise
        except BaseException as value_29:
            value_28 = value_29
        if not isinstance(value_28, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_28):
                    value_126 = local_t2p_l243_ca8ea9adc4_26
                    value_127 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_126, True)
            except BaseException as value_29:
                value_28 = value_29
        if value_28 is not None:
            raise value_28
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_ac85362443 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_ac85362443(state, local_t2p_l267_652bd99482_0, local_t2p_l268_7121389634_1, local_t2p_l269_2fffba3d24_2, local_t2p_l270_e75ef8568a_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_ac85362443"
    if not _by_value:
        local_t2p_l267_652bd99482_0 = local_t2p_l267_652bd99482_0._value if not local_t2p_l267_652bd99482_0._state else local_t2p_l267_652bd99482_0.get()
        local_t2p_l268_7121389634_1 = local_t2p_l268_7121389634_1._value if not local_t2p_l268_7121389634_1._state else local_t2p_l268_7121389634_1.get()
        local_t2p_l269_2fffba3d24_2 = local_t2p_l269_2fffba3d24_2._value if not local_t2p_l269_2fffba3d24_2._state else local_t2p_l269_2fffba3d24_2.get()
        local_t2p_l270_e75ef8568a_3 = local_t2p_l270_e75ef8568a_3._value if not local_t2p_l270_e75ef8568a_3._state else local_t2p_l270_e75ef8568a_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_ac85362443, unit_259b81372571, unit_3b5955ba2f69, unit_8f845ae2e93b
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_ac85362443:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_2 as unit_259b81372571
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_9 as unit_3b5955ba2f69
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_8 as unit_8f845ae2e93b
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_ac85362443 = True
    try:
        value_5 = local_t2p_l267_652bd99482_0
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        local_t2p_l271_bf8de92c10_9 = value_9
        local_t2p_l272_de3e04135b_10 = _Cell(0.0)
        value_12 = -(1.0)
        local_t2p_l273_599ca134c8_12 = _Cell(value_12)
        value_14 = _Vector([], 0)
        local_t2p_l274_814c01004e_14 = _Cell(value_14)
        value_16 = local_t2p_l274_814c01004e_14
        value_17 = value_16
        local_t2p_l275_13f950b6f8_17 = _Cell(value_17)
        value_19 = _Vector([], 0)
        local_t2p_l276_55f02fefb6_19 = _Cell(value_19)
        value_21 = local_t2p_l276_55f02fefb6_19
        value_22 = value_21
        local_t2p_l277_0aa4415d08_22 = _Cell(value_22)
        value_24 = local_t2p_l268_7121389634_1
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l271_bf8de92c10_9
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l272_de3e04135b_10
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l273_599ca134c8_12
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l275_13f950b6f8_17
        value_33 = _Cell(value_32)
        value_34 = local_t2p_l277_0aa4415d08_22
        value_35 = _Cell(value_34)
        def value_36(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke():
                return unit_3b5955ba2f69.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c9b9e6218(state, capture0, capture1, capture2, capture3, capture4, capture5)
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = value_37.clone() if value_37 is not None else None
                value_39 = _Cell(value_38)
                value_40 = capture1._value if not capture1._state else capture1.get()
                value_41 = _Cell(value_40)
                value_42 = capture2._value if not capture2._state else capture2.get()
                value_43 = _Cell(value_42)
                value_44 = capture3._value if not capture3._state else capture3.get()
                value_45 = _Cell(value_44)
                value_46 = capture4._value if not capture4._state else capture4.get()
                value_47 = _Cell(value_46)
                value_48 = capture5._value if not capture5._state else capture5.get()
                value_49 = _Cell(value_48)
                return value_36(value_39, value_41, value_43, value_45, value_47, value_49)
            return _Function(unit_3b5955ba2f69.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c9b9e6218, invoke, clone, state._function_code(unit_3b5955ba2f69.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c9b9e6218), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_50 = value_36(value_25, value_27, value_29, value_31, value_33, value_35)
        local_t2p_l278_ed361bf816_50 = value_50
        value_52 = None
        try:
            value_54 = local_t2p_l267_652bd99482_0
            if value_54 is None:
                raise PortableFault(1, None)
            value_55 = value_54._value if not value_54._state else value_54.get()
            value_56 = (value_55._fields[15].get() if value_55._addressed & (1 << 15) else value_55._fields[15])
            if value_56 is None:
                raise PortableFault(1, None)
            value_57 = value_56._value if not value_56._state else value_56.get()
            value_53 = value_57
        except PortableFault as value_58:
            value_52 = value_58
            value_53 = None
        value_59 = local_t2p_l267_652bd99482_0
        value_60 = _Cell(value_59)
        value_61 = local_t2p_l271_bf8de92c10_9
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l272_de3e04135b_10
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l273_599ca134c8_12
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l275_13f950b6f8_17
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l277_0aa4415d08_22
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l278_ed361bf816_50
        value_72 = _Cell(value_71)
        def value_73(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_74 = capture0._value if not capture0._state else capture0.get()
                value_75 = _Cell(value_74)
                value_76 = capture1._value if not capture1._state else capture1.get()
                value_77 = _Cell(value_76)
                value_78 = capture2._value if not capture2._state else capture2.get()
                value_79 = _Cell(value_78)
                value_80 = capture3._value if not capture3._state else capture3.get()
                value_81 = _Cell(value_80)
                value_82 = capture4._value if not capture4._state else capture4.get()
                value_83 = _Cell(value_82)
                value_84 = capture5._value if not capture5._state else capture5.get()
                value_85 = _Cell(value_84)
                value_86 = capture6._value if not capture6._state else capture6.get()
                value_87 = value_86.clone() if value_86 is not None else None
                value_88 = _Cell(value_87)
                return value_73(value_75, value_77, value_79, value_81, value_83, value_85, value_88)
            return _Function(unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192, invoke, clone, state._function_code(unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_89 = value_73(value_60, value_62, value_64, value_66, value_68, value_70, value_72)
        if value_52 is not None:
            raise value_52
        value_53._cell(3).value = value_89
        value_90 = None
        try:
            value_92 = local_t2p_l267_652bd99482_0
            if value_92 is None:
                raise PortableFault(1, None)
            value_93 = value_92._value if not value_92._state else value_92.get()
            value_94 = (value_93._fields[15].get() if value_93._addressed & (1 << 15) else value_93._fields[15])
            if value_94 is None:
                raise PortableFault(1, None)
            value_95 = value_94._value if not value_94._state else value_94.get()
            value_91 = value_95
        except PortableFault as value_96:
            value_90 = value_96
            value_91 = None
        value_97 = local_t2p_l267_652bd99482_0
        value_98 = _Cell(value_97)
        value_99 = local_t2p_l270_e75ef8568a_3
        value_100 = _Cell(value_99)
        value_101 = local_t2p_l271_bf8de92c10_9
        value_102 = _Cell(value_101)
        value_103 = local_t2p_l272_de3e04135b_10
        value_104 = _Cell(value_103)
        value_105 = local_t2p_l273_599ca134c8_12
        value_106 = _Cell(value_105)
        value_107 = local_t2p_l278_ed361bf816_50
        value_108 = _Cell(value_107)
        def value_109(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8):
                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_110 = capture0._value if not capture0._state else capture0.get()
                value_111 = _Cell(value_110)
                value_112 = capture1._value if not capture1._state else capture1.get()
                value_113 = value_112.clone() if value_112 is not None else None
                value_114 = _Cell(value_113)
                value_115 = capture2._value if not capture2._state else capture2.get()
                value_116 = _Cell(value_115)
                value_117 = capture3._value if not capture3._state else capture3.get()
                value_118 = _Cell(value_117)
                value_119 = capture4._value if not capture4._state else capture4.get()
                value_120 = _Cell(value_119)
                value_121 = capture5._value if not capture5._state else capture5.get()
                value_122 = value_121.clone() if value_121 is not None else None
                value_123 = _Cell(value_122)
                return value_109(value_111, value_114, value_116, value_118, value_120, value_123)
            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_124 = value_109(value_98, value_100, value_102, value_104, value_106, value_108)
        if value_90 is not None:
            raise value_90
        value_91._cell(2).value = value_124
        value_125 = None
        try:
            value_127 = local_t2p_l267_652bd99482_0
            if value_127 is None:
                raise PortableFault(1, None)
            value_128 = value_127._value if not value_127._state else value_127.get()
            value_129 = (value_128._fields[15].get() if value_128._addressed & (1 << 15) else value_128._fields[15])
            if value_129 is None:
                raise PortableFault(1, None)
            value_130 = value_129._value if not value_129._state else value_129.get()
            value_126 = value_130
        except PortableFault as value_131:
            value_125 = value_131
            value_126 = None
        value_132 = local_t2p_l267_652bd99482_0
        value_133 = _Cell(value_132)
        value_134 = local_t2p_l269_2fffba3d24_2
        value_135 = _Cell(value_134)
        value_136 = local_t2p_l271_bf8de92c10_9
        value_137 = _Cell(value_136)
        value_138 = local_t2p_l272_de3e04135b_10
        value_139 = _Cell(value_138)
        value_140 = local_t2p_l273_599ca134c8_12
        value_141 = _Cell(value_140)
        value_142 = local_t2p_l275_13f950b6f8_17
        value_143 = _Cell(value_142)
        value_144 = local_t2p_l277_0aa4415d08_22
        value_145 = _Cell(value_144)
        value_146 = local_t2p_l278_ed361bf816_50
        value_147 = _Cell(value_146)
        def value_148(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
            def invoke(argument8):
                return unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
            def clone():
                value_149 = capture0._value if not capture0._state else capture0.get()
                value_150 = _Cell(value_149)
                value_151 = capture1._value if not capture1._state else capture1.get()
                value_152 = value_151.clone() if value_151 is not None else None
                value_153 = _Cell(value_152)
                value_154 = capture2._value if not capture2._state else capture2.get()
                value_155 = _Cell(value_154)
                value_156 = capture3._value if not capture3._state else capture3.get()
                value_157 = _Cell(value_156)
                value_158 = capture4._value if not capture4._state else capture4.get()
                value_159 = _Cell(value_158)
                value_160 = capture5._value if not capture5._state else capture5.get()
                value_161 = _Cell(value_160)
                value_162 = capture6._value if not capture6._state else capture6.get()
                value_163 = _Cell(value_162)
                value_164 = capture7._value if not capture7._state else capture7.get()
                value_165 = value_164.clone() if value_164 is not None else None
                value_166 = _Cell(value_165)
                return value_148(value_150, value_153, value_155, value_157, value_159, value_161, value_163, value_166)
            return _Function(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280, invoke, clone, state._function_code(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
        value_167 = value_148(value_133, value_135, value_137, value_139, value_141, value_143, value_145, value_147)
        if value_125 is not None:
            raise value_125
        value_126._cell(1).value = value_167
        value_168 = local_t2p_l278_ed361bf816_50
        return value_168
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c(state, local_t2p_l466_b2a921a891_0, local_t2p_l467_77efe3b9a4_1, local_t2p_l468_2160f67ed6_2, local_t2p_l469_aa49a37ac2_3, local_t2p_l470_0dc2b312c2_4, local_t2p_l471_c83676c4ec_5, local_t2p_l472_0e053d156a_6, local_t2p_l473_c953517ffb_7, local_t2p_l474_1c07885d0b_8, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c"
    if not _by_value:
        local_t2p_l466_b2a921a891_0 = local_t2p_l466_b2a921a891_0._value if not local_t2p_l466_b2a921a891_0._state else local_t2p_l466_b2a921a891_0.get()
        local_t2p_l467_77efe3b9a4_1 = local_t2p_l467_77efe3b9a4_1._value if not local_t2p_l467_77efe3b9a4_1._state else local_t2p_l467_77efe3b9a4_1.get()
        local_t2p_l468_2160f67ed6_2 = local_t2p_l468_2160f67ed6_2._value if not local_t2p_l468_2160f67ed6_2._state else local_t2p_l468_2160f67ed6_2.get()
        local_t2p_l469_aa49a37ac2_3 = local_t2p_l469_aa49a37ac2_3._value if not local_t2p_l469_aa49a37ac2_3._state else local_t2p_l469_aa49a37ac2_3.get()
        local_t2p_l470_0dc2b312c2_4 = local_t2p_l470_0dc2b312c2_4._value if not local_t2p_l470_0dc2b312c2_4._state else local_t2p_l470_0dc2b312c2_4.get()
        local_t2p_l471_c83676c4ec_5 = local_t2p_l471_c83676c4ec_5._value if not local_t2p_l471_c83676c4ec_5._state else local_t2p_l471_c83676c4ec_5.get()
        local_t2p_l472_0e053d156a_6 = local_t2p_l472_0e053d156a_6._value if not local_t2p_l472_0e053d156a_6._state else local_t2p_l472_0e053d156a_6.get()
        local_t2p_l473_c953517ffb_7 = local_t2p_l473_c953517ffb_7._value if not local_t2p_l473_c953517ffb_7._state else local_t2p_l473_c953517ffb_7.get()
        local_t2p_l474_1c07885d0b_8 = local_t2p_l474_1c07885d0b_8._value if not local_t2p_l474_1c07885d0b_8._state else local_t2p_l474_1c07885d0b_8.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c, unit_0090fdfaaad8, unit_978244ecfe9e, unit_bf1fa2fbb3cc
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ee3dec165c = True
    try:
        value_10 = local_t2p_l472_0e053d156a_6
        value_11 = value_10 < 0.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l472_0e053d156a_6
            value_14 = local_t2p_l468_2160f67ed6_2
            if value_14 is None:
                raise PortableFault(1, None)
            value_15 = value_14._value if not value_14._state else value_14.get()
            value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = len(value_17.cells)
            value_19 = int(value_18) & ((1 << 64) - 1)
            value_20 = float(value_19)
            value_21 = value_13 >= value_20
            value_12 = value_21
        value_22 = value_12
        if not value_12:
            value_23 = local_t2p_l466_b2a921a891_0
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[13].get() if value_24._addressed & (1 << 13) else value_24._fields[13])
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[7].get() if value_26._addressed & (1 << 7) else value_26._fields[7])
            value_22 = value_27
        if value_22:
            value_28 = _Vector([], 0)
            local_t2p_l475_7e914a0058_28 = _Cell(value_28)
            value_30 = local_t2p_l475_7e914a0058_28
            value_31 = value_30
            return value_31
        else:
            pass
        value_32 = local_t2p_l470_0dc2b312c2_4
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = local_t2p_l468_2160f67ed6_2
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
        value_37 = value_33 != value_36
        if value_37:
            value_38 = local_t2p_l471_c83676c4ec_5
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38.invoke()
        else:
            pass
        value_40 = local_t2p_l467_77efe3b9a4_1
        value_41 = local_t2p_l469_aa49a37ac2_3
        if value_41 is None:
            raise PortableFault(1, None)
        value_42 = value_41._value if not value_41._state else value_41.get()
        value_43 = local_t2p_l472_0e053d156a_6
        value_44 = local_t2p_l473_c953517ffb_7
        value_45 = local_t2p_l474_1c07885d0b_8
        if value_40 is None:
            raise PortableFault(1, None)
        value_46 = value_40.invoke(value_42, value_43, value_44, value_45)
        local_t2p_l476_ffeb3cef7b_46 = value_46
        value_48 = local_t2p_l476_ffeb3cef7b_46
        if value_48 is None:
            raise PortableFault(1, None)
        value_49 = value_48._value if not value_48._state else value_48.get()
        value_50 = len(value_49.cells)
        value_51 = int(value_50) & ((1 << 64) - 1)
        value_52 = float(value_51)
        value_53 = value_52 != 32.0
        value_54 = value_53
        if not value_53:
            value_55 = local_t2p_l476_ffeb3cef7b_46
            value_56 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_55, 0.0, True)
            value_57 = local_t2p_l469_aa49a37ac2_3
            if value_57 is None:
                raise PortableFault(1, None)
            value_58 = value_57._value if not value_57._state else value_57.get()
            value_59 = value_56 != value_58
            value_54 = value_59
        value_60 = value_54
        if not value_54:
            value_61 = local_t2p_l476_ffeb3cef7b_46
            value_62 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_61, 4.0, True)
            value_63 = local_t2p_l472_0e053d156a_6
            value_64 = value_62 != value_63
            value_60 = value_64
        value_65 = value_60
        if not value_60:
            value_66 = local_t2p_l476_ffeb3cef7b_46
            value_67 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_66, 8.0, True)
            value_68 = local_t2p_l473_c953517ffb_7
            value_69 = value_67 != value_68
            value_65 = value_69
        value_70 = value_65
        if not value_65:
            value_71 = local_t2p_l476_ffeb3cef7b_46
            value_72 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_71, 12.0, True)
            value_73 = local_t2p_l474_1c07885d0b_8
            value_74 = value_72 != value_73
            value_70 = value_74
        value_75 = value_70
        if not value_70:
            value_76 = local_t2p_l476_ffeb3cef7b_46
            value_77 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_76, 24.0, True)
            value_78 = value_77 < 0.0
            value_75 = value_78
        value_79 = value_75
        if not value_75:
            value_80 = local_t2p_l476_ffeb3cef7b_46
            value_81 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_80, 28.0, True)
            value_82 = value_81 < 0.0
            value_79 = value_82
        if value_79:
            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native range reply", True)
            value_84 = _Vector([], 0)
            local_t2p_l477_c38470c0d3_84 = _Cell(value_84)
            value_86 = local_t2p_l477_c38470c0d3_84
            value_87 = value_86
            return value_87
        else:
            pass
        value_88 = local_t2p_l476_ffeb3cef7b_46
        value_89 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_88, 16.0, True)
        if 64.0 == 0.0:
            value_90 = float('nan') if value_89 == 0.0 or math.isnan(value_89) else math.copysign(float('inf'), value_89 * math.copysign(1.0, 64.0))
        else:
            value_90 = value_89 / 64.0
        value_91 = _Cell(value_90)
        value_92 = local_t2p_l476_ffeb3cef7b_46
        value_93 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_92, 20.0, True)
        if 64.0 == 0.0:
            value_94 = float('nan') if value_93 == 0.0 or math.isnan(value_93) else math.copysign(float('inf'), value_93 * math.copysign(1.0, 64.0))
        else:
            value_94 = value_93 / 64.0
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l476_ffeb3cef7b_46
        value_97 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_96, 24.0, True)
        if 64.0 == 0.0:
            value_98 = float('nan') if value_97 == 0.0 or math.isnan(value_97) else math.copysign(float('inf'), value_97 * math.copysign(1.0, 64.0))
        else:
            value_98 = value_97 / 64.0
        value_99 = _Cell(value_98)
        value_100 = local_t2p_l476_ffeb3cef7b_46
        value_101 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_100, 28.0, True)
        if 64.0 == 0.0:
            value_102 = float('nan') if value_101 == 0.0 or math.isnan(value_101) else math.copysign(float('inf'), value_101 * math.copysign(1.0, 64.0))
        else:
            value_102 = value_101 / 64.0
        value_103 = _Cell(value_102)
        value_104 = _Vector([value_91, value_95, value_99, value_103], 4)
        local_t2p_l478_ae37251f97_104 = _Cell(value_104)
        value_106 = local_t2p_l478_ae37251f97_104
        value_107 = value_106
        return value_107
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
