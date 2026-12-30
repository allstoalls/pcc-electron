# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca(state, local_t2p_l432_a407c87dff_0, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca"
    if not _by_value:
        local_t2p_l432_a407c87dff_0 = local_t2p_l432_a407c87dff_0._value if not local_t2p_l432_a407c87dff_0._state else local_t2p_l432_a407c87dff_0.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca, unit_51fda80c043a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca = True
    try:
        value_2 = local_t2p_l432_a407c87dff_0
        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_2, True)
        value_4 = "t2p: browser callback: " + value_3
        value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1, local_t2p_l481_b96326ab50_2, local_t2p_l482_951451dd01_3, local_t2p_l483_22f2ebc3d5_4, local_t2p_l484_6f79ce13b2_5, local_t2p_l485_5c45851d91_6, local_t2p_l486_cac44bebe9_7, local_t2p_l487_b0a398fc1c_8, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280"
    if not _by_value:
        local_t2p_l479_05409d6a8c_0 = local_t2p_l479_05409d6a8c_0._value if not local_t2p_l479_05409d6a8c_0._state else local_t2p_l479_05409d6a8c_0.get()
        local_t2p_l480_3616a0eccc_1 = local_t2p_l480_3616a0eccc_1._value if not local_t2p_l480_3616a0eccc_1._state else local_t2p_l480_3616a0eccc_1.get()
        local_t2p_l481_b96326ab50_2 = local_t2p_l481_b96326ab50_2._value if not local_t2p_l481_b96326ab50_2._state else local_t2p_l481_b96326ab50_2.get()
        local_t2p_l482_951451dd01_3 = local_t2p_l482_951451dd01_3._value if not local_t2p_l482_951451dd01_3._state else local_t2p_l482_951451dd01_3.get()
        local_t2p_l483_22f2ebc3d5_4 = local_t2p_l483_22f2ebc3d5_4._value if not local_t2p_l483_22f2ebc3d5_4._state else local_t2p_l483_22f2ebc3d5_4.get()
        local_t2p_l484_6f79ce13b2_5 = local_t2p_l484_6f79ce13b2_5._value if not local_t2p_l484_6f79ce13b2_5._state else local_t2p_l484_6f79ce13b2_5.get()
        local_t2p_l485_5c45851d91_6 = local_t2p_l485_5c45851d91_6._value if not local_t2p_l485_5c45851d91_6._state else local_t2p_l485_5c45851d91_6.get()
        local_t2p_l486_cac44bebe9_7 = local_t2p_l486_cac44bebe9_7._value if not local_t2p_l486_cac44bebe9_7._state else local_t2p_l486_cac44bebe9_7.get()
        local_t2p_l487_b0a398fc1c_8 = local_t2p_l487_b0a398fc1c_8._value if not local_t2p_l487_b0a398fc1c_8._state else local_t2p_l487_b0a398fc1c_8.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280, unit_0090fdfaaad8, unit_978244ecfe9e, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5b6a3aa280 = True
    try:
        value_10 = local_t2p_l487_b0a398fc1c_8
        value_11 = value_10 < 0.0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l487_b0a398fc1c_8
            value_14 = local_t2p_l481_b96326ab50_2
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
            value_23 = local_t2p_l479_05409d6a8c_0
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
            local_t2p_l488_78b76163f2_28 = _Cell(value_28)
            value_30 = local_t2p_l488_78b76163f2_28
            value_31 = value_30
            return value_31
        else:
            pass
        value_32 = local_t2p_l483_22f2ebc3d5_4
        if value_32 is None:
            raise PortableFault(1, None)
        value_33 = value_32._value if not value_32._state else value_32.get()
        value_34 = local_t2p_l481_b96326ab50_2
        if value_34 is None:
            raise PortableFault(1, None)
        value_35 = value_34._value if not value_34._state else value_34.get()
        value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
        value_37 = value_33 != value_36
        if value_37:
            value_38 = local_t2p_l486_cac44bebe9_7
            if value_38 is None:
                raise PortableFault(1, None)
            value_39 = value_38.invoke()
        else:
            pass
        local_t2p_l489_42336b02b8_39 = 0.0
        while True:
            value_41 = local_t2p_l489_42336b02b8_39
            value_42 = local_t2p_l484_6f79ce13b2_5
            if value_42 is None:
                raise PortableFault(1, None)
            value_43 = value_42._value if not value_42._state else value_42.get()
            if value_43 is None:
                raise PortableFault(1, None)
            value_44 = value_43._value if not value_43._state else value_43.get()
            value_45 = len(value_44.cells)
            value_46 = int(value_45) & ((1 << 64) - 1)
            value_47 = float(value_46)
            value_48 = value_41 < value_47
            value_49 = value_48
            if not value_49:
                break
            try:
                value_50 = local_t2p_l484_6f79ce13b2_5
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50._value if not value_50._state else value_50.get()
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = local_t2p_l489_42336b02b8_39
                value_54 = value_53
                if math.isnan(value_54):
                    value_54 = 0
                elif math.isinf(value_54):
                    value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                else:
                    value_54 = int(value_54)
                value_55 = int(value_54) & ((1 << 64) - 1)
                if value_55 < 0 or value_55 >= len(value_52.cells):
                    raise PortableFault(1, None)
                value_56 = value_52.cells[value_55]
                value_56 = value_56._value if not value_56._state else value_56.get()
                value_57 = local_t2p_l487_b0a398fc1c_8
                value_58 = value_56 == value_57
                if value_58:
                    value_59 = local_t2p_l485_5c45851d91_6
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59._value if not value_59._state else value_59.get()
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60._value if not value_60._state else value_60.get()
                    value_62 = local_t2p_l489_42336b02b8_39
                    value_63 = value_62
                    if math.isnan(value_63):
                        value_63 = 0
                    elif math.isinf(value_63):
                        value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                    else:
                        value_63 = int(value_63)
                    value_64 = int(value_63) & ((1 << 64) - 1)
                    if value_64 < 0 or value_64 >= len(value_61.cells):
                        raise PortableFault(1, None)
                    value_65 = value_61.cells[value_64]
                    value_65 = value_65._value if not value_65._state else value_65.get()
                    value_66 = _Cell(value_65)
                    value_67 = _Vector([value_66], 1)
                    local_t2p_l490_58e23165ad_67 = _Cell(value_67)
                    value_69 = local_t2p_l490_58e23165ad_67
                    value_70 = value_69
                    return value_70
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_71 = local_t2p_l489_42336b02b8_39
                value_72 = value_71 + 1.0
                local_t2p_l489_42336b02b8_39 = value_72
            except _Continue:
                continue
            except _Break:
                break
        value_73 = local_t2p_l480_3616a0eccc_1
        value_74 = local_t2p_l482_951451dd01_3
        if value_74 is None:
            raise PortableFault(1, None)
        value_75 = value_74._value if not value_74._state else value_74.get()
        value_76 = local_t2p_l487_b0a398fc1c_8
        if value_73 is None:
            raise PortableFault(1, None)
        value_77 = value_73.invoke(value_75, value_76)
        local_t2p_l491_126243e8fb_77 = value_77
        value_79 = local_t2p_l491_126243e8fb_77
        if value_79 is None:
            raise PortableFault(1, None)
        value_80 = value_79._value if not value_79._state else value_79.get()
        value_81 = len(value_80.cells)
        value_82 = int(value_81) & ((1 << 64) - 1)
        value_83 = float(value_82)
        value_84 = value_83 != 64.0
        value_85 = value_84
        if not value_84:
            value_86 = local_t2p_l491_126243e8fb_77
            value_87 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_86, 0.0, True)
            value_88 = local_t2p_l482_951451dd01_3
            if value_88 is None:
                raise PortableFault(1, None)
            value_89 = value_88._value if not value_88._state else value_88.get()
            value_90 = value_87 != value_89
            value_85 = value_90
        value_91 = value_85
        if not value_85:
            value_92 = local_t2p_l491_126243e8fb_77
            value_93 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_92, 4.0, True)
            value_94 = local_t2p_l487_b0a398fc1c_8
            value_95 = value_93 != value_94
            value_91 = value_95
        if value_91:
            value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: invalid native document box reply", True)
            value_97 = _Vector([], 0)
            local_t2p_l492_e3178678e3_97 = _Cell(value_97)
            value_99 = local_t2p_l492_e3178678e3_97
            value_100 = value_99
            return value_100
        else:
            pass
        value_101 = _Vector([], 0)
        local_t2p_l493_fa8f39ed4f_101 = _Cell(value_101)
        value_103 = local_t2p_l493_fa8f39ed4f_101
        value_104 = value_103
        local_t2p_l494_ab787e6efb_104 = value_104
        local_t2p_l495_67f356c5ec_105 = 8.0
        while True:
            value_107 = local_t2p_l495_67f356c5ec_105
            value_108 = value_107 < 64.0
            value_109 = value_108
            if not value_109:
                break
            try:
                value_110 = local_t2p_l491_126243e8fb_77
                value_111 = local_t2p_l495_67f356c5ec_105
                value_112 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_110, value_111, True)
                local_t2p_l496_5b2a6fdfe1_112 = value_112
                value_114 = local_t2p_l496_5b2a6fdfe1_112
                value_115 = value_114 >= 2147483648.0
                if value_115:
                    value_117 = local_t2p_l496_5b2a6fdfe1_112
                    value_118 = value_117 - 4294967296.0
                    value_116 = value_118
                else:
                    value_119 = local_t2p_l496_5b2a6fdfe1_112
                    value_116 = value_119
                if 64.0 == 0.0:
                    value_120 = float('nan') if value_116 == 0.0 or math.isnan(value_116) else math.copysign(float('inf'), value_116 * math.copysign(1.0, 64.0))
                else:
                    value_120 = value_116 / 64.0
                local_t2p_l497_ae6655a79d_120 = value_120
                value_122 = local_t2p_l495_67f356c5ec_105
                value_123 = value_122 >= 16.0
                value_124 = value_123
                if value_123:
                    value_125 = local_t2p_l497_ae6655a79d_120
                    value_126 = value_125 < 0.0
                    value_124 = value_126
                if value_124:
                    value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: negative native box dimension", True)
                    value_128 = _Vector([], 0)
                    local_t2p_l498_469f77a78e_128 = _Cell(value_128)
                    value_130 = local_t2p_l498_469f77a78e_128
                    value_131 = value_130
                    return value_131
                else:
                    pass
                value_132 = local_t2p_l494_ab787e6efb_104
                if value_132 is None:
                    raise PortableFault(1, None)
                value_133 = value_132._value if not value_132._state else value_132.get()
                value_134 = local_t2p_l497_ae6655a79d_120
                value_135 = value_133.capacity
                try:
                    value_133.cells.append(_Cell(value_134))
                    value_136 = len(value_133.cells)
                    value_133.capacity = value_135 if value_136 <= value_135 else max(value_136, max(1, value_135 * 2))
                    if value_133.capacity != value_135:
                        value_133.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_137 = local_t2p_l495_67f356c5ec_105
                value_138 = value_137 + 4.0
                local_t2p_l495_67f356c5ec_105 = value_138
            except _Continue:
                continue
            except _Break:
                break
        value_139 = local_t2p_l494_ab787e6efb_104
        if value_139 is None:
            raise PortableFault(1, None)
        value_140 = value_139._value if not value_139._state else value_139.get()
        value_141 = 13.0
        if math.isnan(value_141):
            value_141 = 0
        elif math.isinf(value_141):
            value_141 = ((1 << 64) - 1) if value_141 > 0 else 0
        else:
            value_141 = int(value_141)
        value_142 = int(value_141) & ((1 << 64) - 1)
        if value_142 < 0 or value_142 >= len(value_140.cells):
            raise PortableFault(1, None)
        value_143 = value_140.cells[value_142]
        value_143 = value_143._value if not value_143._state else value_143.get()
        value_144 = value_143 <= 0.0
        if value_144:
            value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native document requires a positive pixel scale", True)
            value_146 = _Vector([], 0)
            local_t2p_l499_e1383f4d52_146 = _Cell(value_146)
            value_148 = local_t2p_l499_e1383f4d52_146
            value_149 = value_148
            return value_149
        else:
            pass
        value_150 = local_t2p_l494_ab787e6efb_104
        if value_150 is None:
            raise PortableFault(1, None)
        value_151 = value_150._value if not value_150._state else value_150.get()
        value_152 = 8.0
        if math.isnan(value_152):
            value_152 = 0
        elif math.isinf(value_152):
            value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
        else:
            value_152 = int(value_152)
        value_153 = int(value_152) & ((1 << 64) - 1)
        if value_153 < 0 or value_153 >= len(value_151.cells):
            raise PortableFault(1, None)
        value_154 = value_151.cells[value_153]
        value_154 = value_154._value if not value_154._state else value_154.get()
        value_155 = local_t2p_l494_ab787e6efb_104
        if value_155 is None:
            raise PortableFault(1, None)
        value_156 = value_155._value if not value_155._state else value_155.get()
        value_157 = 13.0
        if math.isnan(value_157):
            value_157 = 0
        elif math.isinf(value_157):
            value_157 = ((1 << 64) - 1) if value_157 > 0 else 0
        else:
            value_157 = int(value_157)
        value_158 = int(value_157) & ((1 << 64) - 1)
        if value_158 < 0 or value_158 >= len(value_156.cells):
            raise PortableFault(1, None)
        value_159 = value_156.cells[value_158]
        value_159 = value_159._value if not value_159._state else value_159.get()
        value_160 = value_154 * value_159
        value_161 = value_160 + 0.5
        local_t2p_l500_93817ce5d7_161 = value_161
        value_163 = local_t2p_l494_ab787e6efb_104
        if value_163 is None:
            raise PortableFault(1, None)
        value_164 = value_163._value if not value_163._state else value_163.get()
        value_165 = 9.0
        if math.isnan(value_165):
            value_165 = 0
        elif math.isinf(value_165):
            value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
        else:
            value_165 = int(value_165)
        value_166 = int(value_165) & ((1 << 64) - 1)
        if value_166 < 0 or value_166 >= len(value_164.cells):
            raise PortableFault(1, None)
        value_167 = value_164.cells[value_166]
        value_167 = value_167._value if not value_167._state else value_167.get()
        value_168 = local_t2p_l494_ab787e6efb_104
        if value_168 is None:
            raise PortableFault(1, None)
        value_169 = value_168._value if not value_168._state else value_168.get()
        value_170 = 13.0
        if math.isnan(value_170):
            value_170 = 0
        elif math.isinf(value_170):
            value_170 = ((1 << 64) - 1) if value_170 > 0 else 0
        else:
            value_170 = int(value_170)
        value_171 = int(value_170) & ((1 << 64) - 1)
        if value_171 < 0 or value_171 >= len(value_169.cells):
            raise PortableFault(1, None)
        value_172 = value_169.cells[value_171]
        value_172 = value_172._value if not value_172._state else value_172.get()
        value_173 = value_167 * value_172
        value_174 = value_173 + 0.5
        local_t2p_l501_1fb8749e80_174 = value_174
        value_176 = local_t2p_l494_ab787e6efb_104
        if value_176 is None:
            raise PortableFault(1, None)
        value_177 = value_176._value if not value_176._state else value_176.get()
        value_178 = 0.0
        if math.isnan(value_178):
            value_178 = 0
        elif math.isinf(value_178):
            value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
        else:
            value_178 = int(value_178)
        value_179 = int(value_178) & ((1 << 64) - 1)
        if value_179 < 0 or value_179 >= len(value_177.cells):
            raise PortableFault(1, None)
        value_180 = value_177.cells[value_179]
        value_180 = value_180._value if not value_180._state else value_180.get()
        value_181 = local_t2p_l494_ab787e6efb_104
        if value_181 is None:
            raise PortableFault(1, None)
        value_182 = value_181._value if not value_181._state else value_181.get()
        value_183 = 1.0
        if math.isnan(value_183):
            value_183 = 0
        elif math.isinf(value_183):
            value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
        else:
            value_183 = int(value_183)
        value_184 = int(value_183) & ((1 << 64) - 1)
        if value_184 < 0 or value_184 >= len(value_182.cells):
            raise PortableFault(1, None)
        value_185 = value_182.cells[value_184]
        value_185 = value_185._value if not value_185._state else value_185.get()
        value_186 = local_t2p_l494_ab787e6efb_104
        if value_186 is None:
            raise PortableFault(1, None)
        value_187 = value_186._value if not value_186._state else value_186.get()
        value_188 = 2.0
        if math.isnan(value_188):
            value_188 = 0
        elif math.isinf(value_188):
            value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
        else:
            value_188 = int(value_188)
        value_189 = int(value_188) & ((1 << 64) - 1)
        if value_189 < 0 or value_189 >= len(value_187.cells):
            raise PortableFault(1, None)
        value_190 = value_187.cells[value_189]
        value_190 = value_190._value if not value_190._state else value_190.get()
        value_191 = local_t2p_l494_ab787e6efb_104
        if value_191 is None:
            raise PortableFault(1, None)
        value_192 = value_191._value if not value_191._state else value_191.get()
        value_193 = 3.0
        if math.isnan(value_193):
            value_193 = 0
        elif math.isinf(value_193):
            value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
        else:
            value_193 = int(value_193)
        value_194 = int(value_193) & ((1 << 64) - 1)
        if value_194 < 0 or value_194 >= len(value_192.cells):
            raise PortableFault(1, None)
        value_195 = value_192.cells[value_194]
        value_195 = value_195._value if not value_195._state else value_195.get()
        value_196 = local_t2p_l494_ab787e6efb_104
        if value_196 is None:
            raise PortableFault(1, None)
        value_197 = value_196._value if not value_196._state else value_196.get()
        value_198 = 4.0
        if math.isnan(value_198):
            value_198 = 0
        elif math.isinf(value_198):
            value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
        else:
            value_198 = int(value_198)
        value_199 = int(value_198) & ((1 << 64) - 1)
        if value_199 < 0 or value_199 >= len(value_197.cells):
            raise PortableFault(1, None)
        value_200 = value_197.cells[value_199]
        value_200 = value_200._value if not value_200._state else value_200.get()
        value_201 = local_t2p_l494_ab787e6efb_104
        if value_201 is None:
            raise PortableFault(1, None)
        value_202 = value_201._value if not value_201._state else value_201.get()
        value_203 = 5.0
        if math.isnan(value_203):
            value_203 = 0
        elif math.isinf(value_203):
            value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
        else:
            value_203 = int(value_203)
        value_204 = int(value_203) & ((1 << 64) - 1)
        if value_204 < 0 or value_204 >= len(value_202.cells):
            raise PortableFault(1, None)
        value_205 = value_202.cells[value_204]
        value_205 = value_205._value if not value_205._state else value_205.get()
        value_206 = local_t2p_l494_ab787e6efb_104
        if value_206 is None:
            raise PortableFault(1, None)
        value_207 = value_206._value if not value_206._state else value_206.get()
        value_208 = 6.0
        if math.isnan(value_208):
            value_208 = 0
        elif math.isinf(value_208):
            value_208 = ((1 << 64) - 1) if value_208 > 0 else 0
        else:
            value_208 = int(value_208)
        value_209 = int(value_208) & ((1 << 64) - 1)
        if value_209 < 0 or value_209 >= len(value_207.cells):
            raise PortableFault(1, None)
        value_210 = value_207.cells[value_209]
        value_210 = value_210._value if not value_210._state else value_210.get()
        value_211 = local_t2p_l494_ab787e6efb_104
        if value_211 is None:
            raise PortableFault(1, None)
        value_212 = value_211._value if not value_211._state else value_211.get()
        value_213 = 7.0
        if math.isnan(value_213):
            value_213 = 0
        elif math.isinf(value_213):
            value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
        else:
            value_213 = int(value_213)
        value_214 = int(value_213) & ((1 << 64) - 1)
        if value_214 < 0 or value_214 >= len(value_212.cells):
            raise PortableFault(1, None)
        value_215 = value_212.cells[value_214]
        value_215 = value_215._value if not value_215._state else value_215.get()
        value_216 = local_t2p_l494_ab787e6efb_104
        if value_216 is None:
            raise PortableFault(1, None)
        value_217 = value_216._value if not value_216._state else value_216.get()
        value_218 = 8.0
        if math.isnan(value_218):
            value_218 = 0
        elif math.isinf(value_218):
            value_218 = ((1 << 64) - 1) if value_218 > 0 else 0
        else:
            value_218 = int(value_218)
        value_219 = int(value_218) & ((1 << 64) - 1)
        if value_219 < 0 or value_219 >= len(value_217.cells):
            raise PortableFault(1, None)
        value_220 = value_217.cells[value_219]
        value_220 = value_220._value if not value_220._state else value_220.get()
        value_221 = local_t2p_l494_ab787e6efb_104
        if value_221 is None:
            raise PortableFault(1, None)
        value_222 = value_221._value if not value_221._state else value_221.get()
        value_223 = 9.0
        if math.isnan(value_223):
            value_223 = 0
        elif math.isinf(value_223):
            value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
        else:
            value_223 = int(value_223)
        value_224 = int(value_223) & ((1 << 64) - 1)
        if value_224 < 0 or value_224 >= len(value_222.cells):
            raise PortableFault(1, None)
        value_225 = value_222.cells[value_224]
        value_225 = value_225._value if not value_225._state else value_225.get()
        value_226 = local_t2p_l494_ab787e6efb_104
        if value_226 is None:
            raise PortableFault(1, None)
        value_227 = value_226._value if not value_226._state else value_226.get()
        value_228 = 10.0
        if math.isnan(value_228):
            value_228 = 0
        elif math.isinf(value_228):
            value_228 = ((1 << 64) - 1) if value_228 > 0 else 0
        else:
            value_228 = int(value_228)
        value_229 = int(value_228) & ((1 << 64) - 1)
        if value_229 < 0 or value_229 >= len(value_227.cells):
            raise PortableFault(1, None)
        value_230 = value_227.cells[value_229]
        value_230 = value_230._value if not value_230._state else value_230.get()
        value_231 = local_t2p_l494_ab787e6efb_104
        if value_231 is None:
            raise PortableFault(1, None)
        value_232 = value_231._value if not value_231._state else value_231.get()
        value_233 = 11.0
        if math.isnan(value_233):
            value_233 = 0
        elif math.isinf(value_233):
            value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
        else:
            value_233 = int(value_233)
        value_234 = int(value_233) & ((1 << 64) - 1)
        if value_234 < 0 or value_234 >= len(value_232.cells):
            raise PortableFault(1, None)
        value_235 = value_232.cells[value_234]
        value_235 = value_235._value if not value_235._state else value_235.get()
        value_236 = local_t2p_l494_ab787e6efb_104
        if value_236 is None:
            raise PortableFault(1, None)
        value_237 = value_236._value if not value_236._state else value_236.get()
        value_238 = 12.0
        if math.isnan(value_238):
            value_238 = 0
        elif math.isinf(value_238):
            value_238 = ((1 << 64) - 1) if value_238 > 0 else 0
        else:
            value_238 = int(value_238)
        value_239 = int(value_238) & ((1 << 64) - 1)
        if value_239 < 0 or value_239 >= len(value_237.cells):
            raise PortableFault(1, None)
        value_240 = value_237.cells[value_239]
        value_240 = value_240._value if not value_240._state else value_240.get()
        value_241 = local_t2p_l500_93817ce5d7_161
        value_242 = local_t2p_l500_93817ce5d7_161
        if 1.0 == 0.0:
            value_243 = float('nan')
        else:
            try:
                value_243 = math.fmod(value_242, 1.0)
            except ValueError:
                value_243 = float('nan')
        value_244 = value_241 - value_243
        value_245 = local_t2p_l501_1fb8749e80_174
        value_246 = local_t2p_l501_1fb8749e80_174
        if 1.0 == 0.0:
            value_247 = float('nan')
        else:
            try:
                value_247 = math.fmod(value_246, 1.0)
            except ValueError:
                value_247 = float('nan')
        value_248 = value_245 - value_247
        value_249 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_JsBrowserBox_388_a131552af1(value_180, value_185, value_190, value_195, value_200, value_205, value_210, value_215, value_240, value_220, value_225, value_230, value_235, value_244, value_248)
        local_t2p_l502_99e128b1e4_249 = _Cell(value_249)
        value_251 = local_t2p_l502_99e128b1e4_249
        value_252 = value_251
        local_t2p_l503_ed16e6bea3_252 = value_252
        value_254 = local_t2p_l484_6f79ce13b2_5
        if value_254 is None:
            raise PortableFault(1, None)
        value_255 = value_254._value if not value_254._state else value_254.get()
        if value_255 is None:
            raise PortableFault(1, None)
        value_256 = value_255._value if not value_255._state else value_255.get()
        value_257 = local_t2p_l487_b0a398fc1c_8
        value_258 = value_256.capacity
        try:
            value_256.cells.append(_Cell(value_257))
            value_259 = len(value_256.cells)
            value_256.capacity = value_258 if value_259 <= value_258 else max(value_259, max(1, value_258 * 2))
            if value_256.capacity != value_258:
                value_256.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_260 = local_t2p_l485_5c45851d91_6
        if value_260 is None:
            raise PortableFault(1, None)
        value_261 = value_260._value if not value_260._state else value_260.get()
        if value_261 is None:
            raise PortableFault(1, None)
        value_262 = value_261._value if not value_261._state else value_261.get()
        value_263 = local_t2p_l503_ed16e6bea3_252
        value_264 = value_262.capacity
        try:
            value_262.cells.append(_Cell(value_263))
            value_265 = len(value_262.cells)
            value_262.capacity = value_264 if value_265 <= value_264 else max(value_265, max(1, value_264 * 2))
            if value_262.capacity != value_264:
                value_262.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_266 = local_t2p_l503_ed16e6bea3_252
        value_267 = _Cell(value_266)
        value_268 = _Vector([value_267], 1)
        local_t2p_l504_6040cb87d3_268 = _Cell(value_268)
        value_270 = local_t2p_l504_6040cb87d3_268
        value_271 = value_270
        return value_271
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
