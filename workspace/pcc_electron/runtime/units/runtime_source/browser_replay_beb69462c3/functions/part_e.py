# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_documentClicks__49b7c81e7f = False
def fn_t2p_rt_browser_replay_ts_documentClicks__49b7c81e7f(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_documentClicks__49b7c81e7f"
    if not _by_value:
        local_t2p_l13_7c5e0b83ce_0 = local_t2p_l13_7c5e0b83ce_0._value if not local_t2p_l13_7c5e0b83ce_0._state else local_t2p_l13_7c5e0b83ce_0.get()
        local_t2p_l14_1e0578a88a_1 = local_t2p_l14_1e0578a88a_1._value if not local_t2p_l14_1e0578a88a_1._state else local_t2p_l14_1e0578a88a_1.get()
        local_t2p_l15_c11a0aeb31_2 = local_t2p_l15_c11a0aeb31_2._value if not local_t2p_l15_c11a0aeb31_2._state else local_t2p_l15_c11a0aeb31_2.get()
    global _linked_fn_t2p_rt_browser_replay_ts_documentClicks__49b7c81e7f, unit_0090fdfaaad8, unit_129b7a1e05cc, unit_5194114b9483, unit_53e69988cd49, unit_557cc4ea44b0, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_767dd32693a4, unit_8971d3305883, unit_978244ecfe9e, unit_afafec92a2a5, unit_b534c5afe96c, unit_bc6bfd611a40, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_documentClicks__49b7c81e7f:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_6 as unit_8971d3305883
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_documentClicks__49b7c81e7f = True
    try:
        value_4 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "TAGC_DOCUMENT_CLICKS", True)
        local_t2p_l16_0ee134e0ea_4 = value_4
        value_6 = local_t2p_l16_0ee134e0ea_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
        value_9 = not (value_8)
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l16_0ee134e0ea_4
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
            value_14 = value_13 != "1"
            value_10 = value_14
        if value_10:
            raise _Return(None)
        else:
            pass
        value_15 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, "/dev/stdin", 0.0, "r", True)
        local_t2p_l17_abcbcd630c_15 = value_15
        value_17 = local_t2p_l17_abcbcd630c_15
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
        value_20 = value_19 != ""
        if value_20:
            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native document input unavailable", True)
            raise _Return(None)
        else:
            pass
        value_22 = local_t2p_l17_abcbcd630c_15
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = (value_23._fields[9].get() if value_23._addressed & (1 << 9) else value_23._fields[9])
        value_25 = local_t2p_l17_abcbcd630c_15
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[10].get() if value_26._addressed & (1 << 10) else value_26._fields[10])
        value_28 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_24, value_27)
        local_t2p_l18_8601e4b9fd_28 = _Cell(value_28)
        value_30 = local_t2p_l18_8601e4b9fd_28
        value_31 = value_30
        local_t2p_l19_4c1a73dcb3_31 = value_31
        value_33 = local_t2p_l13_7c5e0b83ce_0
        if value_33 is None:
            raise PortableFault(1, None)
        value_34 = value_33._value if not value_33._state else value_33.get()
        value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
        local_t2p_l20_414de710bd_35 = value_35
        value_37 = local_t2p_l20_414de710bd_35
        if value_37 is None:
            raise PortableFault(1, None)
        value_38 = value_37._value if not value_37._state else value_37.get()
        value_39 = (value_38._fields[10].get() if value_38._addressed & (1 << 10) else value_38._fields[10])
        if value_39 is None:
            raise PortableFault(1, None)
        value_40 = value_39._value if not value_39._state else value_39.get()
        value_41 = (value_40._fields[3].get() if value_40._addressed & (1 << 3) else value_40._fields[3])
        value_42 = not (value_41)
        if value_42:
            value_43 = local_t2p_l20_414de710bd_35
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = (value_44._fields[10].get() if value_44._addressed & (1 << 10) else value_44._fields[10])
            def value_46():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_4_9fbb9076d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_46()
                return _Function(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_4_9fbb9076d6, invoke, clone, state._function_code(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_4_9fbb9076d6), (state, ))
            value_47 = value_46()
            value_48 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusHo_2f9a0548a6(state, value_45, False, value_47, True)
        else:
            pass
        local_t2p_l21_5df930dc86_48 = 1.0
        value_50 = None
        try:
            try:
                while True:
                    value_52 = True
                    if not value_52:
                        break
                    try:
                        value_53 = local_t2p_l19_4c1a73dcb3_31
                        value_54 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_53, 8.0, True)
                        local_t2p_l22_ac72df1520_54 = value_54
                        value_56 = local_t2p_l22_ac72df1520_54
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56._value if not value_56._state else value_56.get()
                        value_58 = len(value_57.cells)
                        value_59 = int(value_58) & ((1 << 64) - 1)
                        value_60 = float(value_59)
                        value_61 = value_60 == 0.0
                        if value_61:
                            def value_62():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48
                                raise _Return(None)
                            value_62()
                        else:
                            pass
                        value_63 = local_t2p_l22_ac72df1520_54
                        value_64 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_63, 0.0, True)
                        local_t2p_l23_70c7383ef8_64 = value_64
                        value_66 = local_t2p_l22_ac72df1520_54
                        value_67 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_66, 4.0, True)
                        local_t2p_l24_80c640f929_67 = value_67
                        value_69 = local_t2p_l24_80c640f929_67
                        value_70 = value_69 >= 2147483648.0
                        local_t2p_l25_e68f9c066f_70 = value_70
                        value_72 = local_t2p_l25_e68f9c066f_70
                        if value_72:
                            value_74 = local_t2p_l24_80c640f929_67
                            value_75 = value_74 - 2147483648.0
                            value_73 = value_75
                        else:
                            value_76 = local_t2p_l24_80c640f929_67
                            value_73 = value_76
                        local_t2p_l26_3953cfda15_76 = value_73
                        local_t2p_l27_bbe1d21ecf_77 = ""
                        value_79 = local_t2p_l25_e68f9c066f_70
                        if value_79:
                            def value_80():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77
                                value_81 = local_t2p_l19_4c1a73dcb3_31
                                value_82 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_81, 4.0, True)
                                local_t2p_l28_fa5f01525c_82 = value_82
                                value_84 = local_t2p_l28_fa5f01525c_82
                                if value_84 is None:
                                    raise PortableFault(1, None)
                                value_85 = value_84._value if not value_84._state else value_84.get()
                                value_86 = len(value_85.cells)
                                value_87 = int(value_86) & ((1 << 64) - 1)
                                value_88 = float(value_87)
                                value_89 = value_88 != 4.0
                                if value_89:
                                    value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: incomplete native edit", True)
                                    raise _Return(None)
                                else:
                                    pass
                                value_91 = local_t2p_l28_fa5f01525c_82
                                value_92 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_91, 0.0, True)
                                local_t2p_l29_4c5d1997b2_92 = value_92
                                value_94 = local_t2p_l29_4c5d1997b2_92
                                value_95 = value_94 > 8192.0
                                value_96 = value_95
                                if not value_95:
                                    value_97 = local_t2p_l29_4c5d1997b2_92
                                    if 2.0 == 0.0:
                                        value_98 = float('nan')
                                    else:
                                        try:
                                            value_98 = math.fmod(value_97, 2.0)
                                        except ValueError:
                                            value_98 = float('nan')
                                    value_99 = value_98 != 0.0
                                    value_96 = value_99
                                if value_96:
                                    value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native edit size", True)
                                    raise _Return(None)
                                else:
                                    pass
                                value_101 = local_t2p_l19_4c1a73dcb3_31
                                value_102 = local_t2p_l29_4c5d1997b2_92
                                value_103 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_101, value_102, True)
                                local_t2p_l30_f4b3324412_103 = value_103
                                value_105 = local_t2p_l30_f4b3324412_103
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105._value if not value_105._state else value_105.get()
                                value_107 = len(value_106.cells)
                                value_108 = int(value_107) & ((1 << 64) - 1)
                                value_109 = float(value_108)
                                value_110 = local_t2p_l29_4c5d1997b2_92
                                value_111 = value_109 != value_110
                                if value_111:
                                    value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: incomplete native edit", True)
                                    raise _Return(None)
                                else:
                                    pass
                                value_113 = _Vector([], 0)
                                local_t2p_l31_c45a39a612_113 = _Cell(value_113)
                                value_115 = local_t2p_l31_c45a39a612_113
                                value_116 = value_115
                                local_t2p_l32_adacdc6612_116 = value_116
                                local_t2p_l33_2273933e52_117 = 0.0
                                while True:
                                    value_119 = local_t2p_l33_2273933e52_117
                                    value_120 = local_t2p_l30_f4b3324412_103
                                    if value_120 is None:
                                        raise PortableFault(1, None)
                                    value_121 = value_120._value if not value_120._state else value_120.get()
                                    value_122 = len(value_121.cells)
                                    value_123 = int(value_122) & ((1 << 64) - 1)
                                    value_124 = float(value_123)
                                    value_125 = value_119 < value_124
                                    value_126 = value_125
                                    if not value_126:
                                        break
                                    try:
                                        value_127 = local_t2p_l32_adacdc6612_116
                                        if value_127 is None:
                                            raise PortableFault(1, None)
                                        value_128 = value_127._value if not value_127._state else value_127.get()
                                        value_129 = local_t2p_l30_f4b3324412_103
                                        if value_129 is None:
                                            raise PortableFault(1, None)
                                        value_130 = value_129._value if not value_129._state else value_129.get()
                                        value_131 = local_t2p_l33_2273933e52_117
                                        value_132 = value_131
                                        if math.isnan(value_132):
                                            value_132 = 0
                                        elif math.isinf(value_132):
                                            value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                        else:
                                            value_132 = int(value_132)
                                        value_133 = int(value_132) & ((1 << 64) - 1)
                                        if value_133 < 0 or value_133 >= len(value_130.cells):
                                            raise PortableFault(1, None)
                                        value_134 = value_130.cells[value_133]
                                        value_134 = value_134._value if not value_134._state else value_134.get()
                                        value_135 = local_t2p_l30_f4b3324412_103
                                        if value_135 is None:
                                            raise PortableFault(1, None)
                                        value_136 = value_135._value if not value_135._state else value_135.get()
                                        value_137 = local_t2p_l33_2273933e52_117
                                        value_138 = value_137 + 1.0
                                        value_139 = value_138
                                        if math.isnan(value_139):
                                            value_139 = 0
                                        elif math.isinf(value_139):
                                            value_139 = ((1 << 64) - 1) if value_139 > 0 else 0
                                        else:
                                            value_139 = int(value_139)
                                        value_140 = int(value_139) & ((1 << 64) - 1)
                                        if value_140 < 0 or value_140 >= len(value_136.cells):
                                            raise PortableFault(1, None)
                                        value_141 = value_136.cells[value_140]
                                        value_141 = value_141._value if not value_141._state else value_141.get()
                                        value_142 = 256.0 * value_141
                                        value_143 = value_134 + value_142
                                        value_144 = value_128.capacity
                                        try:
                                            value_128.cells.append(_Cell(value_143))
                                            value_145 = len(value_128.cells)
                                            value_128.capacity = value_144 if value_145 <= value_144 else max(value_145, max(1, value_144 * 2))
                                            if value_128.capacity != value_144:
                                                value_128.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        value_146 = local_t2p_l33_2273933e52_117
                                        value_147 = value_146 + 2.0
                                        local_t2p_l33_2273933e52_117 = value_147
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                                value_148 = local_t2p_l32_adacdc6612_116
                                if value_148 is None:
                                    raise PortableFault(1, None)
                                value_149 = value_148._value if not value_148._state else value_148.get()
                                value_150 = 0.0
                                if math.isnan(value_150):
                                    value_150 = 0
                                elif math.isinf(value_150):
                                    value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                else:
                                    value_150 = int(value_150)
                                value_151 = int(value_150) & ((1 << 64) - 1)
                                value_152 = local_t2p_l32_adacdc6612_116
                                if value_152 is None:
                                    raise PortableFault(1, None)
                                value_153 = value_152._value if not value_152._state else value_152.get()
                                value_154 = len(value_153.cells)
                                value_155 = int(value_154) & ((1 << 64) - 1)
                                value_156 = float(value_155)
                                value_157 = value_156
                                if math.isnan(value_157):
                                    value_157 = 0
                                elif math.isinf(value_157):
                                    value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
                                else:
                                    value_157 = int(value_157)
                                value_158 = int(value_157) & ((1 << 64) - 1)
                                if value_151 < 0 or value_158 < value_151 or value_158 > len(value_149.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_159 = bytearray()
                                for value_160 in range(value_151, value_158):
                                    value_161 = value_149.cells[value_160]
                                    value_161 = value_161._value if not value_161._state else value_161.get()
                                    if not (0 <= value_161 <= 65535) or int(value_161) != value_161:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_162 = int(value_161)
                                    value_159.append(value_162 & 255)
                                    value_159.append(value_162 >> 8)
                                try:
                                    value_163 = value_159.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                local_t2p_l27_bbe1d21ecf_77 = value_163
                            value_80()
                        else:
                            pass
                        value_164 = local_t2p_l20_414de710bd_35
                        if value_164 is None:
                            raise PortableFault(1, None)
                        value_165 = value_164._value if not value_164._state else value_164.get()
                        value_166 = (value_165._fields[1].get() if value_165._addressed & (1 << 1) else value_165._fields[1])
                        if value_166 is None:
                            raise PortableFault(1, None)
                        value_167 = value_166._value if not value_166._state else value_166.get()
                        value_168 = (value_167._fields[0].get() if value_167._addressed & (1 << 0) else value_167._fields[0])
                        local_t2p_l34_ff37ecc8ca_168 = value_168
                        value_170 = local_t2p_l23_70c7383ef8_64
                        value_171 = local_t2p_l21_5df930dc86_48
                        value_172 = value_170 != value_171
                        value_173 = value_172
                        if not value_172:
                            value_174 = local_t2p_l26_3953cfda15_76
                            value_175 = local_t2p_l34_ff37ecc8ca_168
                            if value_175 is None:
                                raise PortableFault(1, None)
                            value_176 = value_175._value if not value_175._state else value_175.get()
                            value_177 = (value_176._fields[1].get() if value_176._addressed & (1 << 1) else value_176._fields[1])
                            if value_177 is None:
                                raise PortableFault(1, None)
                            value_178 = value_177._value if not value_177._state else value_177.get()
                            value_179 = len(value_178.cells)
                            value_180 = int(value_179) & ((1 << 64) - 1)
                            value_181 = float(value_180)
                            value_182 = value_174 >= value_181
                            value_173 = value_182
                        if value_173:
                            def value_183():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77
                                raise _Continue()
                            value_183()
                        else:
                            pass
                        value_184 = local_t2p_l34_ff37ecc8ca_168
                        if value_184 is None:
                            raise PortableFault(1, None)
                        value_185 = value_184._value if not value_184._state else value_184.get()
                        value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
                        if value_186 is None:
                            raise PortableFault(1, None)
                        value_187 = value_186._value if not value_186._state else value_186.get()
                        value_188 = local_t2p_l26_3953cfda15_76
                        value_189 = value_188
                        if math.isnan(value_189):
                            value_189 = 0
                        elif math.isinf(value_189):
                            value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                        else:
                            value_189 = int(value_189)
                        value_190 = int(value_189) & ((1 << 64) - 1)
                        if value_190 < 0 or value_190 >= len(value_187.cells):
                            raise PortableFault(1, None)
                        value_191 = value_187.cells[value_190]
                        value_191 = value_191._value if not value_191._state else value_191.get()
                        local_t2p_l35_b2aa569bbd_191 = value_191
                        value_193 = local_t2p_l34_ff37ecc8ca_168
                        value_194 = local_t2p_l26_3953cfda15_76
                        value_195 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_193, value_194, "disabled", True)
                        value_196 = value_195.tag
                        value_197 = value_196 != 1
                        if value_197:
                            def value_198():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77
                                raise _Continue()
                            value_198()
                        else:
                            pass
                        value_199 = local_t2p_l25_e68f9c066f_70
                        if value_199:
                            def value_200():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77
                                value_201 = local_t2p_l34_ff37ecc8ca_168
                                value_202 = local_t2p_l26_3953cfda15_76
                                value_203 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_201, value_202, "type", True)
                                local_t2p_l36_817f2a98e4_203 = value_203
                                value_205 = local_t2p_l35_b2aa569bbd_191
                                if value_205 is None:
                                    raise PortableFault(1, None)
                                value_206 = value_205._value if not value_205._state else value_205.get()
                                value_207 = (value_206._fields[2].get() if value_206._addressed & (1 << 2) else value_206._fields[2])
                                value_208 = value_207 != "input"
                                value_209 = value_208
                                if not value_208:
                                    value_210 = local_t2p_l36_817f2a98e4_203
                                    value_211 = value_210.tag
                                    value_212 = value_211 != 4
                                    value_209 = value_212
                                value_213 = value_209
                                if not value_209:
                                    value_214 = local_t2p_l36_817f2a98e4_203
                                    if value_214.tag != 4:
                                        raise PortableFault(1, None)
                                    value_215 = (value_214._payload[0] if type(value_214._payload) is tuple else value_214._payload[0].get())
                                    value_216 = value_215 != "password"
                                    value_213 = value_216
                                if value_213:
                                    raise _Continue()
                                else:
                                    pass
                            value_200()
                        else:
                            def value_217():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77
                                value_218 = local_t2p_l35_b2aa569bbd_191
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218._value if not value_218._state else value_218.get()
                                value_220 = (value_219._fields[2].get() if value_219._addressed & (1 << 2) else value_219._fields[2])
                                value_221 = value_220 != "button"
                                if value_221:
                                    raise _Continue()
                                else:
                                    pass
                            value_217()
                        value_222 = local_t2p_l26_3953cfda15_76
                        local_t2p_l37_91a9f6584d_222 = value_222
                        local_t2p_l38_1ba6fabe56_223 = False
                        while True:
                            value_225 = local_t2p_l37_91a9f6584d_222
                            value_226 = value_225 >= 0.0
                            value_227 = value_226
                            if not value_227:
                                break
                            try:
                                def value_228():
                                    nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77, local_t2p_l37_91a9f6584d_222, local_t2p_l38_1ba6fabe56_223
                                    value_229 = local_t2p_l34_ff37ecc8ca_168
                                    value_230 = local_t2p_l37_91a9f6584d_222
                                    value_231 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_229, value_230, "hidden", True)
                                    value_232 = value_231.tag
                                    value_233 = value_232 != 1
                                    if value_233:
                                        local_t2p_l38_1ba6fabe56_223 = True
                                    else:
                                        pass
                                    value_234 = local_t2p_l37_91a9f6584d_222
                                    value_235 = value_234 == 0.0
                                    if value_235:
                                        raise _Break()
                                    else:
                                        pass
                                    value_236 = local_t2p_l34_ff37ecc8ca_168
                                    if value_236 is None:
                                        raise PortableFault(1, None)
                                    value_237 = value_236._value if not value_236._state else value_236.get()
                                    value_238 = (value_237._fields[1].get() if value_237._addressed & (1 << 1) else value_237._fields[1])
                                    if value_238 is None:
                                        raise PortableFault(1, None)
                                    value_239 = value_238._value if not value_238._state else value_238.get()
                                    value_240 = local_t2p_l37_91a9f6584d_222
                                    value_241 = value_240
                                    if math.isnan(value_241):
                                        value_241 = 0
                                    elif math.isinf(value_241):
                                        value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                                    else:
                                        value_241 = int(value_241)
                                    value_242 = int(value_241) & ((1 << 64) - 1)
                                    if value_242 < 0 or value_242 >= len(value_239.cells):
                                        raise PortableFault(1, None)
                                    value_243 = value_239.cells[value_242]
                                    value_243 = value_243._value if not value_243._state else value_243.get()
                                    if value_243 is None:
                                        raise PortableFault(1, None)
                                    value_244 = value_243._value if not value_243._state else value_243.get()
                                    value_245 = (value_244._fields[5].get() if value_244._addressed & (1 << 5) else value_244._fields[5])
                                    local_t2p_l37_91a9f6584d_222 = value_245
                                value_228()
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
                        value_246 = local_t2p_l38_1ba6fabe56_223
                        value_247 = value_246
                        if not value_246:
                            value_248 = local_t2p_l37_91a9f6584d_222
                            value_249 = value_248 != 0.0
                            value_247 = value_249
                        if value_247:
                            def value_250():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77, local_t2p_l37_91a9f6584d_222, local_t2p_l38_1ba6fabe56_223
                                raise _Continue()
                            value_250()
                        else:
                            pass
                        value_251 = local_t2p_l20_414de710bd_35
                        if value_251 is None:
                            raise PortableFault(1, None)
                        value_252 = value_251._value if not value_251._state else value_251.get()
                        value_253 = (value_252._fields[1].get() if value_252._addressed & (1 << 1) else value_252._fields[1])
                        value_254 = local_t2p_l26_3953cfda15_76
                        value_255 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_253, value_254, True)
                        local_t2p_l39_f5e4bdac94_255 = value_255
                        value_257 = local_t2p_l25_e68f9c066f_70
                        if value_257:
                            def value_258():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77, local_t2p_l37_91a9f6584d_222, local_t2p_l38_1ba6fabe56_223
                                value_259 = local_t2p_l20_414de710bd_35
                                if value_259 is None:
                                    raise PortableFault(1, None)
                                value_260 = value_259._value if not value_259._state else value_259.get()
                                value_261 = (value_260._fields[8].get() if value_260._addressed & (1 << 8) else value_260._fields[8])
                                value_262 = local_t2p_l26_3953cfda15_76
                                value_263 = local_t2p_l27_bbe1d21ecf_77
                                value_264 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_688fa5a609(state, value_261, value_262, value_263, True)
                            value_258()
                        else:
                            pass
                        value_265 = local_t2p_l20_414de710bd_35
                        if value_265 is None:
                            raise PortableFault(1, None)
                        value_266 = value_265._value if not value_265._state else value_265.get()
                        value_267 = (value_266._fields[3].get() if value_266._addressed & (1 << 3) else value_266._fields[3])
                        value_268 = local_t2p_l25_e68f9c066f_70
                        if value_268:
                            value_269 = "input"
                        else:
                            value_269 = "click"
                        value_270 = local_t2p_l25_e68f9c066f_70
                        value_271 = not (value_270)
                        value_272 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_267, "Event", value_269, True, value_271, True, True, True)
                        local_t2p_l40_8779ef86a9_272 = value_272
                        value_274 = local_t2p_l20_414de710bd_35
                        if value_274 is None:
                            raise PortableFault(1, None)
                        value_275 = value_274._value if not value_274._state else value_274.get()
                        value_276 = (value_275._fields[3].get() if value_275._addressed & (1 << 3) else value_275._fields[3])
                        value_277 = local_t2p_l39_f5e4bdac94_255
                        value_278 = local_t2p_l40_8779ef86a9_272
                        value_279 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_276, value_277, value_278, True)
                        value_280 = local_t2p_l25_e68f9c066f_70
                        value_281 = not (value_280)
                        if value_281:
                            def value_282():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77, local_t2p_l37_91a9f6584d_222, local_t2p_l38_1ba6fabe56_223
                                value_283 = local_t2p_l20_414de710bd_35
                                if value_283 is None:
                                    raise PortableFault(1, None)
                                value_284 = value_283._value if not value_283._state else value_283.get()
                                value_285 = (value_284._fields[3].get() if value_284._addressed & (1 << 3) else value_284._fields[3])
                                value_286 = local_t2p_l26_3953cfda15_76
                                value_287 = local_t2p_l40_8779ef86a9_272
                                value_288 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, value_285, value_286, value_287, True)
                            value_282()
                        else:
                            pass
                        value_289 = local_t2p_l14_1e0578a88a_1
                        if value_289 is None:
                            raise PortableFault(1, None)
                        value_290 = value_289.invoke()
                        value_291 = local_t2p_l20_414de710bd_35
                        if value_291 is None:
                            raise PortableFault(1, None)
                        value_292 = value_291._value if not value_291._state else value_291.get()
                        value_293 = (value_292._fields[13].get() if value_292._addressed & (1 << 13) else value_292._fields[13])
                        value_294 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_293, True)
                        while True:
                            value_295 = local_t2p_l13_7c5e0b83ce_0
                            value_296 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, value_295, True)
                            value_297 = value_296
                            if not value_297:
                                break
                            try:
                                def value_298():
                                    nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77, local_t2p_l37_91a9f6584d_222, local_t2p_l38_1ba6fabe56_223
                                    value_299 = local_t2p_l20_414de710bd_35
                                    if value_299 is None:
                                        raise PortableFault(1, None)
                                    value_300 = value_299._value if not value_299._state else value_299.get()
                                    value_301 = (value_300._fields[13].get() if value_300._addressed & (1 << 13) else value_300._fields[13])
                                    value_302 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_301, True)
                                value_298()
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
                        value_303 = local_t2p_l20_414de710bd_35
                        value_304 = unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9(state, value_303, True)
                        value_305 = local_t2p_l21_5df930dc86_48
                        value_306 = value_305 + 1.0
                        local_t2p_l21_5df930dc86_48 = value_306
                        value_307 = local_t2p_l15_c11a0aeb31_2
                        if value_307 is None:
                            raise PortableFault(1, None)
                        value_308 = value_307.invoke()
                        value_309 = local_t2p_l20_414de710bd_35
                        if value_309 is None:
                            raise PortableFault(1, None)
                        value_310 = value_309._value if not value_309._state else value_309.get()
                        value_311 = (value_310._fields[13].get() if value_310._addressed & (1 << 13) else value_310._fields[13])
                        if value_311 is None:
                            raise PortableFault(1, None)
                        value_312 = value_311._value if not value_311._state else value_311.get()
                        value_313 = (value_312._fields[1].get() if value_312._addressed & (1 << 1) else value_312._fields[1])
                        if value_313 is None:
                            raise PortableFault(1, None)
                        value_314 = value_313._value if not value_313._state else value_313.get()
                        value_315 = len(value_314.cells)
                        value_316 = int(value_315) & ((1 << 64) - 1)
                        value_317 = float(value_316)
                        value_318 = value_317 > 0.0
                        if value_318:
                            def value_319():
                                nonlocal local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1, local_t2p_l15_c11a0aeb31_2, local_t2p_l21_5df930dc86_48, local_t2p_l23_70c7383ef8_64, local_t2p_l24_80c640f929_67, local_t2p_l25_e68f9c066f_70, local_t2p_l26_3953cfda15_76, local_t2p_l27_bbe1d21ecf_77, local_t2p_l37_91a9f6584d_222, local_t2p_l38_1ba6fabe56_223
                                value_320 = local_t2p_l20_414de710bd_35
                                if value_320 is None:
                                    raise PortableFault(1, None)
                                value_321 = value_320._value if not value_320._state else value_320.get()
                                value_322 = (value_321._fields[13].get() if value_321._addressed & (1 << 13) else value_321._fields[13])
                                value_323 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_322, 50.0, True)
                            value_319()
                        else:
                            pass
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
            except _Thrown as value_51:
                raise
        except BaseException as value_51:
            value_50 = value_51
        if not isinstance(value_50, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_50):
                    value_324 = local_t2p_l19_4c1a73dcb3_31
                    value_325 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_324, True)
            except BaseException as value_51:
                value_50 = value_51
        if value_50 is not None:
            raise value_50
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145 = False
def fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145, unit_0090fdfaaad8
    if not _linked_fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        _linked_fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145 = True
    try:
        value_3 = local_t2p_l163_2b47db7f96_0
        value_4 = local_t2p_l164_eedf7b2887_1
        value_5 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_3, value_4, True)
        local_t2p_l165_e9f40e69ab_5 = value_5
        value_7 = local_t2p_l165_e9f40e69ab_5
        value_8 = value_7 < 2147483648.0
        if value_8:
            value_10 = local_t2p_l165_e9f40e69ab_5
            value_9 = value_10
        else:
            value_11 = local_t2p_l165_e9f40e69ab_5
            value_12 = value_11 - 4294967296.0
            value_9 = value_12
        return value_9
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394(state, local_t2p_l329_66e44cccec_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394"
    if not _by_value:
        local_t2p_l329_66e44cccec_0 = local_t2p_l329_66e44cccec_0._value if not local_t2p_l329_66e44cccec_0._state else local_t2p_l329_66e44cccec_0.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394 = True
    try:
        value_2 = local_t2p_l329_66e44cccec_0
        if value_2 is None:
            raise PortableFault(1, None)
        value_3 = value_2._value if not value_2._state else value_2.get()
        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
        value_5 = "t2p: Electron IPC host handler is not connected: " + value_4
        value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea(state, local_t2p_l330_a7a556d2e6_0, local_t2p_l331_04a0b96ad3_1, local_t2p_l332_2e8e5cea2c_2, local_t2p_l333_c4a0bbdee7_3, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea"
    if not _by_value:
        local_t2p_l330_a7a556d2e6_0 = local_t2p_l330_a7a556d2e6_0._value if not local_t2p_l330_a7a556d2e6_0._state else local_t2p_l330_a7a556d2e6_0.get()
        local_t2p_l331_04a0b96ad3_1 = local_t2p_l331_04a0b96ad3_1._value if not local_t2p_l331_04a0b96ad3_1._state else local_t2p_l331_04a0b96ad3_1.get()
        local_t2p_l332_2e8e5cea2c_2 = local_t2p_l332_2e8e5cea2c_2._value if not local_t2p_l332_2e8e5cea2c_2._state else local_t2p_l332_2e8e5cea2c_2.get()
        local_t2p_l333_c4a0bbdee7_3 = local_t2p_l333_c4a0bbdee7_3._value if not local_t2p_l333_c4a0bbdee7_3._state else local_t2p_l333_c4a0bbdee7_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea, unit_41a0f735a912, unit_59bd8e19b0fc
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_49fa626aea = True
    try:
        value_5 = local_t2p_l333_c4a0bbdee7_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
        if value_7 is None:
            raise PortableFault(1, None)
        value_8 = value_7._value if not value_7._state else value_7.get()
        value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
        value_10 = local_t2p_l331_04a0b96ad3_1
        value_11 = local_t2p_l333_c4a0bbdee7_3
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
        value_16 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_15)
        local_t2p_l334_b526001ead_16 = _Cell(value_16)
        value_18 = local_t2p_l334_b526001ead_16
        value_19 = value_18
        def value_20():
            def invoke(argument0):
                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394(state, _Cell(argument0))
            def clone():
                return value_20()
            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_680325c394), (state, ))
        value_21 = value_20()
        value_22 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_c78a0e1c99(state, value_9, value_10, value_19, value_21, True)
        local_t2p_l335_a902c26e78_22 = value_22
        value_24 = local_t2p_l332_2e8e5cea2c_2
        if value_24 is None:
            raise PortableFault(1, None)
        value_25 = value_24._value if not value_24._state else value_24.get()
        value_26 = local_t2p_l335_a902c26e78_22
        value_27 = value_25.capacity
        try:
            value_25.cells.append(_Cell(value_26))
            value_28 = len(value_25.cells)
            value_25.capacity = value_27 if value_28 <= value_27 else max(value_28, max(1, value_27 * 2))
            if value_25.capacity != value_27:
                value_25.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_29 = local_t2p_l335_a902c26e78_22
        value_30 = local_t2p_l330_a7a556d2e6_0
        value_31 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3a25e9c5df(state, value_29, value_30, True)
        value_32 = "t2p-browser-replay: original preload initialization completed"
        sys.stdout.write(" ".join([value_32]) + "\n")
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_34b2de9253(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_34b2de9253"
    try:
        return None
    except _Return as returned:
        return returned.value
