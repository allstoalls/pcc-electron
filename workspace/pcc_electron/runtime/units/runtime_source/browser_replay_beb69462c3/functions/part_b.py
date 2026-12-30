# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_9b884cf17b = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_9b884cf17b(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, local_t2p_l57_b6d032597d_5, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_9b884cf17b"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l54_0591951947_2 = local_t2p_l54_0591951947_2._value if not local_t2p_l54_0591951947_2._state else local_t2p_l54_0591951947_2.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
        local_t2p_l56_3eec12e389_4 = local_t2p_l56_3eec12e389_4._value if not local_t2p_l56_3eec12e389_4._state else local_t2p_l56_3eec12e389_4.get()
        local_t2p_l57_b6d032597d_5 = local_t2p_l57_b6d032597d_5._value if not local_t2p_l57_b6d032597d_5._state else local_t2p_l57_b6d032597d_5.get()
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_9b884cf17b, unit_85441b2ce661, unit_a5245738e9c6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_9b884cf17b:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_9b884cf17b = True
    try:
        value_7 = local_t2p_l52_4223434bf1_0
        value_8 = local_t2p_l53_5fc9cb59f5_1
        value_9 = local_t2p_l54_0591951947_2
        value_10 = local_t2p_l55_88de113ff7_3
        def value_11():
            def invoke(argument0):
                return unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_f4db41ee9d(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_f4db41ee9d, invoke, clone, state._function_code(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_f4db41ee9d), (state, ))
        value_12 = value_11()
        def value_13():
            def invoke():
                return unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_ef11df4dda(state)
            def clone():
                return value_13()
            return _Function(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_ef11df4dda, invoke, clone, state._function_code(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_ef11df4dda), (state, ))
        value_14 = value_13()
        value_15 = local_t2p_l56_3eec12e389_4
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l58_6c79e4146d_17 = _Cell(value_17)
        value_19 = local_t2p_l58_6c79e4146d_17
        value_20 = value_19
        value_21 = local_t2p_l57_b6d032597d_5
        value_22 = fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9(state, value_7, value_8, value_9, value_10, value_12, value_14, value_20, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a = False
def fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, local_t2p_l117_eddef7ff3e_5, local_t2p_l118_0f6ac37989_6, local_t2p_l119_ee62bc8e3f_7, local_t2p_l120_83e9545801_8, local_t2p_l121_e79894b9e9_9, local_t2p_l122_6062ad4e09_10, local_t2p_l123_b768544202_11, local_t2p_l124_90f030d837_12, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
        local_t2p_l114_c1b047f1d0_2 = local_t2p_l114_c1b047f1d0_2._value if not local_t2p_l114_c1b047f1d0_2._state else local_t2p_l114_c1b047f1d0_2.get()
        local_t2p_l115_7d3eede67d_3 = local_t2p_l115_7d3eede67d_3._value if not local_t2p_l115_7d3eede67d_3._state else local_t2p_l115_7d3eede67d_3.get()
        local_t2p_l116_1b5eaeac14_4 = local_t2p_l116_1b5eaeac14_4._value if not local_t2p_l116_1b5eaeac14_4._state else local_t2p_l116_1b5eaeac14_4.get()
        local_t2p_l117_eddef7ff3e_5 = local_t2p_l117_eddef7ff3e_5._value if not local_t2p_l117_eddef7ff3e_5._state else local_t2p_l117_eddef7ff3e_5.get()
        local_t2p_l118_0f6ac37989_6 = local_t2p_l118_0f6ac37989_6._value if not local_t2p_l118_0f6ac37989_6._state else local_t2p_l118_0f6ac37989_6.get()
        local_t2p_l119_ee62bc8e3f_7 = local_t2p_l119_ee62bc8e3f_7._value if not local_t2p_l119_ee62bc8e3f_7._state else local_t2p_l119_ee62bc8e3f_7.get()
        local_t2p_l120_83e9545801_8 = local_t2p_l120_83e9545801_8._value if not local_t2p_l120_83e9545801_8._state else local_t2p_l120_83e9545801_8.get()
        local_t2p_l121_e79894b9e9_9 = local_t2p_l121_e79894b9e9_9._value if not local_t2p_l121_e79894b9e9_9._state else local_t2p_l121_e79894b9e9_9.get()
        local_t2p_l122_6062ad4e09_10 = local_t2p_l122_6062ad4e09_10._value if not local_t2p_l122_6062ad4e09_10._state else local_t2p_l122_6062ad4e09_10.get()
        local_t2p_l123_b768544202_11 = local_t2p_l123_b768544202_11._value if not local_t2p_l123_b768544202_11._state else local_t2p_l123_b768544202_11.get()
        local_t2p_l124_90f030d837_12 = local_t2p_l124_90f030d837_12._value if not local_t2p_l124_90f030d837_12._state else local_t2p_l124_90f030d837_12.get()
    global _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a, unit_0090fdfaaad8, unit_13c958c86578, unit_41a0f735a912, unit_85441b2ce661, unit_8f845ae2e93b, unit_caa59d59ce3c, unit_e5f333c942a7, unit_edcfcb5b6843
    if not _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_13c958c86578
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_8 as unit_8f845ae2e93b
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_rt_browser_replay_ts_mainReplay_9832_931b30589a = True
    try:
        value_14 = _Vector([], 0)
        local_t2p_l125_dfc203f750_14 = _Cell(value_14)
        value_16 = local_t2p_l125_dfc203f750_14
        value_17 = value_16
        local_t2p_l126_a538c967b7_17 = value_17
        value_19 = _Vector([], 0)
        local_t2p_l127_ca7e0756c7_19 = _Cell(value_19)
        value_21 = local_t2p_l127_ca7e0756c7_19
        value_22 = value_21
        local_t2p_l128_3a025aedb1_22 = value_22
        value_24 = _Vector([], 0)
        local_t2p_l129_56603719a4_24 = _Cell(value_24)
        value_26 = local_t2p_l129_56603719a4_24
        value_27 = value_26
        local_t2p_l130_57da4bd172_27 = value_27
        value_29 = _Vector([], 0)
        local_t2p_l131_8161343142_29 = _Cell(value_29)
        value_31 = local_t2p_l131_8161343142_29
        value_32 = value_31
        local_t2p_l132_5f21fb8a24_32 = value_32
        value_34 = _Vector([], 0)
        local_t2p_l133_93c8fd8dd5_34 = _Cell(value_34)
        value_36 = local_t2p_l133_93c8fd8dd5_34
        value_37 = value_36
        local_t2p_l134_a802cd0be7_37 = value_37
        value_39 = local_t2p_l120_83e9545801_8
        value_40 = unit_13c958c86578.fn_t2p_rt_node_process_ts_jsNodePlatform_14_d8421e7df6(state)
        value_41 = local_t2p_l130_57da4bd172_27
        value_42 = _Cell(value_41)
        def value_43(capture0):
            def invoke(argument1):
                return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266(state, capture0, _Cell(argument1))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _Cell(value_44)
                return value_43(value_45)
            return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a219688266), (state, capture0,))
        value_46 = value_43(value_42)
        value_47 = local_t2p_l112_d2555c70f0_0
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l132_5f21fb8a24_32
        value_50 = _Cell(value_49)
        def value_51(capture0, capture1):
            def invoke(argument2, argument3):
                return fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
            def clone():
                value_52 = capture0._value if not capture0._state else capture0.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                value_55 = capture1._value if not capture1._state else capture1.get()
                value_56 = _Cell(value_55)
                return value_51(value_54, value_56)
            return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f), (state, capture0, capture1,))
        value_57 = value_51(value_48, value_50)
        value_58 = local_t2p_l130_57da4bd172_27
        value_59 = _Cell(value_58)
        def value_60(capture0):
            def invoke(argument1):
                return unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712(state, capture0, _Cell(argument1))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _Cell(value_61)
                return value_60(value_62)
            return _Function(unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712, invoke, clone, state._function_code(unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_421ad86712), (state, capture0,))
        value_63 = value_60(value_59)
        def value_64():
            def invoke(argument0):
                return unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498(state, _Cell(argument0))
            def clone():
                return value_64()
            return _Function(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498, invoke, clone, state._function_code(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1df4d82498), (state, ))
        value_65 = value_64()
        value_66 = local_t2p_l130_57da4bd172_27
        value_67 = _Cell(value_66)
        def value_68(capture0):
            def invoke(argument1):
                return unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6(state, capture0, _Cell(argument1))
            def clone():
                value_69 = capture0._value if not capture0._state else capture0.get()
                value_70 = _Cell(value_69)
                return value_68(value_70)
            return _Function(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6, invoke, clone, state._function_code(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_003b730ed6), (state, capture0,))
        value_71 = value_68(value_67)
        value_72 = unit_edcfcb5b6843.Type_t2p_rt_electron_main_ts_JsMainHost_2792__f9a3f83897(value_39, value_40, value_46, value_57, value_63, value_65, value_71)
        local_t2p_l135_096085a258_72 = _Cell(value_72)
        value_74 = local_t2p_l135_096085a258_72
        value_75 = value_74
        local_t2p_l136_ae846fa7aa_75 = value_75
        value_77 = None
        try:
            try:
                value_79 = local_t2p_l112_d2555c70f0_0
                value_80 = local_t2p_l113_2af19f2002_1
                value_81 = local_t2p_l121_e79894b9e9_9
                value_82 = local_t2p_l122_6062ad4e09_10
                value_83 = local_t2p_l114_c1b047f1d0_2
                value_84 = _Cell(value_83)
                value_85 = local_t2p_l115_7d3eede67d_3
                value_86 = _Cell(value_85)
                value_87 = local_t2p_l116_1b5eaeac14_4
                value_88 = _Cell(value_87)
                value_89 = local_t2p_l117_eddef7ff3e_5
                value_90 = _Cell(value_89)
                value_91 = local_t2p_l118_0f6ac37989_6
                value_92 = _Cell(value_91)
                value_93 = local_t2p_l119_ee62bc8e3f_7
                value_94 = _Cell(value_93)
                value_95 = local_t2p_l126_a538c967b7_17
                value_96 = _Cell(value_95)
                value_97 = local_t2p_l128_3a025aedb1_22
                value_98 = _Cell(value_97)
                value_99 = local_t2p_l130_57da4bd172_27
                value_100 = _Cell(value_99)
                value_101 = local_t2p_l132_5f21fb8a24_32
                value_102 = _Cell(value_101)
                value_103 = local_t2p_l134_a802cd0be7_37
                value_104 = _Cell(value_103)
                value_105 = local_t2p_l136_ae846fa7aa_75
                value_106 = _Cell(value_105)
                def value_107(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_108 = capture0._value if not capture0._state else capture0.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture1._value if not capture1._state else capture1.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture2._value if not capture2._state else capture2.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture3._value if not capture3._state else capture3.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture4._value if not capture4._state else capture4.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture5._value if not capture5._state else capture5.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture6._value if not capture6._state else capture6.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture7._value if not capture7._state else capture7.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture8._value if not capture8._state else capture8.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture9._value if not capture9._state else capture9.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture10._value if not capture10._state else capture10.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture11._value if not capture11._state else capture11.get()
                        value_131 = _Cell(value_130)
                        return value_107(value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335, invoke, clone, state._function_code(unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_83cc805335), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_132 = value_107(value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106)
                value_133 = local_t2p_l126_a538c967b7_17
                value_134 = _Cell(value_133)
                value_135 = local_t2p_l132_5f21fb8a24_32
                value_136 = _Cell(value_135)
                value_137 = local_t2p_l134_a802cd0be7_37
                value_138 = _Cell(value_137)
                def value_139(capture0, capture1, capture2):
                    def invoke():
                        return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da(state, capture0, capture1, capture2)
                    def clone():
                        value_140 = capture0._value if not capture0._state else capture0.get()
                        value_141 = _Cell(value_140)
                        value_142 = capture1._value if not capture1._state else capture1.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture2._value if not capture2._state else capture2.get()
                        value_145 = _Cell(value_144)
                        return value_139(value_141, value_143, value_145)
                    return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_aaa8dcb5da), (state, capture0, capture1, capture2,))
                value_146 = value_139(value_134, value_136, value_138)
                value_147 = local_t2p_l123_b768544202_11
                value_148 = local_t2p_l124_90f030d837_12
                value_149 = fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9(state, value_79, value_80, value_81, value_82, value_132, value_146, value_147, value_148, True)
            except _Thrown as value_78:
                raise
        except BaseException as value_78:
            value_77 = value_78
        if not isinstance(value_77, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_77):
                    local_t2p_l137_81d478ef98_149 = 0.0
                    while True:
                        value_151 = local_t2p_l137_81d478ef98_149
                        value_152 = local_t2p_l128_3a025aedb1_22
                        if value_152 is None:
                            raise PortableFault(1, None)
                        value_153 = value_152._value if not value_152._state else value_152.get()
                        value_154 = len(value_153.cells)
                        value_155 = int(value_154) & ((1 << 64) - 1)
                        value_156 = float(value_155)
                        value_157 = value_151 < value_156
                        value_158 = value_157
                        if not value_158:
                            break
                        try:
                            def value_159():
                                nonlocal local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, local_t2p_l117_eddef7ff3e_5, local_t2p_l118_0f6ac37989_6, local_t2p_l119_ee62bc8e3f_7, local_t2p_l120_83e9545801_8, local_t2p_l121_e79894b9e9_9, local_t2p_l122_6062ad4e09_10, local_t2p_l123_b768544202_11, local_t2p_l124_90f030d837_12, local_t2p_l137_81d478ef98_149
                                value_160 = local_t2p_l128_3a025aedb1_22
                                if value_160 is None:
                                    raise PortableFault(1, None)
                                value_161 = value_160._value if not value_160._state else value_160.get()
                                value_162 = local_t2p_l137_81d478ef98_149
                                value_163 = value_162
                                if math.isnan(value_163):
                                    value_163 = 0
                                elif math.isinf(value_163):
                                    value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                                else:
                                    value_163 = int(value_163)
                                value_164 = int(value_163) & ((1 << 64) - 1)
                                if value_164 < 0 or value_164 >= len(value_161.cells):
                                    raise PortableFault(1, None)
                                value_165 = value_161.cells[value_164]
                                value_165 = value_165._value if not value_165._state else value_165.get()
                                value_166 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_8fd5acc08a(state, value_165, True)
                            value_159()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            def value_167():
                                nonlocal local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, local_t2p_l117_eddef7ff3e_5, local_t2p_l118_0f6ac37989_6, local_t2p_l119_ee62bc8e3f_7, local_t2p_l120_83e9545801_8, local_t2p_l121_e79894b9e9_9, local_t2p_l122_6062ad4e09_10, local_t2p_l123_b768544202_11, local_t2p_l124_90f030d837_12, local_t2p_l137_81d478ef98_149
                                value_168 = local_t2p_l137_81d478ef98_149
                                value_169 = value_168 + 1.0
                                local_t2p_l137_81d478ef98_149 = value_169
                            value_167()
                        except _Continue:
                            continue
                        except _Break:
                            break
                    local_t2p_l138_ca7e7b6362_169 = 0.0
                    while True:
                        value_171 = local_t2p_l138_ca7e7b6362_169
                        value_172 = local_t2p_l126_a538c967b7_17
                        if value_172 is None:
                            raise PortableFault(1, None)
                        value_173 = value_172._value if not value_172._state else value_172.get()
                        value_174 = len(value_173.cells)
                        value_175 = int(value_174) & ((1 << 64) - 1)
                        value_176 = float(value_175)
                        value_177 = value_171 < value_176
                        value_178 = value_177
                        if not value_178:
                            break
                        try:
                            def value_179():
                                nonlocal local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, local_t2p_l117_eddef7ff3e_5, local_t2p_l118_0f6ac37989_6, local_t2p_l119_ee62bc8e3f_7, local_t2p_l120_83e9545801_8, local_t2p_l121_e79894b9e9_9, local_t2p_l122_6062ad4e09_10, local_t2p_l123_b768544202_11, local_t2p_l124_90f030d837_12, local_t2p_l138_ca7e7b6362_169
                                value_180 = local_t2p_l126_a538c967b7_17
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180._value if not value_180._state else value_180.get()
                                value_182 = local_t2p_l138_ca7e7b6362_169
                                value_183 = value_182
                                if math.isnan(value_183):
                                    value_183 = 0
                                elif math.isinf(value_183):
                                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                else:
                                    value_183 = int(value_183)
                                value_184 = int(value_183) & ((1 << 64) - 1)
                                if value_184 < 0 or value_184 >= len(value_181.cells):
                                    raise PortableFault(1, None)
                                value_185 = value_181.cells[value_184]
                                value_185 = value_185._value if not value_185._state else value_185.get()
                                value_186 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3(state, value_185, True)
                            value_179()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            def value_187():
                                nonlocal local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, local_t2p_l114_c1b047f1d0_2, local_t2p_l115_7d3eede67d_3, local_t2p_l116_1b5eaeac14_4, local_t2p_l117_eddef7ff3e_5, local_t2p_l118_0f6ac37989_6, local_t2p_l119_ee62bc8e3f_7, local_t2p_l120_83e9545801_8, local_t2p_l121_e79894b9e9_9, local_t2p_l122_6062ad4e09_10, local_t2p_l123_b768544202_11, local_t2p_l124_90f030d837_12, local_t2p_l138_ca7e7b6362_169
                                value_188 = local_t2p_l138_ca7e7b6362_169
                                value_189 = value_188 + 1.0
                                local_t2p_l138_ca7e7b6362_169 = value_189
                            value_187()
                        except _Continue:
                            continue
                        except _Break:
                            break
            except BaseException as value_78:
                value_77 = value_78
        if value_77 is not None:
            raise value_77
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_windowEvent_188_902653b95a = False
def fn_t2p_rt_browser_replay_ts_windowEvent_188_902653b95a(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, _by_value=False) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_windowEvent_188_902653b95a"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
    global _linked_fn_t2p_rt_browser_replay_ts_windowEvent_188_902653b95a, unit_0090fdfaaad8, unit_129b7a1e05cc, unit_767dd32693a4, unit_8f845ae2e93b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_windowEvent_188_902653b95a:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_8 as unit_8f845ae2e93b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_windowEvent_188_902653b95a = True
    try:
        value_3 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, "/dev/stdin", 0.0, "r", True)
        local_t2p_l181_d33c509333_3 = value_3
        value_5 = local_t2p_l181_d33c509333_3
        if value_5 is None:
            raise PortableFault(1, None)
        value_6 = value_5._value if not value_5._state else value_5.get()
        value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
        value_8 = value_7 != ""
        if value_8:
            value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: document event channel unavailable", True)
            value_10 = -(1.0)
            raise _Return(value_10)
        else:
            pass
        value_11 = local_t2p_l181_d33c509333_3
        if value_11 is None:
            raise PortableFault(1, None)
        value_12 = value_11._value if not value_11._state else value_11.get()
        value_13 = (value_12._fields[9].get() if value_12._addressed & (1 << 9) else value_12._fields[9])
        value_14 = local_t2p_l181_d33c509333_3
        if value_14 is None:
            raise PortableFault(1, None)
        value_15 = value_14._value if not value_14._state else value_14.get()
        value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
        value_17 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_13, value_16)
        local_t2p_l182_cadb927072_17 = _Cell(value_17)
        value_19 = local_t2p_l182_cadb927072_17
        value_20 = value_19
        local_t2p_l183_c8ce4b4dfb_20 = value_20
        value_22 = None
        try:
            try:
                value_24 = local_t2p_l180_1b5db7117d_1
                local_t2p_l184_b59a86a168_24 = value_24
                value_26 = local_t2p_l184_b59a86a168_24
                value_27 = value_26 == 0.0
                if value_27:
                    value_28 = "0"
                else:
                    value_29 = local_t2p_l184_b59a86a168_24
                    value_30 = _t2p_float_text(value_29, 64, "Decimal")
                    value_28 = value_30
                value_31 = value_28
                value_32 = "T2_BROWSER_READY " + value_31
                value_33 = value_32 + " "
                value_34 = local_t2p_l179_3f91bb9e57_0
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34._value if not value_34._state else value_34.get()
                value_36 = (value_35._fields[10].get() if value_35._addressed & (1 << 10) else value_35._fields[10])
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36._value if not value_36._state else value_36.get()
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                local_t2p_l185_cf50a3ed13_38 = value_38
                value_40 = local_t2p_l185_cf50a3ed13_38
                value_41 = value_40 == 0.0
                if value_41:
                    value_42 = "0"
                else:
                    value_43 = local_t2p_l185_cf50a3ed13_38
                    value_44 = _t2p_float_text(value_43, 64, "Decimal")
                    value_42 = value_44
                value_45 = value_42
                value_46 = value_33 + value_45
                value_47 = value_46
                sys.stdout.write(" ".join([value_47]) + "\n")
                value_48 = local_t2p_l183_c8ce4b4dfb_20
                value_49 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_48, 16.0, True)
                local_t2p_l186_9ff616a9ae_49 = value_49
                value_51 = local_t2p_l186_9ff616a9ae_49
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51._value if not value_51._state else value_51.get()
                value_53 = len(value_52.cells)
                value_54 = int(value_53) & ((1 << 64) - 1)
                value_55 = float(value_54)
                value_56 = value_55 == 0.0
                if value_56:
                    value_57 = -(1.0)
                    raise _Return(value_57)
                else:
                    pass
                value_58 = local_t2p_l186_9ff616a9ae_49
                value_59 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_58, 12.0, True)
                local_t2p_l187_a8ac76b31e_59 = value_59
                value_61 = local_t2p_l187_a8ac76b31e_59
                value_62 = value_61 > 8192.0
                if value_62:
                    value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: oversized native event", True)
                    value_64 = -(1.0)
                    raise _Return(value_64)
                else:
                    pass
                value_65 = local_t2p_l183_c8ce4b4dfb_20
                value_66 = local_t2p_l187_a8ac76b31e_59
                value_67 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_inputBytes_2907_112423ea1c(state, value_65, value_66, True)
                local_t2p_l188_42f5e9db0d_67 = value_67
                value_69 = local_t2p_l179_3f91bb9e57_0
                value_70 = local_t2p_l180_1b5db7117d_1
                value_71 = local_t2p_l186_9ff616a9ae_49
                value_72 = local_t2p_l188_42f5e9db0d_67
                value_73 = unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_jsBrowserWindow_917ea2c09b(state, value_69, value_70, value_71, value_72, True)
                if value_73:
                    value_75 = local_t2p_l186_9ff616a9ae_49
                    value_76 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3433____aa728b16cb(state, value_75, 4.0, True)
                    value_74 = value_76
                else:
                    value_77 = -(1.0)
                    value_74 = value_77
                raise _Return(value_74)
            except _Thrown as value_23:
                raise
        except BaseException as value_23:
            value_22 = value_23
        if not isinstance(value_22, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_22):
                    value_78 = local_t2p_l183_c8ce4b4dfb_20
                    value_79 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_78, True)
            except BaseException as value_23:
                value_22 = value_23
        if value_22 is not None:
            raise value_22
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9 = False
def fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, local_t2p_l202_29620d5fd4_3, local_t2p_l203_4e0e49947a_4, local_t2p_l204_5d2babe075_5, local_t2p_l205_1523613f66_6, local_t2p_l206_5d7f623191_7, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9"
    if not _by_value:
        local_t2p_l199_7c77063e68_0 = local_t2p_l199_7c77063e68_0._value if not local_t2p_l199_7c77063e68_0._state else local_t2p_l199_7c77063e68_0.get()
        local_t2p_l200_41909c15b8_1 = local_t2p_l200_41909c15b8_1._value if not local_t2p_l200_41909c15b8_1._state else local_t2p_l200_41909c15b8_1.get()
        local_t2p_l201_6cec617665_2 = local_t2p_l201_6cec617665_2._value if not local_t2p_l201_6cec617665_2._state else local_t2p_l201_6cec617665_2.get()
        local_t2p_l202_29620d5fd4_3 = local_t2p_l202_29620d5fd4_3._value if not local_t2p_l202_29620d5fd4_3._state else local_t2p_l202_29620d5fd4_3.get()
        local_t2p_l203_4e0e49947a_4 = local_t2p_l203_4e0e49947a_4._value if not local_t2p_l203_4e0e49947a_4._state else local_t2p_l203_4e0e49947a_4.get()
        local_t2p_l204_5d2babe075_5 = local_t2p_l204_5d2babe075_5._value if not local_t2p_l204_5d2babe075_5._state else local_t2p_l204_5d2babe075_5.get()
        local_t2p_l205_1523613f66_6 = local_t2p_l205_1523613f66_6._value if not local_t2p_l205_1523613f66_6._state else local_t2p_l205_1523613f66_6.get()
        local_t2p_l206_5d7f623191_7 = local_t2p_l206_5d7f623191_7._value if not local_t2p_l206_5d7f623191_7._state else local_t2p_l206_5d7f623191_7.get()
    global _linked_fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9, unit_0090fdfaaad8, unit_129b7a1e05cc, unit_1fd1babd2492, unit_259b81372571, unit_26d83b3b3348, unit_502dee50c8d5, unit_51fda80c043a, unit_64879266731e, unit_978244ecfe9e, unit_a5245738e9c6, unit_afafec92a2a5, unit_b534c5afe96c, unit_bf1fa2fbb3cc, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_2 as unit_259b81372571
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_f as unit_26d83b3b3348
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_1 as unit_502dee50c8d5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_7 as unit_64879266731e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_replay_20889____f03a5fd8d9 = True
    try:
        value_9 = None
        try:
            try:
                value_11 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "PCC_DOCUMENT_EVENTS", True)
                local_t2p_l207_f203ca8f52_11 = value_11
                value_13 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "PCC_DOCUMENT_LAYOUT", True)
                local_t2p_l208_22c452a454_13 = value_13
                value_15 = local_t2p_l207_f203ca8f52_11
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15._value if not value_15._state else value_15.get()
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                value_18 = value_17
                if value_17:
                    value_19 = local_t2p_l207_f203ca8f52_11
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19._value if not value_19._state else value_19.get()
                    value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                    value_22 = value_21 == "1"
                    value_18 = value_22
                local_t2p_l209_724b6680cc_22 = value_18
                value_24 = local_t2p_l208_22c452a454_13
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l208_22c452a454_13
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28._value if not value_28._state else value_28.get()
                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                    value_31 = value_30 == "1"
                    value_27 = value_31
                local_t2p_l210_0f00f135c2_31 = value_27
                value_33 = local_t2p_l202_29620d5fd4_3
                value_34 = value_33
                if value_33:
                    value_35 = local_t2p_l210_0f00f135c2_31
                    value_36 = not (value_35)
                    value_37 = value_36
                    if not value_36:
                        value_38 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, "PCC_DOCUMENT_TRACE_ERRORS", True)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38._value if not value_38._state else value_38.get()
                        value_40 = (value_39._fields[1].get() if value_39._addressed & (1 << 1) else value_39._fields[1])
                        value_41 = value_40 == "1"
                        value_37 = value_41
                    value_34 = value_37
                local_t2p_l211_804722c2e7_41 = value_34
                value_43 = local_t2p_l209_724b6680cc_22
                value_44 = value_43
                if value_43:
                    value_45 = local_t2p_l210_0f00f135c2_31
                    value_46 = not (value_45)
                    value_47 = value_46
                    if not value_46:
                        value_48 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31(state)
                        value_47 = value_48
                    value_44 = value_47
                if value_44:
                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: live events require an exclusive measured document", True)
                    raise _Return(None)
                else:
                    pass
                def value_50():
                    def invoke():
                        return unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_648575bebf(state)
                    def clone():
                        return value_50()
                    return _Function(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_648575bebf, invoke, clone, state._function_code(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_648575bebf), (state, ))
                value_51 = value_50()
                local_t2p_l212_c44a312e45_51 = _Cell(value_51)
                value_53 = local_t2p_l199_7c77063e68_0
                value_54 = _Cell(value_53)
                value_55 = local_t2p_l200_41909c15b8_1
                value_56 = _Cell(value_55)
                value_57 = local_t2p_l201_6cec617665_2
                value_58 = _Cell(value_57)
                value_59 = local_t2p_l203_4e0e49947a_4
                value_60 = _Cell(value_59)
                value_61 = local_t2p_l205_1523613f66_6
                value_62 = _Cell(value_61)
                value_63 = local_t2p_l206_5d7f623191_7
                value_64 = _Cell(value_63)
                value_65 = local_t2p_l209_724b6680cc_22
                value_66 = _Cell(value_65)
                value_67 = local_t2p_l212_c44a312e45_51
                value_68 = _Cell(value_67)
                def value_69(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_70 = capture0._value if not capture0._state else capture0.get()
                        value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                        value_72 = _Cell(value_71)
                        value_73 = capture1._value if not capture1._state else capture1.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture2._value if not capture2._state else capture2.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture3._value if not capture3._state else capture3.get()
                        value_78 = value_77.clone() if value_77 is not None else None
                        value_79 = _Cell(value_78)
                        value_80 = capture4._value if not capture4._state else capture4.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture5._value if not capture5._state else capture5.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture6._value if not capture6._state else capture6.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture7._value if not capture7._state else capture7.get()
                        value_87 = _Cell(value_86)
                        return value_69(value_72, value_74, value_76, value_79, value_81, value_83, value_85, value_87)
                    return _Function(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea, invoke, clone, state._function_code(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_8a71bcfbea), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_88 = value_69(value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                local_t2p_l213_82c75efeee_88 = value_88
                value_90 = local_t2p_l199_7c77063e68_0
                value_91 = local_t2p_l200_41909c15b8_1
                value_92 = local_t2p_l201_6cec617665_2
                def value_93():
                    def invoke(argument0):
                        return unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca(state, _Cell(argument0))
                    def clone():
                        return value_93()
                    return _Function(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca, invoke, clone, state._function_code(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_5ce40c74ca), (state, ))
                value_94 = value_93()
                value_95 = local_t2p_l211_804722c2e7_41
                value_96 = _Cell(value_95)
                def value_97(capture0):
                    def invoke(argument1, argument2):
                        return unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_19854d47bc(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_98 = capture0._value if not capture0._state else capture0.get()
                        value_99 = _Cell(value_98)
                        return value_97(value_99)
                    return _Function(unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_19854d47bc, invoke, clone, state._function_code(unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_19854d47bc), (state, capture0,))
                value_100 = value_97(value_96)
                value_101 = local_t2p_l213_82c75efeee_88
                value_102 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b(state, value_90, value_91, value_92, value_94, value_100, value_101, True)
                local_t2p_l214_0cab2ba1c0_102 = value_102
                value_104 = None
                try:
                    try:
                        def value_106():
                            nonlocal local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, local_t2p_l202_29620d5fd4_3, local_t2p_l203_4e0e49947a_4, local_t2p_l204_5d2babe075_5, local_t2p_l205_1523613f66_6, local_t2p_l206_5d7f623191_7, local_t2p_l209_724b6680cc_22, local_t2p_l210_0f00f135c2_31, local_t2p_l211_804722c2e7_41
                            value_107 = local_t2p_l214_0cab2ba1c0_102
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107._value if not value_107._state else value_107.get()
                            value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                            local_t2p_l215_d22d0faa12_109 = value_109
                            value_111 = local_t2p_l215_d22d0faa12_109
                            value_112 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_4250630fc1(state, value_111, True)
                            local_t2p_l216_8c17a7d239_112 = value_112
                            local_t2p_l217_b4ca42f6f8_113 = _Cell(0.0)
                            value_115 = -(1.0)
                            local_t2p_l218_d0778f7314_115 = _Cell(value_115)
                            value_117 = -(1.0)
                            local_t2p_l219_02df5149c4_117 = _Cell(value_117)
                            local_t2p_l220_e44eb8cb0e_118 = _Cell("")
                            value_120 = local_t2p_l215_d22d0faa12_109
                            value_121 = _Cell(value_120)
                            value_122 = local_t2p_l216_8c17a7d239_112
                            value_123 = _Cell(value_122)
                            value_124 = local_t2p_l217_b4ca42f6f8_113
                            value_125 = _Cell(value_124)
                            value_126 = local_t2p_l218_d0778f7314_115
                            value_127 = _Cell(value_126)
                            value_128 = local_t2p_l219_02df5149c4_117
                            value_129 = _Cell(value_128)
                            value_130 = local_t2p_l220_e44eb8cb0e_118
                            value_131 = _Cell(value_130)
                            def value_132(capture0, capture1, capture2, capture3, capture4, capture5):
                                def invoke():
                                    return unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90(state, capture0, capture1, capture2, capture3, capture4, capture5)
                                def clone():
                                    value_133 = capture0._value if not capture0._state else capture0.get()
                                    value_134 = _Cell(value_133)
                                    value_135 = capture1._value if not capture1._state else capture1.get()
                                    value_136 = value_135.clone() if value_135 is not None else None
                                    value_137 = _Cell(value_136)
                                    value_138 = capture2._value if not capture2._state else capture2.get()
                                    value_139 = _Cell(value_138)
                                    value_140 = capture3._value if not capture3._state else capture3.get()
                                    value_141 = _Cell(value_140)
                                    value_142 = capture4._value if not capture4._state else capture4.get()
                                    value_143 = _Cell(value_142)
                                    value_144 = capture5._value if not capture5._state else capture5.get()
                                    value_145 = _Cell(value_144)
                                    return value_132(value_134, value_137, value_139, value_141, value_143, value_145)
                                return _Function(unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90, invoke, clone, state._function_code(unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_9a2b895e90), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                            value_146 = value_132(value_121, value_123, value_125, value_127, value_129, value_131)
                            local_t2p_l221_d6c300ab65_146 = value_146
                            value_148 = local_t2p_l210_0f00f135c2_31
                            if value_148:
                                value_150 = local_t2p_l215_d22d0faa12_109
                                value_151 = local_t2p_l221_d6c300ab65_146
                                def value_152():
                                    def invoke(argument0, argument1):
                                        return unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22(state, _Cell(argument0), _Cell(argument1))
                                    def clone():
                                        return value_152()
                                    return _Function(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22, invoke, clone, state._function_code(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_hostBox_25014___863b2edd22), (state, ))
                                value_153 = value_152()
                                value_154 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_d968a7f373(state, value_150, value_151, value_153, True)
                                value_149 = value_154
                            else:
                                value_155 = local_t2p_l221_d6c300ab65_146
                                value_149 = value_155
                            local_t2p_l222_6f0d581dde_155 = value_149
                            value_157 = local_t2p_l214_0cab2ba1c0_102
                            value_158 = local_t2p_l212_c44a312e45_51._value if not local_t2p_l212_c44a312e45_51._state else local_t2p_l212_c44a312e45_51.get()
                            value_159 = local_t2p_l222_6f0d581dde_155
                            value_160 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_clickHost_7039__aad91e5b31(state)
                            value_161 = not (value_160)
                            value_162 = local_t2p_l209_724b6680cc_22
                            value_163 = unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_jsBrowserStartu_e0d0338be6(state, value_157, value_158, value_159, value_161, value_162, True)
                            value_164 = local_t2p_l209_724b6680cc_22
                            if value_164:
                                value_165 = local_t2p_l204_5d2babe075_5
                                if value_165 is None:
                                    raise PortableFault(1, None)
                                value_166 = value_165.invoke()
                                value_167 = local_t2p_l215_d22d0faa12_109
                                if value_167 is None:
                                    raise PortableFault(1, None)
                                value_168 = value_167._value if not value_167._state else value_167.get()
                                value_169 = (value_168._fields[13].get() if value_168._addressed & (1 << 13) else value_168._fields[13])
                                value_170 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_169, True)
                                while True:
                                    value_171 = local_t2p_l215_d22d0faa12_109
                                    if value_171 is None:
                                        raise PortableFault(1, None)
                                    value_172 = value_171._value if not value_171._state else value_171.get()
                                    value_173 = (value_172._fields[13].get() if value_172._addressed & (1 << 13) else value_172._fields[13])
                                    if value_173 is None:
                                        raise PortableFault(1, None)
                                    value_174 = value_173._value if not value_173._state else value_173.get()
                                    value_175 = (value_174._fields[7].get() if value_174._addressed & (1 << 7) else value_174._fields[7])
                                    value_176 = not (value_175)
                                    value_177 = value_176
                                    if not value_177:
                                        break
                                    try:
                                        value_178 = local_t2p_l218_d0778f7314_115._value if not local_t2p_l218_d0778f7314_115._state else local_t2p_l218_d0778f7314_115.get()
                                        value_179 = local_t2p_l215_d22d0faa12_109
                                        if value_179 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_179._value if not value_179._state else value_179.get()
                                        value_181 = (value_180._fields[1].get() if value_180._addressed & (1 << 1) else value_180._fields[1])
                                        if value_181 is None:
                                            raise PortableFault(1, None)
                                        value_182 = value_181._value if not value_181._state else value_181.get()
                                        value_183 = (value_182._fields[0].get() if value_182._addressed & (1 << 0) else value_182._fields[0])
                                        if value_183 is None:
                                            raise PortableFault(1, None)
                                        value_184 = value_183._value if not value_183._state else value_183.get()
                                        value_185 = (value_184._fields[4].get() if value_184._addressed & (1 << 4) else value_184._fields[4])
                                        value_186 = value_178 != value_185
                                        value_187 = value_186
                                        if not value_186:
                                            value_188 = local_t2p_l219_02df5149c4_117._value if not local_t2p_l219_02df5149c4_117._state else local_t2p_l219_02df5149c4_117.get()
                                            value_189 = local_t2p_l215_d22d0faa12_109
                                            if value_189 is None:
                                                raise PortableFault(1, None)
                                            value_190 = value_189._value if not value_189._state else value_189.get()
                                            value_191 = (value_190._fields[10].get() if value_190._addressed & (1 << 10) else value_190._fields[10])
                                            if value_191 is None:
                                                raise PortableFault(1, None)
                                            value_192 = value_191._value if not value_191._state else value_191.get()
                                            value_193 = (value_192._fields[2].get() if value_192._addressed & (1 << 2) else value_192._fields[2])
                                            if value_193:
                                                value_195 = local_t2p_l215_d22d0faa12_109
                                                if value_195 is None:
                                                    raise PortableFault(1, None)
                                                value_196 = value_195._value if not value_195._state else value_195.get()
                                                value_197 = (value_196._fields[10].get() if value_196._addressed & (1 << 10) else value_196._fields[10])
                                                if value_197 is None:
                                                    raise PortableFault(1, None)
                                                value_198 = value_197._value if not value_197._state else value_197.get()
                                                value_199 = (value_198._fields[1].get() if value_198._addressed & (1 << 1) else value_198._fields[1])
                                                value_194 = value_199
                                            else:
                                                value_200 = -(1.0)
                                                value_194 = value_200
                                            value_201 = value_188 != value_194
                                            value_187 = value_201
                                        value_202 = value_187
                                        if not value_187:
                                            value_203 = local_t2p_l220_e44eb8cb0e_118._value if not local_t2p_l220_e44eb8cb0e_118._state else local_t2p_l220_e44eb8cb0e_118.get()
                                            value_204 = local_t2p_l215_d22d0faa12_109
                                            value_205 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_04550b03dc(state, value_204, True)
                                            value_206 = value_203 != value_205
                                            value_202 = value_206
                                        if value_202:
                                            value_207 = local_t2p_l222_6f0d581dde_155
                                            if value_207 is None:
                                                raise PortableFault(1, None)
                                            value_208 = value_207.invoke()
                                        else:
                                            pass
                                        value_209 = local_t2p_l215_d22d0faa12_109
                                        value_210 = local_t2p_l217_b4ca42f6f8_113._value if not local_t2p_l217_b4ca42f6f8_113._state else local_t2p_l217_b4ca42f6f8_113.get()
                                        value_211 = fn_t2p_rt_browser_replay_ts_windowEvent_188_902653b95a(state, value_209, value_210, True)
                                        local_t2p_l223_5ab93ccfa9_211 = value_211
                                        value_213 = local_t2p_l223_5ab93ccfa9_211
                                        value_214 = value_213 < 0.0
                                        if value_214:
                                            raise _Break()
                                        else:
                                            pass
                                        value_215 = local_t2p_l214_0cab2ba1c0_102
                                        value_216 = local_t2p_l204_5d2babe075_5
                                        value_217 = local_t2p_l223_5ab93ccfa9_211
                                        value_218 = value_217 == 0.0
                                        value_219 = unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_b3be7d52b4(state, value_215, value_216, value_218, True)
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
                                value_220 = local_t2p_l204_5d2babe075_5
                                if value_220 is None:
                                    raise PortableFault(1, None)
                                value_221 = value_220.invoke()
                                value_222 = local_t2p_l214_0cab2ba1c0_102
                                value_223 = local_t2p_l204_5d2babe075_5
                                value_224 = local_t2p_l222_6f0d581dde_155
                                value_225 = unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_documentClicks__49b7c81e7f(state, value_222, value_223, value_224, True)
                            value_226 = "t2p-browser-replay: original source initialization completed; native rendering is not qualified"
                            sys.stdout.write(" ".join([value_226]) + "\n")
                            value_227 = "t2p-browser-replay: document nodes"
                            value_228 = local_t2p_l214_0cab2ba1c0_102
                            if value_228 is None:
                                raise PortableFault(1, None)
                            value_229 = value_228._value if not value_228._state else value_228.get()
                            value_230 = (value_229._fields[0].get() if value_229._addressed & (1 << 0) else value_229._fields[0])
                            if value_230 is None:
                                raise PortableFault(1, None)
                            value_231 = value_230._value if not value_230._state else value_230.get()
                            value_232 = (value_231._fields[1].get() if value_231._addressed & (1 << 1) else value_231._fields[1])
                            if value_232 is None:
                                raise PortableFault(1, None)
                            value_233 = value_232._value if not value_232._state else value_232.get()
                            value_234 = (value_233._fields[0].get() if value_233._addressed & (1 << 0) else value_233._fields[0])
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234._value if not value_234._state else value_234.get()
                            value_236 = (value_235._fields[1].get() if value_235._addressed & (1 << 1) else value_235._fields[1])
                            if value_236 is None:
                                raise PortableFault(1, None)
                            value_237 = value_236._value if not value_236._state else value_236.get()
                            value_238 = len(value_237.cells)
                            value_239 = int(value_238) & ((1 << 64) - 1)
                            value_240 = float(value_239)
                            value_241 = _t2p_float_text(value_240, 64, "Decimal")
                            sys.stdout.write(" ".join([value_227, value_241]) + "\n")
                        value_106()
                    except _Thrown as value_105:
                        raise
                except BaseException as value_105:
                    value_104 = value_105
                if not isinstance(value_104, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_104):
                            def value_242():
                                nonlocal local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1, local_t2p_l201_6cec617665_2, local_t2p_l202_29620d5fd4_3, local_t2p_l203_4e0e49947a_4, local_t2p_l204_5d2babe075_5, local_t2p_l205_1523613f66_6, local_t2p_l206_5d7f623191_7, local_t2p_l209_724b6680cc_22, local_t2p_l210_0f00f135c2_31, local_t2p_l211_804722c2e7_41
                                value_243 = local_t2p_l214_0cab2ba1c0_102
                                value_244 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_a0f84c58be(state, value_243, True)
                            value_242()
                    except BaseException as value_105:
                        value_104 = value_105
                if value_104 is not None:
                    raise value_104
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l224_cf6aece5de_244 = _Cell(value_10.value)
                    value_246 = local_t2p_l224_cf6aece5de_244._value if not local_t2p_l224_cf6aece5de_244._state else local_t2p_l224_cf6aece5de_244.get()
                    value_247 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_246, True)
                    value_248 = "t2p: browser source exception: " + value_247
                    value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_248, True)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f"
    if not _by_value:
        local_t2p_l345_3f7dd99a61_0 = local_t2p_l345_3f7dd99a61_0._value if not local_t2p_l345_3f7dd99a61_0._state else local_t2p_l345_3f7dd99a61_0.get()
        local_t2p_l346_6915abd1f2_1 = local_t2p_l346_6915abd1f2_1._value if not local_t2p_l346_6915abd1f2_1._state else local_t2p_l346_6915abd1f2_1.get()
        local_t2p_l348_5ae7dcd2e8_3 = local_t2p_l348_5ae7dcd2e8_3._value if not local_t2p_l348_5ae7dcd2e8_3._state else local_t2p_l348_5ae7dcd2e8_3.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f, unit_276a81d31fb4, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_bb57dc6d4f = True
    try:
        value_5 = local_t2p_l345_3f7dd99a61_0
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "document", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "path", True)
        local_t2p_l349_5e2d6d5316_7 = value_7
        value_9 = local_t2p_l349_5e2d6d5316_7
        value_10 = value_9.tag
        value_11 = value_10 != 4
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l348_5ae7dcd2e8_3
            value_14 = local_t2p_l349_5e2d6d5316_7
            if value_14.tag != 4:
                raise PortableFault(1, None)
            value_15 = (value_14._payload[0] if type(value_14._payload) is tuple else value_14._payload[0].get())
            value_16 = value_13 != value_15
            value_12 = value_16
        if value_12:
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original main loadFile differs from the bound renderer document", True)
            return value_17
        else:
            pass
        value_18 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
        local_t2p_l350_8dda48208b_18 = value_18
        value_20 = local_t2p_l346_6915abd1f2_1
        if value_20 is None:
            raise PortableFault(1, None)
        value_21 = value_20._value if not value_20._state else value_20.get()
        value_22 = local_t2p_l350_8dda48208b_18
        value_23 = value_21.capacity
        try:
            value_21.cells.append(_Cell(value_22))
            value_24 = len(value_21.cells)
            value_21.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
            if value_21.capacity != value_23:
                value_21.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_25 = local_t2p_l350_8dda48208b_18
        if value_25 is None:
            raise PortableFault(1, None)
        value_26 = value_25._value if not value_25._state else value_25.get()
        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
        return value_27
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34(state, local_t2p_l359_4d42653e51_0, local_t2p_l360_0fb3d2e78f_1, local_t2p_l361_5f6d7b4964_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34"
    if not _by_value:
        local_t2p_l359_4d42653e51_0 = local_t2p_l359_4d42653e51_0._value if not local_t2p_l359_4d42653e51_0._state else local_t2p_l359_4d42653e51_0.get()
        local_t2p_l361_5f6d7b4964_2 = local_t2p_l361_5f6d7b4964_2._value if not local_t2p_l361_5f6d7b4964_2._state else local_t2p_l361_5f6d7b4964_2.get()
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_9e02b7de34 = True
    try:
        value_4 = local_t2p_l359_4d42653e51_0
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        value_6 = local_t2p_l361_5f6d7b4964_2
        if value_6 is None:
            raise PortableFault(1, None)
        value_7 = value_6._value if not value_6._state else value_6.get()
        value_8 = 0.0
        if math.isnan(value_8):
            value_8 = 0
        elif math.isinf(value_8):
            value_8 = ((1 << 64) - 1) if value_8 > 0 else 0
        else:
            value_8 = int(value_8)
        value_9 = int(value_8) & ((1 << 64) - 1)
        if value_9 < 0 or value_9 >= len(value_7.cells):
            raise PortableFault(1, None)
        value_10 = value_7.cells[value_9]
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = value_5.capacity
        try:
            value_5.cells.append(_Cell(value_10))
            value_12 = len(value_5.cells)
            value_5.capacity = value_11 if value_12 <= value_11 else max(value_12, max(1, value_11 * 2))
            if value_5.capacity != value_11:
                value_5.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
        return value_13
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
