# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_b3be7d52b4 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_b3be7d52b4(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, local_t2p_l191_cb775d94fb_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_b3be7d52b4"
    if not _by_value:
        local_t2p_l189_8a5c294126_0 = local_t2p_l189_8a5c294126_0._value if not local_t2p_l189_8a5c294126_0._state else local_t2p_l189_8a5c294126_0.get()
        local_t2p_l190_f685e4f0ec_1 = local_t2p_l190_f685e4f0ec_1._value if not local_t2p_l190_f685e4f0ec_1._state else local_t2p_l190_f685e4f0ec_1.get()
        local_t2p_l191_cb775d94fb_2 = local_t2p_l191_cb775d94fb_2._value if not local_t2p_l191_cb775d94fb_2._state else local_t2p_l191_cb775d94fb_2.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_b3be7d52b4, unit_2df50d0e8abb, unit_302496467c1c, unit_5194114b9483, unit_53e69988cd49, unit_b534c5afe96c, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_b3be7d52b4:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_7 as unit_53e69988cd49
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_b3be7d52b4 = True
    try:
        value_4 = local_t2p_l189_8a5c294126_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
        local_t2p_l192_b4c235048b_6 = value_6
        value_8 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
        local_t2p_l193_447a231ebb_8 = value_8
        value_10 = local_t2p_l192_b4c235048b_6
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
        if value_12 is None:
            raise PortableFault(1, None)
        value_13 = value_12._value if not value_12._state else value_12.get()
        value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
        local_t2p_l194_cfeac37c04_16 = value_16
        value_18 = local_t2p_l191_cb775d94fb_2
        value_19 = not (value_18)
        value_20 = value_19
        if not value_19:
            value_21 = local_t2p_l192_b4c235048b_6
            if value_21 is None:
                raise PortableFault(1, None)
            value_22 = value_21._value if not value_21._state else value_21.get()
            value_23 = (value_22._fields[13].get() if value_22._addressed & (1 << 13) else value_22._fields[13])
            if value_23 is None:
                raise PortableFault(1, None)
            value_24 = value_23._value if not value_23._state else value_23.get()
            value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
            if value_25 is None:
                raise PortableFault(1, None)
            value_26 = value_25._value if not value_25._state else value_25.get()
            value_27 = len(value_26.cells)
            value_28 = int(value_27) & ((1 << 64) - 1)
            value_29 = float(value_28)
            value_30 = value_29 != 0.0
            value_20 = value_30
        value_31 = value_20
        if not value_20:
            value_32 = local_t2p_l192_b4c235048b_6
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[15].get() if value_33._addressed & (1 << 15) else value_33._fields[15])
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = len(value_37.cells)
            value_39 = int(value_38) & ((1 << 64) - 1)
            value_40 = float(value_39)
            value_41 = value_40 != 0.0
            value_31 = value_41
        local_t2p_l195_c327a541d6_41 = value_31
        value_43 = local_t2p_l190_f685e4f0ec_1
        if value_43 is None:
            raise PortableFault(1, None)
        value_44 = value_43.invoke()
        value_45 = local_t2p_l192_b4c235048b_6
        if value_45 is None:
            raise PortableFault(1, None)
        value_46 = value_45._value if not value_45._state else value_45.get()
        value_47 = (value_46._fields[13].get() if value_46._addressed & (1 << 13) else value_46._fields[13])
        value_48 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_47, True)
        local_t2p_l196_c7afb23433_48 = 0.0
        while True:
            value_50 = local_t2p_l196_c7afb23433_48
            value_51 = value_50 < 48.0
            value_52 = value_51
            if not value_52:
                break
            try:
                value_53 = local_t2p_l192_b4c235048b_6
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53._value if not value_53._state else value_53.get()
                value_55 = (value_54._fields[10].get() if value_54._addressed & (1 << 10) else value_54._fields[10])
                value_56 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af(state, value_55, True)
                value_57 = not (value_56)
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l189_8a5c294126_0
                    value_60 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316(state, value_59, True)
                    value_61 = not (value_60)
                    value_58 = value_61
                value_62 = value_58
                if value_58:
                    value_63 = local_t2p_l189_8a5c294126_0
                    value_64 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, value_63, True)
                    value_65 = not (value_64)
                    value_62 = value_65
                value_66 = value_62
                if value_62:
                    value_67 = local_t2p_l192_b4c235048b_6
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67._value if not value_67._state else value_67.get()
                    value_69 = (value_68._fields[13].get() if value_68._addressed & (1 << 13) else value_68._fields[13])
                    value_70 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5(state, value_69, True)
                    value_71 = not (value_70)
                    value_66 = value_71
                if value_66:
                    raise _Break()
                else:
                    pass
                local_t2p_l195_c327a541d6_41 = True
                value_72 = local_t2p_l192_b4c235048b_6
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72._value if not value_72._state else value_72.get()
                value_74 = (value_73._fields[13].get() if value_73._addressed & (1 << 13) else value_73._fields[13])
                value_75 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_74, True)
                value_76 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                value_77 = local_t2p_l193_447a231ebb_8
                value_78 = value_76 - value_77
                if 60.0 == 0.0:
                    value_79 = float('nan') if 1000.0 == 0.0 or math.isnan(1000.0) else math.copysign(float('inf'), 1000.0 * math.copysign(1.0, 60.0))
                else:
                    value_79 = 1000.0 / 60.0
                value_80 = value_78 >= value_79
                if value_80:
                    raise _Break()
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_81 = local_t2p_l196_c7afb23433_48
                value_82 = value_81 + 1.0
                local_t2p_l196_c7afb23433_48 = value_82
            except _Continue:
                continue
            except _Break:
                break
        value_83 = local_t2p_l192_b4c235048b_6
        value_84 = unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_jsBrows_f051d49b5e(state, value_83, True)
        value_85 = local_t2p_l192_b4c235048b_6
        if value_85 is None:
            raise PortableFault(1, None)
        value_86 = value_85._value if not value_85._state else value_85.get()
        value_87 = (value_86._fields[13].get() if value_86._addressed & (1 << 13) else value_86._fields[13])
        if value_87 is None:
            raise PortableFault(1, None)
        value_88 = value_87._value if not value_87._state else value_87.get()
        value_89 = (value_88._fields[3].get() if value_88._addressed & (1 << 3) else value_88._fields[3])
        if value_89 is None:
            raise PortableFault(1, None)
        value_90 = value_89._value if not value_89._state else value_89.get()
        value_91 = len(value_90.cells)
        value_92 = int(value_91) & ((1 << 64) - 1)
        value_93 = float(value_92)
        value_94 = value_93 > 0.0
        if value_94:
            value_95 = local_t2p_l192_b4c235048b_6
            if value_95 is None:
                raise PortableFault(1, None)
            value_96 = value_95._value if not value_95._state else value_95.get()
            value_97 = (value_96._fields[13].get() if value_96._addressed & (1 << 13) else value_96._fields[13])
            value_98 = local_t2p_l192_b4c235048b_6
            if value_98 is None:
                raise PortableFault(1, None)
            value_99 = value_98._value if not value_98._state else value_98.get()
            value_100 = (value_99._fields[11].get() if value_99._addressed & (1 << 11) else value_99._fields[11])
            if value_100 is None:
                raise PortableFault(1, None)
            value_101 = value_100._value if not value_100._state else value_100.get()
            value_102 = (value_101._fields[6].get() if value_101._addressed & (1 << 6) else value_101._fields[6])
            if value_102 is None:
                raise PortableFault(1, None)
            value_103 = value_102.invoke()
            value_104 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, value_97, value_103, True)
        else:
            pass
        value_105 = local_t2p_l192_b4c235048b_6
        value_106 = unit_53e69988cd49.fn_t2p_rt_browser_document_owner_ts_jsBrows_bbe34f00e9(state, value_105, True)
        value_107 = local_t2p_l192_b4c235048b_6
        if value_107 is None:
            raise PortableFault(1, None)
        value_108 = value_107._value if not value_107._state else value_107.get()
        value_109 = (value_108._fields[13].get() if value_108._addressed & (1 << 13) else value_108._fields[13])
        if value_109 is None:
            raise PortableFault(1, None)
        value_110 = value_109._value if not value_109._state else value_109.get()
        value_111 = (value_110._fields[1].get() if value_110._addressed & (1 << 1) else value_110._fields[1])
        if value_111 is None:
            raise PortableFault(1, None)
        value_112 = value_111._value if not value_111._state else value_111.get()
        value_113 = len(value_112.cells)
        value_114 = int(value_113) & ((1 << 64) - 1)
        value_115 = float(value_114)
        value_116 = value_115 > 0.0
        if value_116:
            if 60.0 == 0.0:
                value_117 = float('nan') if 1000.0 == 0.0 or math.isnan(1000.0) else math.copysign(float('inf'), 1000.0 * math.copysign(1.0, 60.0))
            else:
                value_117 = 1000.0 / 60.0
            value_118 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
            value_119 = local_t2p_l193_447a231ebb_8
            value_120 = value_118 - value_119
            value_121 = value_117 - value_120
            local_t2p_l197_205f8a75d2_121 = value_121
            value_123 = local_t2p_l195_c327a541d6_41
            value_124 = not (value_123)
            value_125 = value_124
            if value_124:
                value_126 = local_t2p_l192_b4c235048b_6
                if value_126 is None:
                    raise PortableFault(1, None)
                value_127 = value_126._value if not value_126._state else value_126.get()
                value_128 = (value_127._fields[13].get() if value_127._addressed & (1 << 13) else value_127._fields[13])
                if value_128 is None:
                    raise PortableFault(1, None)
                value_129 = value_128._value if not value_128._state else value_128.get()
                value_130 = (value_129._fields[3].get() if value_129._addressed & (1 << 3) else value_129._fields[3])
                if value_130 is None:
                    raise PortableFault(1, None)
                value_131 = value_130._value if not value_130._state else value_130.get()
                value_132 = len(value_131.cells)
                value_133 = int(value_132) & ((1 << 64) - 1)
                value_134 = float(value_133)
                value_135 = value_134 == 0.0
                value_125 = value_135
            value_136 = value_125
            if value_125:
                value_137 = local_t2p_l194_cfeac37c04_16
                value_138 = local_t2p_l192_b4c235048b_6
                if value_138 is None:
                    raise PortableFault(1, None)
                value_139 = value_138._value if not value_138._state else value_138.get()
                value_140 = (value_139._fields[1].get() if value_139._addressed & (1 << 1) else value_139._fields[1])
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140._value if not value_140._state else value_140.get()
                value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142._value if not value_142._state else value_142.get()
                value_144 = (value_143._fields[4].get() if value_143._addressed & (1 << 4) else value_143._fields[4])
                value_145 = value_137 == value_144
                value_136 = value_145
            local_t2p_l198_da5bf2b888_145 = value_136
            value_147 = local_t2p_l192_b4c235048b_6
            if value_147 is None:
                raise PortableFault(1, None)
            value_148 = value_147._value if not value_147._state else value_147.get()
            value_149 = (value_148._fields[13].get() if value_148._addressed & (1 << 13) else value_148._fields[13])
            value_150 = local_t2p_l198_da5bf2b888_145
            value_151 = value_150
            if value_150:
                value_152 = local_t2p_l197_205f8a75d2_121
                value_153 = value_152 > 0.0
                value_151 = value_153
            if value_151:
                value_155 = local_t2p_l197_205f8a75d2_121
                value_154 = value_155
            else:
                value_154 = 0.0
            value_156 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_149, value_154, True)
        else:
            pass
        value_157 = local_t2p_l192_b4c235048b_6
        if value_157 is None:
            raise PortableFault(1, None)
        value_158 = value_157._value if not value_157._state else value_157.get()
        value_159 = (value_158._fields[13].get() if value_158._addressed & (1 << 13) else value_158._fields[13])
        value_160 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_159, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22 = False
def fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22"
    if not _by_value:
        local_t2p_l227_2d4d13c241_0 = local_t2p_l227_2d4d13c241_0._value if not local_t2p_l227_2d4d13c241_0._state else local_t2p_l227_2d4d13c241_0.get()
        local_t2p_l228_6a7fb1bc94_1 = local_t2p_l228_6a7fb1bc94_1._value if not local_t2p_l228_6a7fb1bc94_1._state else local_t2p_l228_6a7fb1bc94_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22, unit_129b7a1e05cc, unit_767dd32693a4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22 = True
    try:
        value_3 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, "/dev/stdin", 0.0, "r", True)
        local_t2p_l229_5aaa784563_3 = value_3
        value_5 = local_t2p_l229_5aaa784563_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = value_7 != ""
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: native box channel unavailable", True)
            value_10 = _Vector([], 0)
            local_t2p_l230_8e22a7c75d_10 = _Cell(value_10)
            value_12 = local_t2p_l230_8e22a7c75d_10
            value_13 = value_12
            raise _Return(value_13)
        else:
            pass
        value_14 = local_t2p_l229_5aaa784563_3
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[9].get() if value_15._addressed & (1 << 9) else value_15._fields[9])
        value_17 = local_t2p_l229_5aaa784563_3
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[10].get() if value_18._addressed & (1 << 10) else value_18._fields[10])
        value_20 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_16, value_19)
        local_t2p_l231_a364d5672e_20 = _Cell(value_20)
        value_22 = local_t2p_l231_a364d5672e_20
        value_23 = value_22
        local_t2p_l232_30d45adcf1_23 = value_23
        value_25 = None
        try:
            try:
                value_27 = local_t2p_l227_2d4d13c241_0
                local_t2p_l233_e0ea624ee3_27 = value_27
                value_29 = local_t2p_l233_e0ea624ee3_27
                value_30 = value_29 == 0.0
                if value_30:
                    value_31 = "0"
                else:
                    value_32 = local_t2p_l233_e0ea624ee3_27
                    value_33 = _t2p_float_text(value_32, 64, "Decimal")
                    value_31 = value_33
                value_34 = value_31
                value_35 = "T2_BROWSER_BOX " + value_34
                value_36 = value_35 + " "
                value_37 = local_t2p_l228_6a7fb1bc94_1
                local_t2p_l234_99f8724dff_37 = value_37
                value_39 = local_t2p_l234_99f8724dff_37
                value_40 = value_39 == 0.0
                if value_40:
                    value_41 = "0"
                else:
                    value_42 = local_t2p_l234_99f8724dff_37
                    value_43 = _t2p_float_text(value_42, 64, "Decimal")
                    value_41 = value_43
                value_44 = value_41
                value_45 = value_36 + value_44
                value_46 = value_45
                sys.stdout.write(" ".join([value_46]) + "\n")
                value_47 = local_t2p_l232_30d45adcf1_23
                value_48 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_47, 64.0, True)
                raise _Return(value_48)
            except _Thrown as value_26:
                raise
        except BaseException as value_26:
            value_25 = value_26
        if not isinstance(value_25, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_25):
                    value_49 = local_t2p_l232_30d45adcf1_23
                    value_50 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_49, True)
            except BaseException as value_26:
                value_25 = value_26
        if value_25 is not None:
            raise value_25
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea(state, local_t2p_l419_2e543eb58d_0, local_t2p_l420_2323411c5e_1, local_t2p_l421_8683cd7679_2, local_t2p_l422_e0d8907585_3, local_t2p_l423_fc274b76e1_4, local_t2p_l424_7b20a309d4_5, local_t2p_l425_ecf64a3b95_6, local_t2p_l426_7af04a8f4d_7, local_t2p_l427_7597dba74e_8, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea"
    if not _by_value:
        local_t2p_l419_2e543eb58d_0 = local_t2p_l419_2e543eb58d_0._value if not local_t2p_l419_2e543eb58d_0._state else local_t2p_l419_2e543eb58d_0.get()
        local_t2p_l420_2323411c5e_1 = local_t2p_l420_2323411c5e_1._value if not local_t2p_l420_2323411c5e_1._state else local_t2p_l420_2323411c5e_1.get()
        local_t2p_l421_8683cd7679_2 = local_t2p_l421_8683cd7679_2._value if not local_t2p_l421_8683cd7679_2._state else local_t2p_l421_8683cd7679_2.get()
        local_t2p_l422_e0d8907585_3 = local_t2p_l422_e0d8907585_3._value if not local_t2p_l422_e0d8907585_3._state else local_t2p_l422_e0d8907585_3.get()
        local_t2p_l423_fc274b76e1_4 = local_t2p_l423_fc274b76e1_4._value if not local_t2p_l423_fc274b76e1_4._state else local_t2p_l423_fc274b76e1_4.get()
        local_t2p_l424_7b20a309d4_5 = local_t2p_l424_7b20a309d4_5._value if not local_t2p_l424_7b20a309d4_5._state else local_t2p_l424_7b20a309d4_5.get()
        local_t2p_l425_ecf64a3b95_6 = local_t2p_l425_ecf64a3b95_6._value if not local_t2p_l425_ecf64a3b95_6._state else local_t2p_l425_ecf64a3b95_6.get()
        local_t2p_l426_7af04a8f4d_7 = local_t2p_l426_7af04a8f4d_7._value if not local_t2p_l426_7af04a8f4d_7._state else local_t2p_l426_7af04a8f4d_7.get()
        local_t2p_l427_7597dba74e_8 = local_t2p_l427_7597dba74e_8._value if not local_t2p_l427_7597dba74e_8._state else local_t2p_l427_7597dba74e_8.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea, unit_5194114b9483, unit_79b938eedb28, unit_85441b2ce661, unit_978244ecfe9e, unit_a5780ddeb5b5, unit_afafec92a2a5, unit_b534c5afe96c, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea:
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_css_document_442e0bce56 as unit_a5780ddeb5b5
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea = True
    try:
        value_10 = local_t2p_l423_fc274b76e1_4
        if value_10 is None:
            raise PortableFault(1, None)
        value_11 = value_10._value if not value_10._state else value_10.get()
        value_12 = len(value_11.cells)
        value_13 = int(value_12) & ((1 << 64) - 1)
        value_14 = float(value_13)
        value_15 = value_14 > 1.0
        if value_15:
            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: a document requires one ordered stylesheet catalog", True)
            return None
        else:
            pass
        value_17 = local_t2p_l423_fc274b76e1_4
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = len(value_18.cells)
        value_20 = int(value_19) & ((1 << 64) - 1)
        value_21 = float(value_20)
        value_22 = value_21 == 1.0
        if value_22:
            value_23 = local_t2p_l421_8683cd7679_2
            value_24 = local_t2p_l424_7b20a309d4_5
            value_25 = -(1.0)
            value_26 = -(1.0)
            value_27 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_717_159bc6ba4f(value_23, value_24, value_25, value_26)
            local_t2p_l428_bb839307d8_27 = _Cell(value_27)
            value_29 = local_t2p_l428_bb839307d8_27
            value_30 = value_29
            local_t2p_l429_566fb868c4_30 = value_30
            value_32 = local_t2p_l427_7597dba74e_8
            if value_32 is None:
                raise PortableFault(1, None)
            value_33 = value_32._value if not value_32._state else value_32.get()
            value_34 = (value_33._fields[12].get() if value_33._addressed & (1 << 12) else value_33._fields[12])
            if value_34 is None:
                raise PortableFault(1, None)
            value_35 = value_34._value if not value_34._state else value_34.get()
            value_36 = local_t2p_l427_7597dba74e_8
            if value_36 is None:
                raise PortableFault(1, None)
            value_37 = value_36._value if not value_36._state else value_36.get()
            value_38 = (value_37._fields[11].get() if value_37._addressed & (1 << 11) else value_37._fields[11])
            value_39 = local_t2p_l419_2e543eb58d_0
            value_40 = local_t2p_l423_fc274b76e1_4
            if value_40 is None:
                raise PortableFault(1, None)
            value_41 = value_40._value if not value_40._state else value_40.get()
            value_42 = 0.0
            if math.isnan(value_42):
                value_42 = 0
            elif math.isinf(value_42):
                value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
            else:
                value_42 = int(value_42)
            value_43 = int(value_42) & ((1 << 64) - 1)
            if value_43 < 0 or value_43 >= len(value_41.cells):
                raise PortableFault(1, None)
            value_44 = value_41.cells[value_43]
            value_44 = value_44._value if not value_44._state else value_44.get()
            value_45 = local_t2p_l429_566fb868c4_30
            value_46 = unit_a5780ddeb5b5.fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347(state, value_38, value_39, value_44, value_45, True)
            value_47 = value_35.capacity
            try:
                value_35.cells.append(_Cell(value_46))
                value_48 = len(value_35.cells)
                value_35.capacity = value_47 if value_48 <= value_47 else max(value_48, max(1, value_47 * 2))
                if value_35.capacity != value_47:
                    value_35.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
        else:
            pass
        value_49 = local_t2p_l427_7597dba74e_8
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = (value_50._fields[13].get() if value_50._addressed & (1 << 13) else value_50._fields[13])
        value_52 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d(state, value_51, True)
        value_53 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "PCC_DOCUMENT_RX", True)
        local_t2p_l430_688a88d892_53 = value_53
        value_55 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "PCC_DOCUMENT_TX", True)
        local_t2p_l431_a3c7a6ae7b_55 = value_55
        value_57 = local_t2p_l430_688a88d892_53
        if value_57 is None:
            raise PortableFault(1, None)
        value_58 = value_57._value if not value_57._state else value_57.get()
        value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
        value_60 = local_t2p_l431_a3c7a6ae7b_55
        if value_60 is None:
            raise PortableFault(1, None)
        value_61 = value_60._value if not value_60._state else value_60.get()
        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
        value_63 = value_59 != value_62
        if value_63:
            value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: incomplete desktop session channel", True)
        else:
            pass
        value_65 = local_t2p_l430_688a88d892_53
        if value_65 is None:
            raise PortableFault(1, None)
        value_66 = value_65._value if not value_65._state else value_65.get()
        value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
        if value_67:
            value_68 = local_t2p_l427_7597dba74e_8
            value_69 = local_t2p_l430_688a88d892_53
            value_70 = _Cell(value_69)
            value_71 = local_t2p_l431_a3c7a6ae7b_55
            value_72 = _Cell(value_71)
            def value_73(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_74 = capture0._value if not capture0._state else capture0.get()
                    value_75 = _Cell(value_74)
                    value_76 = capture1._value if not capture1._state else capture1.get()
                    value_77 = _Cell(value_76)
                    return value_73(value_75, value_77)
                return _Function(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d, invoke, clone, state._function_code(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_a736dc1a7d), (state, capture0, capture1,))
            value_78 = value_73(value_70, value_72)
            value_79 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697(state, value_68, value_78, True)
        else:
            pass
        value_80 = local_t2p_l425_ecf64a3b95_6
        if value_80:
            value_81 = local_t2p_l427_7597dba74e_8
            if value_81 is None:
                raise PortableFault(1, None)
            value_82 = value_81._value if not value_81._state else value_81.get()
            value_83 = (value_82._fields[10].get() if value_82._addressed & (1 << 10) else value_82._fields[10])
            value_84 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserEnableI_c82045e00a(state, value_83, True)
        else:
            pass
        value_85 = local_t2p_l426_7af04a8f4d_7
        value_86 = local_t2p_l427_7597dba74e_8
        value_87 = local_t2p_l420_2323411c5e_1
        value_88 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41(state, value_86, value_87, True)
        if value_85 is None:
            raise PortableFault(1, None)
        value_85._value = value_88
        value_85._state = 0
        value_89 = local_t2p_l422_e0d8907585_3
        value_90 = local_t2p_l427_7597dba74e_8
        if value_89 is None:
            raise PortableFault(1, None)
        value_91 = value_89.invoke(value_90)
        return None
    except _Return as returned:
        return returned.value
