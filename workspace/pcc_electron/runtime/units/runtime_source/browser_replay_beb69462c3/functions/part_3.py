# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a = False
def fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a"
    if not _by_value:
        local_t2p_l252_8ef0626be3_0 = local_t2p_l252_8ef0626be3_0._value if not local_t2p_l252_8ef0626be3_0._state else local_t2p_l252_8ef0626be3_0.get()
        local_t2p_l253_976a7ba71d_1 = local_t2p_l253_976a7ba71d_1._value if not local_t2p_l253_976a7ba71d_1._state else local_t2p_l253_976a7ba71d_1.get()
        local_t2p_l254_9eb1c5a67d_2 = local_t2p_l254_9eb1c5a67d_2._value if not local_t2p_l254_9eb1c5a67d_2._state else local_t2p_l254_9eb1c5a67d_2.get()
        local_t2p_l255_f3b5395029_3 = local_t2p_l255_f3b5395029_3._value if not local_t2p_l255_f3b5395029_3._state else local_t2p_l255_f3b5395029_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a, unit_129b7a1e05cc, unit_767dd32693a4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_hostTextBox_260_6652767b6a = True
    try:
        value_5 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, "/dev/stdin", 0.0, "r", True)
        local_t2p_l256_f6bd75e590_5 = value_5
        value_7 = local_t2p_l256_f6bd75e590_5
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
        value_10 = value_9 != ""
        if value_10:
            value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native text measurement unavailable", True)
            value_12 = _Vector([], 0)
            local_t2p_l257_5f50f1db47_12 = _Cell(value_12)
            value_14 = local_t2p_l257_5f50f1db47_12
            value_15 = value_14
            raise _Return(value_15)
        else:
            pass
        value_16 = local_t2p_l256_f6bd75e590_5
        if value_16 is None:
            raise PortableFault(1, None)
        value_17 = value_16._value if not value_16._state else value_16.get()
        value_18 = (value_17._fields[9].get() if value_17._addressed & (1 << 9) else value_17._fields[9])
        value_19 = local_t2p_l256_f6bd75e590_5
        if value_19 is None:
            raise PortableFault(1, None)
        value_20 = value_19._value if not value_19._state else value_19.get()
        value_21 = (value_20._fields[10].get() if value_20._addressed & (1 << 10) else value_20._fields[10])
        value_22 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_18, value_21)
        local_t2p_l258_e93f55970c_22 = _Cell(value_22)
        value_24 = local_t2p_l258_e93f55970c_22
        value_25 = value_24
        local_t2p_l259_a965fa378c_25 = value_25
        value_27 = None
        try:
            try:
                value_29 = local_t2p_l252_8ef0626be3_0
                local_t2p_l260_14554628c3_29 = value_29
                value_31 = local_t2p_l260_14554628c3_29
                value_32 = value_31 == 0.0
                if value_32:
                    value_33 = "0"
                else:
                    value_34 = local_t2p_l260_14554628c3_29
                    value_35 = _t2p_float_text(value_34, 64, "Decimal")
                    value_33 = value_35
                value_36 = value_33
                value_37 = "T2_BROWSER_RANGE " + value_36
                value_38 = value_37 + " "
                value_39 = local_t2p_l253_976a7ba71d_1
                local_t2p_l261_2cf8e99793_39 = value_39
                value_41 = local_t2p_l261_2cf8e99793_39
                value_42 = value_41 == 0.0
                if value_42:
                    value_43 = "0"
                else:
                    value_44 = local_t2p_l261_2cf8e99793_39
                    value_45 = _t2p_float_text(value_44, 64, "Decimal")
                    value_43 = value_45
                value_46 = value_43
                value_47 = value_38 + value_46
                value_48 = value_47 + " "
                value_49 = local_t2p_l254_9eb1c5a67d_2
                local_t2p_l262_1a84a42345_49 = value_49
                value_51 = local_t2p_l262_1a84a42345_49
                value_52 = value_51 == 0.0
                if value_52:
                    value_53 = "0"
                else:
                    value_54 = local_t2p_l262_1a84a42345_49
                    value_55 = _t2p_float_text(value_54, 64, "Decimal")
                    value_53 = value_55
                value_56 = value_53
                value_57 = value_48 + value_56
                value_58 = value_57 + " "
                value_59 = local_t2p_l255_f3b5395029_3
                local_t2p_l263_8a9df07565_59 = value_59
                value_61 = local_t2p_l263_8a9df07565_59
                value_62 = value_61 == 0.0
                if value_62:
                    value_63 = "0"
                else:
                    value_64 = local_t2p_l263_8a9df07565_59
                    value_65 = _t2p_float_text(value_64, 64, "Decimal")
                    value_63 = value_65
                value_66 = value_63
                value_67 = value_58 + value_66
                value_68 = value_67
                sys.stdout.write(" ".join([value_68]) + "\n")
                value_69 = local_t2p_l259_a965fa378c_25
                value_70 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_69, 32.0, True)
                raise _Return(value_70)
            except _Thrown as value_28:
                raise
        except BaseException as value_28:
            value_27 = value_28
        if not isinstance(value_27, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_27):
                    value_71 = local_t2p_l259_a965fa378c_25
                    value_72 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_71, True)
            except BaseException as value_28:
                value_27 = value_28
        if value_27 is not None:
            raise value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_9613f5c29e = False
def fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_9613f5c29e(state, local_t2p_l292_88a9b18506_0, local_t2p_l293_f687b2b006_1, local_t2p_l294_45012bf809_2, local_t2p_l295_2000fa4f39_3, local_t2p_l296_e9b6d1fa5b_4, local_t2p_l297_2848b409cc_5, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_9613f5c29e"
    if not _by_value:
        local_t2p_l292_88a9b18506_0 = local_t2p_l292_88a9b18506_0._value if not local_t2p_l292_88a9b18506_0._state else local_t2p_l292_88a9b18506_0.get()
        local_t2p_l293_f687b2b006_1 = local_t2p_l293_f687b2b006_1._value if not local_t2p_l293_f687b2b006_1._state else local_t2p_l293_f687b2b006_1.get()
        local_t2p_l294_45012bf809_2 = local_t2p_l294_45012bf809_2._value if not local_t2p_l294_45012bf809_2._state else local_t2p_l294_45012bf809_2.get()
        local_t2p_l295_2000fa4f39_3 = local_t2p_l295_2000fa4f39_3._value if not local_t2p_l295_2000fa4f39_3._state else local_t2p_l295_2000fa4f39_3.get()
        local_t2p_l296_e9b6d1fa5b_4 = local_t2p_l296_e9b6d1fa5b_4._value if not local_t2p_l296_e9b6d1fa5b_4._state else local_t2p_l296_e9b6d1fa5b_4.get()
        local_t2p_l297_2848b409cc_5 = local_t2p_l297_2848b409cc_5._value if not local_t2p_l297_2848b409cc_5._state else local_t2p_l297_2848b409cc_5.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_9613f5c29e, unit_0090fdfaaad8, unit_129b7a1e05cc, unit_502dee50c8d5, unit_767dd32693a4, unit_85441b2ce661, unit_978244ecfe9e, unit_b534c5afe96c, unit_caa59d59ce3c
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_9613f5c29e:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_1 as unit_502dee50c8d5
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_9613f5c29e = True
    try:
        value_7 = local_t2p_l292_88a9b18506_0
        value_8 = local_t2p_l293_f687b2b006_1
        value_9 = value_7 == value_8
        if value_9:
            value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: distinct desktop pipes required", True)
        else:
            pass
        value_11 = local_t2p_l292_88a9b18506_0
        value_12 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af(state, value_11, True)
        local_t2p_l298_485020c907_12 = value_12
        value_14 = local_t2p_l293_f687b2b006_1
        value_15 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_documentDescrip_8659af80af(state, value_14, True)
        local_t2p_l299_75376850f1_15 = value_15
        value_17 = local_t2p_l296_e9b6d1fa5b_4
        value_18 = value_17.encode('utf-16-le')
        def value_19(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_20 = value_19(value_18)
        local_t2p_l300_5837fcac6d_20 = _Cell(value_20)
        value_22 = local_t2p_l300_5837fcac6d_20
        value_23 = value_22
        local_t2p_l301_ffbfeb1fe0_23 = value_23
        value_25 = local_t2p_l297_2848b409cc_5
        value_26 = value_25.encode('utf-16-le')
        def value_27(raw):
            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
        value_28 = value_27(value_26)
        local_t2p_l302_10e8864d93_28 = _Cell(value_28)
        value_30 = local_t2p_l302_10e8864d93_28
        value_31 = value_30
        local_t2p_l303_3e82642130_31 = value_31
        value_33 = _Vector([], 0)
        local_t2p_l304_f7bf752b09_33 = _Cell(value_33)
        value_35 = local_t2p_l304_f7bf752b09_33
        value_36 = value_35
        local_t2p_l305_b60955803d_36 = value_36
        value_38 = local_t2p_l301_ffbfeb1fe0_23
        if value_38 is None:
            raise PortableFault(1, None)
        value_39 = value_38._value if not value_38._state else value_38.get()
        value_40 = len(value_39.cells)
        value_41 = int(value_40) & ((1 << 64) - 1)
        value_42 = float(value_41)
        value_43 = value_42 > 2048.0
        value_44 = value_43
        if not value_43:
            value_45 = local_t2p_l303_3e82642130_31
            if value_45 is None:
                raise PortableFault(1, None)
            value_46 = value_45._value if not value_45._state else value_45.get()
            value_47 = len(value_46.cells)
            value_48 = int(value_47) & ((1 << 64) - 1)
            value_49 = float(value_48)
            value_50 = value_49 > 4194304.0
            value_44 = value_50
        if value_44:
            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop request exceeds size limit", True)
        else:
            pass
        value_52 = local_t2p_l305_b60955803d_36
        value_53 = local_t2p_l294_45012bf809_2
        value_54 = unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_pushWord_29736__549f8b6afb(state, value_52, value_53, True)
        value_55 = local_t2p_l305_b60955803d_36
        value_56 = local_t2p_l295_2000fa4f39_3
        value_57 = unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_pushWord_29736__549f8b6afb(state, value_55, value_56, True)
        value_58 = local_t2p_l305_b60955803d_36
        value_59 = local_t2p_l301_ffbfeb1fe0_23
        if value_59 is None:
            raise PortableFault(1, None)
        value_60 = value_59._value if not value_59._state else value_59.get()
        value_61 = len(value_60.cells)
        value_62 = int(value_61) & ((1 << 64) - 1)
        value_63 = float(value_62)
        value_64 = unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_pushWord_29736__549f8b6afb(state, value_58, value_63, True)
        value_65 = local_t2p_l305_b60955803d_36
        value_66 = local_t2p_l303_3e82642130_31
        if value_66 is None:
            raise PortableFault(1, None)
        value_67 = value_66._value if not value_66._state else value_66.get()
        value_68 = len(value_67.cells)
        value_69 = int(value_68) & ((1 << 64) - 1)
        value_70 = float(value_69)
        value_71 = unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_pushWord_29736__549f8b6afb(state, value_65, value_70, True)
        value_72 = local_t2p_l305_b60955803d_36
        value_73 = local_t2p_l301_ffbfeb1fe0_23
        value_74 = unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_pushUnits_29869_cad859d6b9(state, value_72, value_73, True)
        value_75 = local_t2p_l305_b60955803d_36
        value_76 = local_t2p_l303_3e82642130_31
        value_77 = unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_pushUnits_29869_cad859d6b9(state, value_75, value_76, True)
        value_78 = local_t2p_l299_75376850f1_15
        value_79 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_78, 0.0, "w", True)
        local_t2p_l306_e215249c92_79 = value_79
        value_81 = local_t2p_l306_e215249c92_79
        if value_81 is None:
            raise PortableFault(1, None)
        value_82 = value_81._value if not value_81._state else value_81.get()
        value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
        value_84 = value_83 != ""
        if value_84:
            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop request pipe unavailable", True)
        else:
            pass
        value_86 = local_t2p_l306_e215249c92_79
        if value_86 is None:
            raise PortableFault(1, None)
        value_87 = value_86._value if not value_86._state else value_86.get()
        value_88 = (value_87._fields[9].get() if value_87._addressed & (1 << 9) else value_87._fields[9])
        value_89 = local_t2p_l306_e215249c92_79
        if value_89 is None:
            raise PortableFault(1, None)
        value_90 = value_89._value if not value_89._state else value_89.get()
        value_91 = (value_90._fields[10].get() if value_90._addressed & (1 << 10) else value_90._fields[10])
        value_92 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_88, value_91)
        local_t2p_l307_165bfd6498_92 = _Cell(value_92)
        value_94 = local_t2p_l307_165bfd6498_92
        value_95 = value_94
        local_t2p_l308_3e54626ab3_95 = value_95
        value_97 = None
        try:
            try:
                local_t2p_l309_1a90556cb8_98 = 0.0
                while True:
                    value_100 = local_t2p_l309_1a90556cb8_98
                    value_101 = local_t2p_l305_b60955803d_36
                    if value_101 is None:
                        raise PortableFault(1, None)
                    value_102 = value_101._value if not value_101._state else value_101.get()
                    value_103 = len(value_102.cells)
                    value_104 = int(value_103) & ((1 << 64) - 1)
                    value_105 = float(value_104)
                    value_106 = value_100 < value_105
                    value_107 = value_106
                    if not value_107:
                        break
                    try:
                        value_108 = local_t2p_l308_3e54626ab3_95
                        value_109 = local_t2p_l305_b60955803d_36
                        value_110 = local_t2p_l309_1a90556cb8_98
                        value_111 = local_t2p_l305_b60955803d_36
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111._value if not value_111._state else value_111.get()
                        value_113 = len(value_112.cells)
                        value_114 = int(value_113) & ((1 << 64) - 1)
                        value_115 = float(value_114)
                        value_116 = local_t2p_l309_1a90556cb8_98
                        value_117 = value_115 - value_116
                        value_118 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea(state, value_108, value_109, value_110, value_117, True)
                        local_t2p_l310_3975a271aa_118 = value_118
                        value_120 = local_t2p_l310_3975a271aa_118
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120._value if not value_120._state else value_120.get()
                        value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                        value_123 = value_122 != ""
                        value_124 = value_123
                        if not value_123:
                            value_125 = local_t2p_l310_3975a271aa_118
                            if value_125 is None:
                                raise PortableFault(1, None)
                            value_126 = value_125._value if not value_125._state else value_125.get()
                            value_127 = (value_126._fields[3].get() if value_126._addressed & (1 << 3) else value_126._fields[3])
                            value_128 = value_127 <= 0.0
                            value_124 = value_128
                        value_129 = value_124
                        if not value_124:
                            value_130 = local_t2p_l310_3975a271aa_118
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130._value if not value_130._state else value_130.get()
                            value_132 = (value_131._fields[3].get() if value_131._addressed & (1 << 3) else value_131._fields[3])
                            value_133 = local_t2p_l305_b60955803d_36
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133._value if not value_133._state else value_133.get()
                            value_135 = len(value_134.cells)
                            value_136 = int(value_135) & ((1 << 64) - 1)
                            value_137 = float(value_136)
                            value_138 = local_t2p_l309_1a90556cb8_98
                            value_139 = value_137 - value_138
                            value_140 = value_132 > value_139
                            value_129 = value_140
                        if value_129:
                            def value_141():
                                nonlocal local_t2p_l292_88a9b18506_0, local_t2p_l293_f687b2b006_1, local_t2p_l294_45012bf809_2, local_t2p_l295_2000fa4f39_3, local_t2p_l296_e9b6d1fa5b_4, local_t2p_l297_2848b409cc_5, local_t2p_l298_485020c907_12, local_t2p_l299_75376850f1_15, local_t2p_l309_1a90556cb8_98
                                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop request transmission failed", True)
                            value_141()
                        else:
                            pass
                        value_143 = local_t2p_l309_1a90556cb8_98
                        value_144 = local_t2p_l310_3975a271aa_118
                        if value_144 is None:
                            raise PortableFault(1, None)
                        value_145 = value_144._value if not value_144._state else value_144.get()
                        value_146 = (value_145._fields[3].get() if value_145._addressed & (1 << 3) else value_145._fields[3])
                        value_147 = value_143 + value_146
                        local_t2p_l309_1a90556cb8_98 = value_147
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_98:
                raise
        except BaseException as value_98:
            value_97 = value_98
        if not isinstance(value_97, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_97):
                    value_148 = local_t2p_l308_3e54626ab3_95
                    value_149 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_148, True)
            except BaseException as value_98:
                value_97 = value_98
        if value_97 is not None:
            raise value_97
        value_150 = local_t2p_l298_485020c907_12
        value_151 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_150, 0.0, "r", True)
        local_t2p_l311_53ad2dc0e0_151 = value_151
        value_153 = local_t2p_l311_53ad2dc0e0_151
        if value_153 is None:
            raise PortableFault(1, None)
        value_154 = value_153._value if not value_153._state else value_153.get()
        value_155 = (value_154._fields[1].get() if value_154._addressed & (1 << 1) else value_154._fields[1])
        value_156 = value_155 != ""
        if value_156:
            value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop reply pipe unavailable", True)
        else:
            pass
        value_158 = local_t2p_l311_53ad2dc0e0_151
        if value_158 is None:
            raise PortableFault(1, None)
        value_159 = value_158._value if not value_158._state else value_158.get()
        value_160 = (value_159._fields[9].get() if value_159._addressed & (1 << 9) else value_159._fields[9])
        value_161 = local_t2p_l311_53ad2dc0e0_151
        if value_161 is None:
            raise PortableFault(1, None)
        value_162 = value_161._value if not value_161._state else value_161.get()
        value_163 = (value_162._fields[10].get() if value_162._addressed & (1 << 10) else value_162._fields[10])
        value_164 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_160, value_163)
        local_t2p_l312_ab6f8b126c_164 = _Cell(value_164)
        value_166 = local_t2p_l312_ab6f8b126c_164
        value_167 = value_166
        local_t2p_l313_f74b5ddcdd_167 = value_167
        value_169 = None
        try:
            try:
                value_171 = local_t2p_l313_f74b5ddcdd_167
                value_172 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_171, 8.0, True)
                local_t2p_l314_1c638b37ab_172 = value_172
                value_174 = local_t2p_l314_1c638b37ab_172
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174._value if not value_174._state else value_174.get()
                value_176 = len(value_175.cells)
                value_177 = int(value_176) & ((1 << 64) - 1)
                value_178 = float(value_177)
                value_179 = value_178 != 8.0
                if value_179:
                    value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop reply is missing", True)
                else:
                    pass
                value_181 = local_t2p_l314_1c638b37ab_172
                value_182 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_181, 0.0, True)
                local_t2p_l315_124c45f2b1_182 = value_182
                value_184 = local_t2p_l314_1c638b37ab_172
                value_185 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_184, 4.0, True)
                local_t2p_l316_152145f1e3_185 = value_185
                value_187 = local_t2p_l316_152145f1e3_185
                value_188 = value_187 > 4194304.0
                if value_188:
                    value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop reply exceeds size limit", True)
                else:
                    pass
                value_190 = local_t2p_l313_f74b5ddcdd_167
                value_191 = local_t2p_l316_152145f1e3_185
                value_192 = 2.0 * value_191
                value_193 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_190, value_192, True)
                local_t2p_l317_421895d534_193 = value_193
                value_195 = _Vector([], 0)
                local_t2p_l318_9016ab678c_195 = _Cell(value_195)
                value_197 = local_t2p_l318_9016ab678c_195
                value_198 = value_197
                local_t2p_l319_55f9447d0a_198 = value_198
                value_200 = local_t2p_l317_421895d534_193
                if value_200 is None:
                    raise PortableFault(1, None)
                value_201 = value_200._value if not value_200._state else value_200.get()
                value_202 = len(value_201.cells)
                value_203 = int(value_202) & ((1 << 64) - 1)
                value_204 = float(value_203)
                value_205 = local_t2p_l316_152145f1e3_185
                value_206 = 2.0 * value_205
                value_207 = value_204 != value_206
                if value_207:
                    value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: desktop reply is incomplete", True)
                else:
                    pass
                local_t2p_l320_011cf9de93_208 = 0.0
                while True:
                    value_210 = local_t2p_l320_011cf9de93_208
                    value_211 = local_t2p_l317_421895d534_193
                    if value_211 is None:
                        raise PortableFault(1, None)
                    value_212 = value_211._value if not value_211._state else value_211.get()
                    value_213 = len(value_212.cells)
                    value_214 = int(value_213) & ((1 << 64) - 1)
                    value_215 = float(value_214)
                    value_216 = value_210 < value_215
                    value_217 = value_216
                    if not value_217:
                        break
                    try:
                        def value_218():
                            nonlocal local_t2p_l292_88a9b18506_0, local_t2p_l293_f687b2b006_1, local_t2p_l294_45012bf809_2, local_t2p_l295_2000fa4f39_3, local_t2p_l296_e9b6d1fa5b_4, local_t2p_l297_2848b409cc_5, local_t2p_l298_485020c907_12, local_t2p_l299_75376850f1_15, local_t2p_l315_124c45f2b1_182, local_t2p_l316_152145f1e3_185, local_t2p_l320_011cf9de93_208
                            value_219 = local_t2p_l319_55f9447d0a_198
                            if value_219 is None:
                                raise PortableFault(1, None)
                            value_220 = value_219._value if not value_219._state else value_219.get()
                            value_221 = local_t2p_l317_421895d534_193
                            if value_221 is None:
                                raise PortableFault(1, None)
                            value_222 = value_221._value if not value_221._state else value_221.get()
                            value_223 = local_t2p_l320_011cf9de93_208
                            value_224 = value_223
                            if math.isnan(value_224):
                                value_224 = 0
                            elif math.isinf(value_224):
                                value_224 = ((1 << 64) - 1) if value_224 > 0 else 0
                            else:
                                value_224 = int(value_224)
                            value_225 = int(value_224) & ((1 << 64) - 1)
                            if value_225 < 0 or value_225 >= len(value_222.cells):
                                raise PortableFault(1, None)
                            value_226 = value_222.cells[value_225]
                            value_226 = value_226._value if not value_226._state else value_226.get()
                            value_227 = local_t2p_l317_421895d534_193
                            if value_227 is None:
                                raise PortableFault(1, None)
                            value_228 = value_227._value if not value_227._state else value_227.get()
                            value_229 = local_t2p_l320_011cf9de93_208
                            value_230 = value_229 + 1.0
                            value_231 = value_230
                            if math.isnan(value_231):
                                value_231 = 0
                            elif math.isinf(value_231):
                                value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                            else:
                                value_231 = int(value_231)
                            value_232 = int(value_231) & ((1 << 64) - 1)
                            if value_232 < 0 or value_232 >= len(value_228.cells):
                                raise PortableFault(1, None)
                            value_233 = value_228.cells[value_232]
                            value_233 = value_233._value if not value_233._state else value_233.get()
                            value_234 = 256.0 * value_233
                            value_235 = value_226 + value_234
                            value_236 = value_220.capacity
                            try:
                                value_220.cells.append(_Cell(value_235))
                                value_237 = len(value_220.cells)
                                value_220.capacity = value_236 if value_237 <= value_236 else max(value_237, max(1, value_236 * 2))
                                if value_220.capacity != value_236:
                                    value_220.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
                        value_218()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_238():
                            nonlocal local_t2p_l292_88a9b18506_0, local_t2p_l293_f687b2b006_1, local_t2p_l294_45012bf809_2, local_t2p_l295_2000fa4f39_3, local_t2p_l296_e9b6d1fa5b_4, local_t2p_l297_2848b409cc_5, local_t2p_l298_485020c907_12, local_t2p_l299_75376850f1_15, local_t2p_l315_124c45f2b1_182, local_t2p_l316_152145f1e3_185, local_t2p_l320_011cf9de93_208
                            value_239 = local_t2p_l320_011cf9de93_208
                            value_240 = value_239 + 2.0
                            local_t2p_l320_011cf9de93_208 = value_240
                        value_238()
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_241 = local_t2p_l315_124c45f2b1_182
                value_242 = local_t2p_l319_55f9447d0a_198
                if value_242 is None:
                    raise PortableFault(1, None)
                value_243 = value_242._value if not value_242._state else value_242.get()
                value_244 = 0.0
                if math.isnan(value_244):
                    value_244 = 0
                elif math.isinf(value_244):
                    value_244 = ((1 << 64) - 1) if value_244 > 0 else 0
                else:
                    value_244 = int(value_244)
                value_245 = int(value_244) & ((1 << 64) - 1)
                value_246 = local_t2p_l319_55f9447d0a_198
                if value_246 is None:
                    raise PortableFault(1, None)
                value_247 = value_246._value if not value_246._state else value_246.get()
                value_248 = len(value_247.cells)
                value_249 = int(value_248) & ((1 << 64) - 1)
                value_250 = float(value_249)
                value_251 = value_250
                if math.isnan(value_251):
                    value_251 = 0
                elif math.isinf(value_251):
                    value_251 = ((1 << 64) - 1) if value_251 > 0 else 0
                else:
                    value_251 = int(value_251)
                value_252 = int(value_251) & ((1 << 64) - 1)
                if value_245 < 0 or value_252 < value_245 or value_252 > len(value_243.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_253 = bytearray()
                for value_254 in range(value_245, value_252):
                    value_255 = value_243.cells[value_254]
                    value_255 = value_255._value if not value_255._state else value_255.get()
                    if not (0 <= value_255 <= 65535) or int(value_255) != value_255:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_256 = int(value_255)
                    value_253.append(value_256 & 255)
                    value_253.append(value_256 >> 8)
                try:
                    value_257 = value_253.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_258 = unit_b534c5afe96c.Type_t2p_rt_browser_program_ts_JsDesktopReply_5006b4c6aa(value_241, value_257)
                local_t2p_l321_fbd27d887b_258 = _Cell(value_258)
                value_260 = local_t2p_l321_fbd27d887b_258
                value_261 = value_260
                raise _Return(value_261)
            except _Thrown as value_170:
                raise
        except BaseException as value_170:
            value_169 = value_170
        if not isinstance(value_169, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_169):
                    value_262 = local_t2p_l313_f74b5ddcdd_167
                    value_263 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_262, True)
            except BaseException as value_170:
                value_169 = value_170
        if value_169 is not None:
            raise value_169
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_ea115b40c2(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_ea115b40c2"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266(state, local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266"
    if not _by_value:
        local_t2p_l336_38fbb941ca_0 = local_t2p_l336_38fbb941ca_0._value if not local_t2p_l336_38fbb941ca_0._state else local_t2p_l336_38fbb941ca_0.get()
        local_t2p_l337_e2a8cb9c5b_1 = local_t2p_l337_e2a8cb9c5b_1._value if not local_t2p_l337_e2a8cb9c5b_1._state else local_t2p_l337_e2a8cb9c5b_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266, unit_1fd1babd2492, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_a953c4e1df41
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3 import types as unit_a953c4e1df41
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266 = True
    try:
        value_3 = local_t2p_l337_e2a8cb9c5b_1
        value_4 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_a2feca32d4(state, value_3, True)
        value_5 = local_t2p_l337_e2a8cb9c5b_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "webPreferences", True)
        local_t2p_l338_73e917c1d2_6 = value_6
        value_8 = local_t2p_l338_73e917c1d2_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "nodeIntegration", True)
        local_t2p_l339_697156627f_9 = value_9
        value_11 = local_t2p_l338_73e917c1d2_6
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "contextIsolation", True)
        local_t2p_l340_8671252379_12 = value_12
        value_14 = local_t2p_l338_73e917c1d2_6
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "sandbox", True)
        local_t2p_l341_e05c5baa67_15 = value_15
        value_17 = local_t2p_l338_73e917c1d2_6
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "webSecurity", True)
        local_t2p_l342_b343c6b969_18 = value_18
        value_20 = local_t2p_l339_697156627f_9
        value_21 = value_20.tag
        value_22 = value_21 != 2
        value_23 = value_22
        if not value_22:
            value_24 = local_t2p_l339_697156627f_9
            if value_24.tag != 2:
                raise PortableFault(1, None)
            value_25 = (value_24._payload[0] if type(value_24._payload) is tuple else value_24._payload[0].get())
            value_23 = value_25
        value_26 = value_23
        if not value_23:
            value_27 = local_t2p_l340_8671252379_12
            value_28 = value_27.tag
            value_29 = value_28 != 2
            value_26 = value_29
        value_30 = value_26
        if not value_26:
            value_31 = local_t2p_l340_8671252379_12
            if value_31.tag != 2:
                raise PortableFault(1, None)
            value_32 = (value_31._payload[0] if type(value_31._payload) is tuple else value_31._payload[0].get())
            value_33 = not (value_32)
            value_30 = value_33
        value_34 = value_30
        if not value_30:
            value_35 = local_t2p_l341_e05c5baa67_15
            value_36 = value_35.tag
            value_37 = value_36 != 2
            value_34 = value_37
        value_38 = value_34
        if not value_34:
            value_39 = local_t2p_l341_e05c5baa67_15
            if value_39.tag != 2:
                raise PortableFault(1, None)
            value_40 = (value_39._payload[0] if type(value_39._payload) is tuple else value_39._payload[0].get())
            value_41 = not (value_40)
            value_38 = value_41
        value_42 = value_38
        if not value_38:
            value_43 = local_t2p_l342_b343c6b969_18
            value_44 = value_43.tag
            value_45 = value_44 != 2
            value_42 = value_45
        value_46 = value_42
        if not value_42:
            value_47 = local_t2p_l342_b343c6b969_18
            if value_47.tag != 2:
                raise PortableFault(1, None)
            value_48 = (value_47._payload[0] if type(value_47._payload) is tuple else value_47._payload[0].get())
            value_49 = not (value_48)
            value_46 = value_49
        if value_46:
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original main window preferences require their qualified isolation owner", True)
            return value_50
        else:
            pass
        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l343_a5205c3b57_51 = value_51
        value_53 = local_t2p_l336_38fbb941ca_0
        if value_53 is None:
            raise PortableFault(1, None)
        value_54 = value_53._value if not value_53._state else value_53.get()
        value_55 = local_t2p_l343_a5205c3b57_51
        value_56 = local_t2p_l337_e2a8cb9c5b_1
        value_57 = unit_a953c4e1df41.Type_t2p_rt_browser_replay_ts_ReplayWindow_71_8520b8e2ce(value_55, value_56, False)
        local_t2p_l344_14dfc5db96_57 = _Cell(value_57)
        value_59 = local_t2p_l344_14dfc5db96_57
        value_60 = value_59
        value_61 = value_54.capacity
        try:
            value_54.cells.append(_Cell(value_60))
            value_62 = len(value_54.cells)
            value_54.capacity = value_61 if value_62 <= value_61 else max(value_62, max(1, value_61 * 2))
            if value_54.capacity != value_61:
                value_54.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_63 = local_t2p_l343_a5205c3b57_51
        return value_63
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea(state, local_t2p_l357_942e417ea2_0, local_t2p_l358_0a0b7adb78_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea = True
    try:
        value_3 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d(state, local_t2p_l362_879b73cb89_0, local_t2p_l363_609a962c3d_1, local_t2p_l364_986e6144f4_2, local_t2p_l365_dc11485d25_3, local_t2p_l366_a68c10f84e_4, local_t2p_l367_14d9630820_5, local_t2p_l368_362cc58a57_6, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d"
    if not _by_value:
        local_t2p_l362_879b73cb89_0 = local_t2p_l362_879b73cb89_0._value if not local_t2p_l362_879b73cb89_0._state else local_t2p_l362_879b73cb89_0.get()
        local_t2p_l363_609a962c3d_1 = local_t2p_l363_609a962c3d_1._value if not local_t2p_l363_609a962c3d_1._state else local_t2p_l363_609a962c3d_1.get()
        local_t2p_l364_986e6144f4_2 = local_t2p_l364_986e6144f4_2._value if not local_t2p_l364_986e6144f4_2._state else local_t2p_l364_986e6144f4_2.get()
        local_t2p_l365_dc11485d25_3 = local_t2p_l365_dc11485d25_3._value if not local_t2p_l365_dc11485d25_3._state else local_t2p_l365_dc11485d25_3.get()
        local_t2p_l366_a68c10f84e_4 = local_t2p_l366_a68c10f84e_4._value if not local_t2p_l366_a68c10f84e_4._state else local_t2p_l366_a68c10f84e_4.get()
        local_t2p_l367_14d9630820_5 = local_t2p_l367_14d9630820_5._value if not local_t2p_l367_14d9630820_5._state else local_t2p_l367_14d9630820_5.get()
        local_t2p_l368_362cc58a57_6 = local_t2p_l368_362cc58a57_6._value if not local_t2p_l368_362cc58a57_6._state else local_t2p_l368_362cc58a57_6.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d, unit_1939b7e81368, unit_232313f05355, unit_83262983a516, unit_8be6cf453c95, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_07175a828d = True
    try:
        value_8 = local_t2p_l368_362cc58a57_6
        value_9 = local_t2p_l363_609a962c3d_1
        value_10 = local_t2p_l364_986e6144f4_2
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_10, True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l369_94f30f14f9_13 = _Cell(value_13)
        value_15 = local_t2p_l369_94f30f14f9_13
        value_16 = value_15
        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_8, value_9, value_16, True)
        local_t2p_l370_2b87c65c33_17 = value_17
        value_19 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_19, True)
        value_21 = state.global_t2p_rt_browser_replay_ts_operationKeys_6_8d919565f4
        value_21 = value_21._value if not value_21._state else value_21.get()
        value_22 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_20, "original application operations not linked", value_21, False, True)
        local_t2p_l371_6ecd3c440e_22 = value_22
        value_24 = state.global_t2p_rt_browser_replay_ts_installOperatio_ec0232d7e0
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = local_t2p_l371_6ecd3c440e_22
        if value_24 is None:
            raise PortableFault(1, None)
        value_26 = value_24.invoke(value_25)
        value_27 = state.global_t2p_rt_browser_replay_ts_bindHostService_016417c5c3
        value_27 = value_27._value if not value_27._state else value_27.get()
        value_28 = local_t2p_l371_6ecd3c440e_22
        if value_27 is None:
            raise PortableFault(1, None)
        value_29 = value_27.invoke(value_28)
        local_t2p_l372_e9c71ca793_29 = 0.0
        while True:
            value_31 = local_t2p_l372_e9c71ca793_29
            value_32 = state.global_t2p_rt_browser_replay_ts_serviceChannels_9a614cb950
            value_32 = value_32._value if not value_32._state else value_32.get()
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = len(value_33.cells)
            value_35 = int(value_34) & ((1 << 64) - 1)
            value_36 = float(value_35)
            value_37 = value_31 < value_36
            value_38 = value_37
            if not value_38:
                break
            try:
                value_39 = local_t2p_l371_6ecd3c440e_22
                value_40 = state.global_t2p_rt_browser_replay_ts_serviceChannels_9a614cb950
                value_40 = value_40._value if not value_40._state else value_40.get()
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40._value if not value_40._state else value_40.get()
                value_42 = local_t2p_l372_e9c71ca793_29
                value_43 = value_42
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_45 = value_41.cells[value_44]
                value_45 = value_45._value if not value_45._state else value_45.get()
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_39, value_47, True)
                value_49 = not (value_48)
                if value_49:
                    value_50 = local_t2p_l366_a68c10f84e_4
                    if value_50 is None:
                        raise PortableFault(1, None)
                    value_51 = value_50._value if not value_50._state else value_50.get()
                    value_52 = state.global_t2p_rt_browser_replay_ts_serviceChannels_9a614cb950
                    value_52 = value_52._value if not value_52._state else value_52.get()
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52._value if not value_52._state else value_52.get()
                    value_54 = local_t2p_l372_e9c71ca793_29
                    value_55 = value_54
                    if math.isnan(value_55):
                        value_55 = 0
                    elif math.isinf(value_55):
                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                    else:
                        value_55 = int(value_55)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    if value_56 < 0 or value_56 >= len(value_53.cells):
                        raise PortableFault(1, None)
                    value_57 = value_53.cells[value_56]
                    value_57 = value_57._value if not value_57._state else value_57.get()
                    if value_57 is None:
                        raise PortableFault(1, None)
                    value_58 = value_57._value if not value_57._state else value_57.get()
                    value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                    value_60 = value_51.capacity
                    try:
                        value_51.cells.append(_Cell(value_59))
                        value_61 = len(value_51.cells)
                        value_51.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                        if value_51.capacity != value_60:
                            value_51.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_62 = local_t2p_l372_e9c71ca793_29
                value_63 = value_62 + 1.0
                local_t2p_l372_e9c71ca793_29 = value_63
            except _Continue:
                continue
            except _Break:
                break
        value_64 = local_t2p_l367_14d9630820_5
        value_65 = local_t2p_l362_879b73cb89_0
        value_66 = local_t2p_l370_2b87c65c33_17
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l371_6ecd3c440e_22
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_67, value_69], 2)
        local_t2p_l373_fd1ef3ff75_70 = _Cell(value_70)
        value_72 = local_t2p_l373_fd1ef3ff75_70
        value_73 = value_72
        value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_64, value_65, value_73, True)
        def value_75():
            def invoke(argument0, argument1):
                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_75()
            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e17b5dcbea), (state, ))
        value_76 = value_75()
        value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_76, True)
        value_78 = local_t2p_l365_dc11485d25_3
        value_79 = _Cell(value_78)
        def value_80(capture0):
            def invoke(argument1, argument2):
                return unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_81 = capture0._value if not capture0._state else capture0.get()
                value_82 = _Cell(value_81)
                return value_80(value_82)
            return _Function(unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34, invoke, clone, state._function_code(unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34), (state, capture0,))
        value_83 = value_80(value_79)
        value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, "", 1.0, value_83, True)
        value_85 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_74, value_77, value_84, True)
        value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_86
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
        local_t2p_l408_0278637f05_2 = local_t2p_l408_0278637f05_2._value if not local_t2p_l408_0278637f05_2._state else local_t2p_l408_0278637f05_2.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da, unit_c790a5ee1f15, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da:
        from pcc_electron.runtime.units.runtime_source import electron_main_ipc_fccaee91e3 as unit_c790a5ee1f15
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da = True
    try:
        value_4 = local_t2p_l406_d8306e591d_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = len(value_5.cells)
        value_7 = int(value_6) & ((1 << 64) - 1)
        value_8 = float(value_7)
        value_9 = value_8 > 0.0
        if value_9:
            while True:
                value_10 = local_t2p_l406_d8306e591d_0
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10._value if not value_10._state else value_10.get()
                value_12 = 0.0
                if math.isnan(value_12):
                    value_12 = 0
                elif math.isinf(value_12):
                    value_12 = ((1 << 64) - 1) if value_12 > 0 else 0
                else:
                    value_12 = int(value_12)
                value_13 = int(value_12) & ((1 << 64) - 1)
                if value_13 < 0 or value_13 >= len(value_11.cells):
                    raise PortableFault(1, None)
                value_14 = value_11.cells[value_13]
                value_14 = value_14._value if not value_14._state else value_14.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14._value if not value_14._state else value_14.get()
                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                value_17 = unit_c790a5ee1f15.fn_t2p_rt_electron_main_ipc_ts_jsIpcMainTur_c2a8d6165e(state, value_16, True)
                value_18 = value_17
                if not value_18:
                    break
                try:
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    pass
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        while True:
            value_20 = local_t2p_l407_abe4c55afc_1
            if value_20 is None:
                raise PortableFault(1, None)
            value_21 = value_20._value if not value_20._state else value_20.get()
            value_22 = len(value_21.cells)
            value_23 = int(value_22) & ((1 << 64) - 1)
            value_24 = float(value_23)
            value_25 = value_24 > 0.0
            value_26 = value_25
            if not value_26:
                break
            try:
                value_27 = local_t2p_l407_abe4c55afc_1
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27._value if not value_27._state else value_27.get()
                value_29 = local_t2p_l407_abe4c55afc_1
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29._value if not value_29._state else value_29.get()
                value_31 = len(value_30.cells)
                value_32 = int(value_31) & ((1 << 64) - 1)
                value_33 = float(value_32)
                value_34 = value_33 - 1.0
                value_35 = value_34
                if math.isnan(value_35):
                    value_35 = 0
                elif math.isinf(value_35):
                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                else:
                    value_35 = int(value_35)
                value_36 = int(value_35) & ((1 << 64) - 1)
                if value_36 < 0 or value_36 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_37 = value_28.cells[value_36]
                value_37 = value_37._value if not value_37._state else value_37.get()
                local_t2p_l409_9f61996219_37 = value_37
                value_39 = local_t2p_l407_abe4c55afc_1
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39._value if not value_39._state else value_39.get()
                value_41 = len(value_40.cells)
                value_42 = int(value_41) & ((1 << 64) - 1)
                value_43 = value_42 > 0
                if value_43:
                    value_44 = local_t2p_l407_abe4c55afc_1
                    value_45 = local_t2p_l407_abe4c55afc_1
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45._value if not value_45._state else value_45.get()
                    value_47 = len(value_46.cells)
                    value_48 = int(value_47) & ((1 << 64) - 1)
                    value_49 = value_48 - 1
                    value_50 = int(value_49) & ((1 << 64) - 1)
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_51 = value_44._value if not value_44._state else value_44.get()
                    if value_50 < 0 or value_50 > len(value_51.cells):
                        raise PortableFault(1, None)
                    for value_52 in value_51.cells[value_50:]:
                        value_52.clear()
                    del value_51.cells[value_50:]
                else:
                    pass
                value_53 = local_t2p_l409_9f61996219_37
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_57 = _Vector([], 0)
                local_t2p_l410_988862de5b_57 = _Cell(value_57)
                value_59 = local_t2p_l410_988862de5b_57
                value_60 = value_59
                value_61 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_55, value_56, value_60, True)
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
        value_63 = local_t2p_l408_0278637f05_2
        if value_63 is None:
            raise PortableFault(1, None)
        value_64 = value_63._value if not value_63._state else value_63.get()
        value_65 = len(value_64.cells)
        value_66 = int(value_65) & ((1 << 64) - 1)
        value_67 = float(value_66)
        value_68 = value_67 > 0.0
        if value_68:
            value_69 = local_t2p_l408_0278637f05_2
            if value_69 is None:
                raise PortableFault(1, None)
            value_70 = value_69._value if not value_69._state else value_69.get()
            value_71 = 0.0
            if math.isnan(value_71):
                value_71 = 0
            elif math.isinf(value_71):
                value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
            else:
                value_71 = int(value_71)
            value_72 = int(value_71) & ((1 << 64) - 1)
            if value_72 < 0 or value_72 >= len(value_70.cells):
                raise PortableFault(1, None)
            value_73 = value_70.cells[value_72]
            value_73 = value_73._value if not value_73._state else value_73.get()
            raise _Thrown("_exception_e18b50ad06c684", value_73, True)
        else:
            pass
        return None
    except _Return as returned:
        return returned.value
