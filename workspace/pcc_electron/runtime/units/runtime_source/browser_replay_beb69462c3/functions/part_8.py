# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f0ca758b48 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f0ca758b48(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4, local_t2p_l64_adcd6ff785_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f0ca758b48"
    if not _by_value:
        local_t2p_l59_1390630493_0 = local_t2p_l59_1390630493_0._value if not local_t2p_l59_1390630493_0._state else local_t2p_l59_1390630493_0.get()
        local_t2p_l60_9f8a8b22eb_1 = local_t2p_l60_9f8a8b22eb_1._value if not local_t2p_l60_9f8a8b22eb_1._state else local_t2p_l60_9f8a8b22eb_1.get()
        local_t2p_l61_2f58a2b6a6_2 = local_t2p_l61_2f58a2b6a6_2._value if not local_t2p_l61_2f58a2b6a6_2._state else local_t2p_l61_2f58a2b6a6_2.get()
        local_t2p_l62_b3013a9588_3 = local_t2p_l62_b3013a9588_3._value if not local_t2p_l62_b3013a9588_3._state else local_t2p_l62_b3013a9588_3.get()
        local_t2p_l63_db453540ac_4 = local_t2p_l63_db453540ac_4._value if not local_t2p_l63_db453540ac_4._state else local_t2p_l63_db453540ac_4.get()
        local_t2p_l64_adcd6ff785_5 = local_t2p_l64_adcd6ff785_5._value if not local_t2p_l64_adcd6ff785_5._state else local_t2p_l64_adcd6ff785_5.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f0ca758b48, unit_a5245738e9c6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f0ca758b48:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_f0ca758b48 = True
    try:
        value_7 = local_t2p_l59_1390630493_0
        value_8 = local_t2p_l60_9f8a8b22eb_1
        value_9 = local_t2p_l61_2f58a2b6a6_2
        value_10 = local_t2p_l62_b3013a9588_3
        value_11 = local_t2p_l63_db453540ac_4
        value_12 = local_t2p_l64_adcd6ff785_5
        value_13 = _Vector([], 0)
        local_t2p_l65_f9c133897b_13 = _Cell(value_13)
        value_15 = local_t2p_l65_f9c133897b_13
        value_16 = value_15
        value_17 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_preloadReplay_8_2f8014c1ee(state, value_7, value_8, value_9, value_10, value_11, value_12, value_16, False, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_917ea2c09b = False
def fn_t2p_rt_browser_replay_ts_jsBrowserWindow_917ea2c09b(state, local_t2p_l166_17780fbaaa_0, local_t2p_l167_539316a31d_1, local_t2p_l168_b0cb593167_2, local_t2p_l169_cfb1510321_3, _by_value=False) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserWindow_917ea2c09b"
    if not _by_value:
        local_t2p_l166_17780fbaaa_0 = local_t2p_l166_17780fbaaa_0._value if not local_t2p_l166_17780fbaaa_0._state else local_t2p_l166_17780fbaaa_0.get()
        local_t2p_l167_539316a31d_1 = local_t2p_l167_539316a31d_1._value if not local_t2p_l167_539316a31d_1._state else local_t2p_l167_539316a31d_1.get()
        local_t2p_l168_b0cb593167_2 = local_t2p_l168_b0cb593167_2._value if not local_t2p_l168_b0cb593167_2._state else local_t2p_l168_b0cb593167_2.get()
        local_t2p_l169_cfb1510321_3 = local_t2p_l169_cfb1510321_3._value if not local_t2p_l169_cfb1510321_3._state else local_t2p_l169_cfb1510321_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_917ea2c09b, unit_0090fdfaaad8, unit_5194114b9483, unit_978244ecfe9e, unit_bf1fa2fbb3cc
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_917ea2c09b:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_917ea2c09b = True
    try:
        value_5 = local_t2p_l168_b0cb593167_2
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = len(value_6.cells)
        value_8 = int(value_7) & ((1 << 64) - 1)
        value_9 = float(value_8)
        value_10 = value_9 != 16.0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l168_b0cb593167_2
            value_13 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_12, 0.0, True)
            value_14 = local_t2p_l167_539316a31d_1
            value_15 = value_13 != value_14
            value_11 = value_15
        value_16 = value_11
        if not value_11:
            value_17 = local_t2p_l168_b0cb593167_2
            value_18 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_17, 12.0, True)
            value_19 = local_t2p_l169_cfb1510321_3
            if value_19 is None:
                raise PortableFault(1, None)
            value_20 = value_19._value if not value_19._state else value_19.get()
            value_21 = len(value_20.cells)
            value_22 = int(value_21) & ((1 << 64) - 1)
            value_23 = float(value_22)
            value_24 = value_18 != value_23
            value_16 = value_24
        value_25 = value_16
        if not value_16:
            value_26 = local_t2p_l169_cfb1510321_3
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_30 > 8192.0
            value_25 = value_31
        if value_25:
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native event record", True)
            return False
        else:
            pass
        value_33 = local_t2p_l168_b0cb593167_2
        value_34 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_33, 4.0, True)
        local_t2p_l170_ee05324780_34 = value_34
        value_36 = local_t2p_l168_b0cb593167_2
        value_37 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_36, 8.0, True)
        local_t2p_l171_a234491217_37 = value_37
        value_39 = local_t2p_l170_ee05324780_34
        value_40 = value_39 > 8.0
        value_41 = value_40
        if not value_40:
            value_42 = local_t2p_l170_ee05324780_34
            value_43 = value_42 == 1.0
            if value_43:
                value_45 = local_t2p_l169_cfb1510321_3
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45._value if not value_45._state else value_45.get()
                value_47 = len(value_46.cells)
                value_48 = int(value_47) & ((1 << 64) - 1)
                value_49 = float(value_48)
                value_50 = value_49 != 28.0
                value_44 = value_50
            else:
                value_51 = local_t2p_l170_ee05324780_34
                value_52 = value_51 == 2.0
                if value_52:
                    value_54 = local_t2p_l169_cfb1510321_3
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54._value if not value_54._state else value_54.get()
                    value_56 = len(value_55.cells)
                    value_57 = int(value_56) & ((1 << 64) - 1)
                    value_58 = float(value_57)
                    value_59 = value_58 == 0.0
                    value_60 = value_59
                    if not value_59:
                        value_61 = local_t2p_l169_cfb1510321_3
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61._value if not value_61._state else value_61.get()
                        value_63 = len(value_62.cells)
                        value_64 = int(value_63) & ((1 << 64) - 1)
                        value_65 = float(value_64)
                        if 2.0 == 0.0:
                            value_66 = float('nan')
                        else:
                            try:
                                value_66 = math.fmod(value_65, 2.0)
                            except ValueError:
                                value_66 = float('nan')
                        value_67 = value_66 != 0.0
                        value_60 = value_67
                    value_53 = value_60
                else:
                    value_68 = local_t2p_l169_cfb1510321_3
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68._value if not value_68._state else value_68.get()
                    value_70 = len(value_69.cells)
                    value_71 = int(value_70) & ((1 << 64) - 1)
                    value_72 = float(value_71)
                    value_73 = value_72 != 0.0
                    value_53 = value_73
                value_44 = value_53
            value_41 = value_44
        value_74 = value_41
        if not value_41:
            value_75 = local_t2p_l170_ee05324780_34
            value_76 = value_75 == 0.0
            value_77 = value_76
            if not value_76:
                value_78 = local_t2p_l170_ee05324780_34
                value_79 = value_78 >= 6.0
                value_77 = value_79
            if value_77:
                value_81 = local_t2p_l171_a234491217_37
                value_82 = value_81 != 0.0
                value_80 = value_82
            else:
                value_83 = local_t2p_l171_a234491217_37
                value_84 = value_83 < 1.0
                value_85 = value_84
                if not value_84:
                    value_86 = local_t2p_l171_a234491217_37
                    value_87 = local_t2p_l166_17780fbaaa_0
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87._value if not value_87._state else value_87.get()
                    value_89 = (value_88._fields[1].get() if value_88._addressed & (1 << 1) else value_88._fields[1])
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89._value if not value_89._state else value_89.get()
                    value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                    if value_91 is None:
                        raise PortableFault(1, None)
                    value_92 = value_91._value if not value_91._state else value_91.get()
                    value_93 = (value_92._fields[1].get() if value_92._addressed & (1 << 1) else value_92._fields[1])
                    if value_93 is None:
                        raise PortableFault(1, None)
                    value_94 = value_93._value if not value_93._state else value_93.get()
                    value_95 = len(value_94.cells)
                    value_96 = int(value_95) & ((1 << 64) - 1)
                    value_97 = float(value_96)
                    value_98 = value_86 >= value_97
                    value_85 = value_98
                value_80 = value_85
            value_74 = value_80
        if value_74:
            value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native event shape", True)
            return False
        else:
            pass
        value_100 = local_t2p_l170_ee05324780_34
        value_101 = value_100 == 6.0
        if value_101:
            return False
        else:
            pass
        value_102 = local_t2p_l166_17780fbaaa_0
        if value_102 is None:
            raise PortableFault(1, None)
        value_103 = value_102._value if not value_102._state else value_102.get()
        value_104 = (value_103._fields[10].get() if value_103._addressed & (1 << 10) else value_103._fields[10])
        local_t2p_l172_329f1406cf_104 = value_104
        value_106 = local_t2p_l170_ee05324780_34
        value_107 = value_106 == 7.0
        value_108 = value_107
        if not value_107:
            value_109 = local_t2p_l170_ee05324780_34
            value_110 = value_109 == 8.0
            value_108 = value_110
        if value_108:
            value_111 = local_t2p_l172_329f1406cf_104
            value_112 = local_t2p_l170_ee05324780_34
            value_113 = value_112 == 7.0
            value_114 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13(state, value_111, value_113, True)
        else:
            pass
        value_115 = local_t2p_l170_ee05324780_34
        value_116 = value_115 == 1.0
        if value_116:
            value_117 = _Vector([], 0)
            local_t2p_l173_06567c6827_117 = _Cell(value_117)
            value_119 = local_t2p_l173_06567c6827_117
            value_120 = value_119
            local_t2p_l174_40543aba3e_120 = value_120
            local_t2p_l175_9a4619eb6b_121 = 0.0
            while True:
                value_123 = local_t2p_l175_9a4619eb6b_121
                value_124 = value_123 < 7.0
                value_125 = value_124
                if not value_125:
                    break
                try:
                    value_126 = local_t2p_l174_40543aba3e_120
                    if value_126 is None:
                        raise PortableFault(1, None)
                    value_127 = value_126._value if not value_126._state else value_126.get()
                    value_128 = local_t2p_l169_cfb1510321_3
                    value_129 = local_t2p_l175_9a4619eb6b_121
                    value_130 = value_129 * 4.0
                    value_131 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_signed_17330____9f7c860145(state, value_128, value_130, True)
                    value_132 = value_127.capacity
                    try:
                        value_127.cells.append(_Cell(value_131))
                        value_133 = len(value_127.cells)
                        value_127.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                        if value_127.capacity != value_132:
                            value_127.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_134 = local_t2p_l175_9a4619eb6b_121
                    value_135 = value_134 + 1.0
                    local_t2p_l175_9a4619eb6b_121 = value_135
                except _Continue:
                    continue
                except _Break:
                    break
            value_136 = local_t2p_l174_40543aba3e_120
            if value_136 is None:
                raise PortableFault(1, None)
            value_137 = value_136._value if not value_136._state else value_136.get()
            value_138 = 6.0
            if math.isnan(value_138):
                value_138 = 0
            elif math.isinf(value_138):
                value_138 = ((1 << 64) - 1) if value_138 > 0 else 0
            else:
                value_138 = int(value_138)
            value_139 = int(value_138) & ((1 << 64) - 1)
            if value_139 < 0 or value_139 >= len(value_137.cells):
                raise PortableFault(1, None)
            value_140 = value_137.cells[value_139]
            value_140 = value_140._value if not value_140._state else value_140.get()
            value_141 = value_140 < 0.0
            value_142 = value_141
            if not value_141:
                value_143 = local_t2p_l174_40543aba3e_120
                if value_143 is None:
                    raise PortableFault(1, None)
                value_144 = value_143._value if not value_143._state else value_143.get()
                value_145 = 6.0
                if math.isnan(value_145):
                    value_145 = 0
                elif math.isinf(value_145):
                    value_145 = ((1 << 64) - 1) if value_145 > 0 else 0
                else:
                    value_145 = int(value_145)
                value_146 = int(value_145) & ((1 << 64) - 1)
                if value_146 < 0 or value_146 >= len(value_144.cells):
                    raise PortableFault(1, None)
                value_147 = value_144.cells[value_146]
                value_147 = value_147._value if not value_147._state else value_147.get()
                value_148 = value_147 > 15.0
                value_142 = value_148
            if value_142:
                value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid input modifiers", True)
                return False
            else:
                pass
            value_150 = local_t2p_l172_329f1406cf_104
            value_151 = local_t2p_l171_a234491217_37
            value_152 = local_t2p_l174_40543aba3e_120
            value_153 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022(state, value_150, value_151, value_152, True)
        else:
            pass
        value_154 = local_t2p_l170_ee05324780_34
        value_155 = value_154 == 2.0
        if value_155:
            value_156 = _Vector([], 0)
            local_t2p_l176_e12fe5541c_156 = _Cell(value_156)
            value_158 = local_t2p_l176_e12fe5541c_156
            value_159 = value_158
            local_t2p_l177_6943ff4e80_159 = value_159
            local_t2p_l178_3fae759af4_160 = 0.0
            while True:
                value_162 = local_t2p_l178_3fae759af4_160
                value_163 = local_t2p_l169_cfb1510321_3
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163._value if not value_163._state else value_163.get()
                value_165 = len(value_164.cells)
                value_166 = int(value_165) & ((1 << 64) - 1)
                value_167 = float(value_166)
                value_168 = value_162 < value_167
                value_169 = value_168
                if not value_169:
                    break
                try:
                    value_170 = local_t2p_l177_6943ff4e80_159
                    if value_170 is None:
                        raise PortableFault(1, None)
                    value_171 = value_170._value if not value_170._state else value_170.get()
                    value_172 = local_t2p_l169_cfb1510321_3
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172._value if not value_172._state else value_172.get()
                    value_174 = local_t2p_l178_3fae759af4_160
                    value_175 = value_174
                    if math.isnan(value_175):
                        value_175 = 0
                    elif math.isinf(value_175):
                        value_175 = ((1 << 64) - 1) if value_175 > 0 else 0
                    else:
                        value_175 = int(value_175)
                    value_176 = int(value_175) & ((1 << 64) - 1)
                    if value_176 < 0 or value_176 >= len(value_173.cells):
                        raise PortableFault(1, None)
                    value_177 = value_173.cells[value_176]
                    value_177 = value_177._value if not value_177._state else value_177.get()
                    value_178 = local_t2p_l169_cfb1510321_3
                    if value_178 is None:
                        raise PortableFault(1, None)
                    value_179 = value_178._value if not value_178._state else value_178.get()
                    value_180 = local_t2p_l178_3fae759af4_160
                    value_181 = value_180 + 1.0
                    value_182 = value_181
                    if math.isnan(value_182):
                        value_182 = 0
                    elif math.isinf(value_182):
                        value_182 = ((1 << 64) - 1) if value_182 > 0 else 0
                    else:
                        value_182 = int(value_182)
                    value_183 = int(value_182) & ((1 << 64) - 1)
                    if value_183 < 0 or value_183 >= len(value_179.cells):
                        raise PortableFault(1, None)
                    value_184 = value_179.cells[value_183]
                    value_184 = value_184._value if not value_184._state else value_184.get()
                    value_185 = 256.0 * value_184
                    value_186 = value_177 + value_185
                    value_187 = value_171.capacity
                    try:
                        value_171.cells.append(_Cell(value_186))
                        value_188 = len(value_171.cells)
                        value_171.capacity = value_187 if value_188 <= value_187 else max(value_188, max(1, value_187 * 2))
                        if value_171.capacity != value_187:
                            value_171.owner = object()
                    except (MemoryError, OverflowError):
                        raise PortableFault(1, None)
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    value_189 = local_t2p_l178_3fae759af4_160
                    value_190 = value_189 + 2.0
                    local_t2p_l178_3fae759af4_160 = value_190
                except _Continue:
                    continue
                except _Break:
                    break
            value_191 = local_t2p_l172_329f1406cf_104
            value_192 = local_t2p_l171_a234491217_37
            value_193 = local_t2p_l177_6943ff4e80_159
            if value_193 is None:
                raise PortableFault(1, None)
            value_194 = value_193._value if not value_193._state else value_193.get()
            value_195 = 0.0
            if math.isnan(value_195):
                value_195 = 0
            elif math.isinf(value_195):
                value_195 = ((1 << 64) - 1) if value_195 > 0 else 0
            else:
                value_195 = int(value_195)
            value_196 = int(value_195) & ((1 << 64) - 1)
            value_197 = local_t2p_l177_6943ff4e80_159
            if value_197 is None:
                raise PortableFault(1, None)
            value_198 = value_197._value if not value_197._state else value_197.get()
            value_199 = len(value_198.cells)
            value_200 = int(value_199) & ((1 << 64) - 1)
            value_201 = float(value_200)
            value_202 = value_201
            if math.isnan(value_202):
                value_202 = 0
            elif math.isinf(value_202):
                value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
            else:
                value_202 = int(value_202)
            value_203 = int(value_202) & ((1 << 64) - 1)
            if value_196 < 0 or value_203 < value_196 or value_203 > len(value_194.cells):
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_204 = bytearray()
            for value_205 in range(value_196, value_203):
                value_206 = value_194.cells[value_205]
                value_206 = value_206._value if not value_206._state else value_206.get()
                if not (0 <= value_206 <= 65535) or int(value_206) != value_206:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_207 = int(value_206)
                value_204.append(value_207 & 255)
                value_204.append(value_207 >> 8)
            try:
                value_208 = value_204.decode('utf-16-le')
            except UnicodeDecodeError:
                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
            value_209 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e(state, value_191, value_192, "insertText", value_208, True)
        else:
            pass
        value_210 = local_t2p_l170_ee05324780_34
        value_211 = value_210 >= 3.0
        value_212 = value_211
        if value_211:
            value_213 = local_t2p_l170_ee05324780_34
            value_214 = value_213 <= 5.0
            value_212 = value_214
        if value_212:
            value_215 = local_t2p_l172_329f1406cf_104
            value_216 = local_t2p_l171_a234491217_37
            value_217 = local_t2p_l170_ee05324780_34
            value_218 = value_217 == 3.0
            value_219 = local_t2p_l170_ee05324780_34
            value_220 = value_219 == 5.0
            value_221 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff(state, value_215, value_216, value_218, value_220, True)
        else:
            pass
        return True
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712(state, local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712"
    if not _by_value:
        local_t2p_l351_b2d5fd1391_0 = local_t2p_l351_b2d5fd1391_0._value if not local_t2p_l351_b2d5fd1391_0._state else local_t2p_l351_b2d5fd1391_0.get()
        local_t2p_l352_a99d0414e6_1 = local_t2p_l352_a99d0414e6_1._value if not local_t2p_l352_a99d0414e6_1._state else local_t2p_l352_a99d0414e6_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712, unit_978244ecfe9e, unit_a5245738e9c6, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712 = True
    try:
        value_3 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31(state)
        value_4 = value_3
        if value_3:
            value_5 = local_t2p_l351_b2d5fd1391_0
            if value_5 is None:
                raise PortableFault(1, None)
            value_6 = value_5._value if not value_5._state else value_5.get()
            value_7 = len(value_6.cells)
            value_8 = int(value_7) & ((1 << 64) - 1)
            value_9 = float(value_8)
            value_10 = value_9 == 1.0
            value_4 = value_10
        value_11 = value_4
        if value_4:
            value_12 = local_t2p_l351_b2d5fd1391_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = 0.0
            if math.isnan(value_14):
                value_14 = 0
            elif math.isinf(value_14):
                value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
            else:
                value_14 = int(value_14)
            value_15 = int(value_14) & ((1 << 64) - 1)
            if value_15 < 0 or value_15 >= len(value_13.cells):
                raise PortableFault(1, None)
            value_16 = value_13.cells[value_15]
            value_16 = value_16._value if not value_16._state else value_16.get()
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
            value_19 = local_t2p_l352_a99d0414e6_1
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_18, value_19, True)
            value_11 = value_20
        value_21 = value_11
        if value_11:
            value_22 = local_t2p_l351_b2d5fd1391_0
            if value_22 is None:
                raise PortableFault(1, None)
            value_23 = value_22._value if not value_22._state else value_22.get()
            value_24 = 0.0
            if math.isnan(value_24):
                value_24 = 0
            elif math.isinf(value_24):
                value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
            else:
                value_24 = int(value_24)
            value_25 = int(value_24) & ((1 << 64) - 1)
            if value_25 < 0 or value_25 >= len(value_23.cells):
                raise PortableFault(1, None)
            value_26 = value_23.cells[value_25]
            value_26 = value_26._value if not value_26._state else value_26.get()
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
            value_29 = not (value_28)
            value_21 = value_29
        if value_21:
            return None
        else:
            pass
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original main window presentation requires the native PCC-GUI owner", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192(state, local_t2p_l451_be64301109_0, local_t2p_l452_bb5b1c697e_1, local_t2p_l453_89415d9cf4_2, local_t2p_l454_5c168e2a85_3, local_t2p_l455_0676711305_4, local_t2p_l456_b9221b7e47_5, local_t2p_l457_5c93c63624_6, local_t2p_l458_738c2d6f83_7, local_t2p_l459_f025a8fe43_8, local_t2p_l460_9b507ad7c4_9, local_t2p_l461_2459c399db_10, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192"
    if not _by_value:
        local_t2p_l451_be64301109_0 = local_t2p_l451_be64301109_0._value if not local_t2p_l451_be64301109_0._state else local_t2p_l451_be64301109_0.get()
        local_t2p_l452_bb5b1c697e_1 = local_t2p_l452_bb5b1c697e_1._value if not local_t2p_l452_bb5b1c697e_1._state else local_t2p_l452_bb5b1c697e_1.get()
        local_t2p_l453_89415d9cf4_2 = local_t2p_l453_89415d9cf4_2._value if not local_t2p_l453_89415d9cf4_2._state else local_t2p_l453_89415d9cf4_2.get()
        local_t2p_l454_5c168e2a85_3 = local_t2p_l454_5c168e2a85_3._value if not local_t2p_l454_5c168e2a85_3._state else local_t2p_l454_5c168e2a85_3.get()
        local_t2p_l455_0676711305_4 = local_t2p_l455_0676711305_4._value if not local_t2p_l455_0676711305_4._state else local_t2p_l455_0676711305_4.get()
        local_t2p_l456_b9221b7e47_5 = local_t2p_l456_b9221b7e47_5._value if not local_t2p_l456_b9221b7e47_5._state else local_t2p_l456_b9221b7e47_5.get()
        local_t2p_l457_5c93c63624_6 = local_t2p_l457_5c93c63624_6._value if not local_t2p_l457_5c93c63624_6._state else local_t2p_l457_5c93c63624_6.get()
        local_t2p_l458_738c2d6f83_7 = local_t2p_l458_738c2d6f83_7._value if not local_t2p_l458_738c2d6f83_7._state else local_t2p_l458_738c2d6f83_7.get()
        local_t2p_l459_f025a8fe43_8 = local_t2p_l459_f025a8fe43_8._value if not local_t2p_l459_f025a8fe43_8._state else local_t2p_l459_f025a8fe43_8.get()
        local_t2p_l460_9b507ad7c4_9 = local_t2p_l460_9b507ad7c4_9._value if not local_t2p_l460_9b507ad7c4_9._state else local_t2p_l460_9b507ad7c4_9.get()
        local_t2p_l461_2459c399db_10 = local_t2p_l461_2459c399db_10._value if not local_t2p_l461_2459c399db_10._state else local_t2p_l461_2459c399db_10.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192, unit_211ccd2b3946
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_5 as unit_211ccd2b3946
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_7496f7f192 = True
    try:
        value_12 = local_t2p_l458_738c2d6f83_7
        value_13 = value_12 < 0.0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l458_738c2d6f83_7
            value_16 = local_t2p_l452_bb5b1c697e_1
            if value_16 is None:
                raise PortableFault(1, None)
            value_17 = value_16._value if not value_16._state else value_16.get()
            value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
            if value_18 is None:
                raise PortableFault(1, None)
            value_19 = value_18._value if not value_18._state else value_18.get()
            value_20 = len(value_19.cells)
            value_21 = int(value_20) & ((1 << 64) - 1)
            value_22 = float(value_21)
            value_23 = value_15 >= value_22
            value_14 = value_23
        value_24 = value_14
        if not value_14:
            value_25 = local_t2p_l451_be64301109_0
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = (value_26._fields[13].get() if value_26._addressed & (1 << 13) else value_26._fields[13])
            if value_27 is None:
                raise PortableFault(1, None)
            value_28 = value_27._value if not value_27._state else value_27.get()
            value_29 = (value_28._fields[7].get() if value_28._addressed & (1 << 7) else value_28._fields[7])
            value_24 = value_29
        if value_24:
            value_30 = _Vector([], 0)
            local_t2p_l462_8dbc4a143e_30 = _Cell(value_30)
            value_32 = local_t2p_l462_8dbc4a143e_30
            value_33 = value_32
            return value_33
        else:
            pass
        value_34 = local_t2p_l454_5c168e2a85_3
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = local_t2p_l452_bb5b1c697e_1
        if value_36 is None:
            raise PortableFault(1, None)
        value_37 = value_36._value if not value_36._state else value_36.get()
        value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
        value_39 = value_35 != value_38
        if value_39:
            value_40 = local_t2p_l457_5c93c63624_6
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40.invoke()
        else:
            pass
        value_42 = local_t2p_l453_89415d9cf4_2
        if value_42 is None:
            raise PortableFault(1, None)
        value_43 = value_42._value if not value_42._state else value_42.get()
        value_44 = local_t2p_l458_738c2d6f83_7
        value_45 = local_t2p_l459_f025a8fe43_8
        value_46 = local_t2p_l460_9b507ad7c4_9
        value_47 = local_t2p_l461_2459c399db_10
        value_48 = unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_hostScroll_2541_3cf5e2ca25(state, value_43, value_44, value_45, value_46, value_47, True)
        local_t2p_l463_04970c883d_48 = value_48
        value_50 = local_t2p_l459_f025a8fe43_8
        value_51 = value_50 != 0.0
        if value_51:
            value_52 = local_t2p_l455_0676711305_4
            value_53 = _Vector([], 0)
            local_t2p_l464_06b95a23fa_53 = _Cell(value_53)
            value_55 = local_t2p_l464_06b95a23fa_53
            value_56 = value_55
            if value_52 is None:
                raise PortableFault(1, None)
            value_52._value = value_56
            value_52._state = 0
            value_57 = local_t2p_l456_b9221b7e47_5
            value_58 = _Vector([], 0)
            local_t2p_l465_674f3ec0aa_58 = _Cell(value_58)
            value_60 = local_t2p_l465_674f3ec0aa_58
            value_61 = value_60
            if value_57 is None:
                raise PortableFault(1, None)
            value_57._value = value_61
            value_57._state = 0
        else:
            pass
        value_62 = local_t2p_l463_04970c883d_48
        return value_62
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
