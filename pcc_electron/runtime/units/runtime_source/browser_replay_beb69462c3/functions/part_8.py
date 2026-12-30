# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620 = False
def fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620(state, local_t2p_l25029_8ae36bc834_0, local_t2p_l25030_49a28bbdb7_1, local_t2p_l25031_db645a1bac_2, local_t2p_l25032_9b5117d00c_3, local_t2p_l25033_e9a1ba3468_4, local_t2p_l25034_a73feb1411_5, local_t2p_l25035_f50ac3ced1_6, local_t2p_l25036_b9f55cc3f7_7, local_t2p_l25037_4b9cff770c_8, local_t2p_l25038_3e281e537c_9, local_t2p_l25039_29023cd2c5_10, local_t2p_l25040_9b1918cb52_11, local_t2p_l25041_2e6f4b93af_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620"
    global _linked_fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620, unit_0090fdfaaad8, unit_13c958c86578, unit_211ccd2b3946, unit_259b81372571, unit_41a0f735a912, unit_502dee50c8d5, unit_85441b2ce661, unit_8be6cf453c95, unit_edcfcb5b6843
    if not _linked_fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_13c958c86578
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_5 as unit_211ccd2b3946
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_2 as unit_259b81372571
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_1 as unit_502dee50c8d5
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_a as unit_85441b2ce661
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_t2p_rt_browser_replay_ts_mainReplay_1092_28f6eb7620 = True
    with state._heap.frame(state, (local_t2p_l25029_8ae36bc834_0, local_t2p_l25030_49a28bbdb7_1, local_t2p_l25031_db645a1bac_2, local_t2p_l25032_9b5117d00c_3, local_t2p_l25033_e9a1ba3468_4, local_t2p_l25034_a73feb1411_5, local_t2p_l25035_f50ac3ced1_6, local_t2p_l25036_b9f55cc3f7_7, local_t2p_l25037_4b9cff770c_8, local_t2p_l25038_3e281e537c_9, local_t2p_l25039_29023cd2c5_10, local_t2p_l25040_9b1918cb52_11, local_t2p_l25041_2e6f4b93af_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l25042_951ce7422f_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l25042_951ce7422f_14)
                    value_17 = value_16
                local_t2p_l25043_71a1e6a8df_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l25044_8f4a8d0a28_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l25044_8f4a8d0a28_19)
                    value_22 = value_21
                local_t2p_l25045_1e67a1cb60_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_24 = _Vector([], 0)
                        local_t2p_l25046_eb3456a865_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l25046_eb3456a865_24)
                    value_27 = value_26
                local_t2p_l25047_909de83c06_27 = value_27
                _roots.scopes[-1].append(local_t2p_l25047_909de83c06_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_29 = _Vector([], 0)
                        local_t2p_l25048_32880be1f0_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l25048_32880be1f0_29)
                    value_32 = value_31
                local_t2p_l25049_c407a1b1bc_32 = value_32
                _roots.scopes[-1].append(local_t2p_l25049_c407a1b1bc_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_34 = _Vector([], 0)
                        local_t2p_l25050_9a27eeb80a_34 = _roots.bind(_Cell(value_34))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l25050_9a27eeb80a_34)
                    value_37 = value_36
                local_t2p_l25051_c3325fc224_37 = value_37
                _roots.scopes[-1].append(local_t2p_l25051_c3325fc224_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l25037_4b9cff770c_8.get()
                        value_40 = unit_13c958c86578.fn_t2p_rt_node_process_ts_jsNodePlatform_14_d8421e7df6(state)
                        value_41 = local_t2p_l25047_909de83c06_27
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        def value_43(capture0):
                            def invoke(argument1):
                                return unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6(state, capture0, _Cell(argument1))
                            def clone():
                                value_44 = capture0.get()
                                value_45 = _Cell(value_44)
                                return value_43(value_45)
                            return _Function(unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6, invoke, clone, state._function_code(unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6), (state, capture0,))
                        value_46 = _roots.keep(value_43(value_42))
                        value_47 = local_t2p_l25029_8ae36bc834_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _storage._copy_722c8d56560652(value_47, False)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l25049_c407a1b1bc_32
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        def value_52(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_53 = capture0.get()
                                value_54 = _storage._copy_722c8d56560652(value_53, True)
                                value_55 = _Cell(value_54)
                                value_56 = capture1.get()
                                value_57 = _Cell(value_56)
                                return value_52(value_55, value_57)
                            return _Function(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d, invoke, clone, state._function_code(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_e9d219c19d), (state, capture0, capture1,))
                        value_58 = _roots.keep(value_52(value_49, value_51))
                        value_59 = local_t2p_l25047_909de83c06_27
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        def value_61(capture0):
                            def invoke(argument1):
                                return unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb(state, capture0, _Cell(argument1))
                            def clone():
                                value_62 = capture0.get()
                                value_63 = _Cell(value_62)
                                return value_61(value_63)
                            return _Function(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb, invoke, clone, state._function_code(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_145e42eadb), (state, capture0,))
                        value_64 = _roots.keep(value_61(value_60))
                        def value_65():
                            def invoke(argument0):
                                return unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63(state, _Cell(argument0))
                            def clone():
                                return value_65()
                            return _Function(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63, invoke, clone, state._function_code(unit_85441b2ce661.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_adeb485a63), (state, ))
                        value_66 = _roots.keep(value_65())
                        value_67 = local_t2p_l25047_909de83c06_27
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        def value_69(capture0):
                            def invoke(argument1):
                                return unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e(state, capture0, _Cell(argument1))
                            def clone():
                                value_70 = capture0.get()
                                value_71 = _Cell(value_70)
                                return value_69(value_71)
                            return _Function(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e, invoke, clone, state._function_code(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4a6b63bd7e), (state, capture0,))
                        value_72 = _roots.keep(value_69(value_68))
                        value_73 = _roots.keep(unit_edcfcb5b6843.Type_t2p_rt_electron_main_ts_JsMainHost_2792__f9a3f83897(value_39, value_40, value_46, value_58, value_64, value_66, value_72))
                        local_t2p_l25052_b75634beef_73 = _roots.bind(_Cell(value_73))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = _roots.keep(local_t2p_l25052_b75634beef_73)
                    value_76 = value_75
                local_t2p_l25053_373a47d1d0_76 = value_76
                _roots.scopes[-1].append(local_t2p_l25053_373a47d1d0_76)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_78 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_80 = local_t2p_l25029_8ae36bc834_0.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _storage._copy_722c8d56560652(value_80, False)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l25030_49a28bbdb7_1.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l25038_3e281e537c_9.get()
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l25039_29023cd2c5_10.get()
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l25031_db645a1bac_2.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l25032_9b5117d00c_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l25033_e9a1ba3468_4.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l25034_a73feb1411_5.get()
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l25035_f50ac3ced1_6.get()
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l25036_b9f55cc3f7_7.get()
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l25043_71a1e6a8df_17.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l25045_1e67a1cb60_22.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l25047_909de83c06_27
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l25049_c407a1b1bc_32
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l25051_c3325fc224_37
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l25053_373a47d1d0_76
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            def value_113(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                                def invoke(argument12):
                                    return unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                                def clone():
                                    value_114 = capture0.get()
                                    value_115 = _Cell(value_114)
                                    value_116 = capture1.get()
                                    value_117 = _Cell(value_116)
                                    value_118 = capture2.get()
                                    value_119 = _Cell(value_118)
                                    value_120 = capture3.get()
                                    value_121 = _Cell(value_120)
                                    value_122 = capture4.get()
                                    value_123 = _Cell(value_122)
                                    value_124 = capture5.get()
                                    value_125 = _Cell(value_124)
                                    value_126 = capture6.get()
                                    value_127 = _Cell(value_126)
                                    value_128 = capture7.get()
                                    value_129 = _Cell(value_128)
                                    value_130 = capture8.get()
                                    value_131 = _Cell(value_130)
                                    value_132 = capture9.get()
                                    value_133 = _Cell(value_132)
                                    value_134 = capture10.get()
                                    value_135 = _Cell(value_134)
                                    value_136 = capture11.get()
                                    value_137 = _Cell(value_136)
                                    return value_113(value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137)
                                return _Function(unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652, invoke, clone, state._function_code(unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                            value_138 = _roots.keep(value_113(value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112))
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l25043_71a1e6a8df_17.get()
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l25049_c407a1b1bc_32
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l25051_c3325fc224_37
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            def value_146(capture0, capture1, capture2):
                                def invoke():
                                    return unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d(state, capture0, capture1, capture2)
                                def clone():
                                    value_147 = capture0.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = capture1.get()
                                    value_150 = _Cell(value_149)
                                    value_151 = capture2.get()
                                    value_152 = _Cell(value_151)
                                    return value_146(value_148, value_150, value_152)
                                return _Function(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d, invoke, clone, state._function_code(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_5e325ddc5d), (state, capture0, capture1, capture2,))
                            value_153 = _roots.keep(value_146(value_141, value_143, value_145))
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = local_t2p_l25040_9b1918cb52_11.get()
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = local_t2p_l25041_2e6f4b93af_12.get()
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18(state, value_82, value_84, value_86, value_88, value_139, value_154, value_156, value_158)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_79:
                        raise
                except BaseException as value_79:
                    value_78 = value_79
                if not isinstance(value_78, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_78):
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l25054_b53758def8_159 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_161 = local_t2p_l25054_b53758def8_159
                                            value_162 = local_t2p_l25045_1e67a1cb60_22.get()
                                            if value_162 is None:
                                                raise PortableFault(1, None)
                                            value_163 = value_162.get()
                                            value_164 = len(value_163.cells)
                                            value_165 = int(value_164) & ((1 << 64) - 1)
                                            value_166 = float(value_165)
                                            value_167 = value_161 < value_166
                                            value_168 = value_167
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_168:
                                            break
                                        try:
                                            def value_169():
                                                nonlocal local_t2p_l25054_b53758def8_159
                                                with _roots.heap.statement_context:
                                                    value_170 = local_t2p_l25045_1e67a1cb60_22.get()
                                                    _stmt_stack[-1].append(value_170)
                                                    if value_170 is None:
                                                        raise PortableFault(1, None)
                                                    value_171 = value_170.get()
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = local_t2p_l25054_b53758def8_159
                                                    value_173 = value_172
                                                    if math.isnan(value_173):
                                                        value_173 = 0
                                                    elif math.isinf(value_173):
                                                        value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                                                    else:
                                                        value_173 = int(value_173)
                                                    value_174 = int(value_173) & ((1 << 64) - 1)
                                                    if value_174 < 0 or value_174 >= len(value_171.cells):
                                                        raise PortableFault(1, None)
                                                    value_175 = value_171.cells[value_174].get()
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6(state, value_176)
                                            value_169()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_178():
                                                nonlocal local_t2p_l25054_b53758def8_159
                                                try:
                                                    value_179 = local_t2p_l25054_b53758def8_159
                                                    value_180 = value_179 + 1.0
                                                    local_t2p_l25054_b53758def8_159 = value_180
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_178()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l25055_8b04e3424c_180 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_182 = local_t2p_l25055_8b04e3424c_180
                                            value_183 = local_t2p_l25043_71a1e6a8df_17.get()
                                            if value_183 is None:
                                                raise PortableFault(1, None)
                                            value_184 = value_183.get()
                                            value_185 = len(value_184.cells)
                                            value_186 = int(value_185) & ((1 << 64) - 1)
                                            value_187 = float(value_186)
                                            value_188 = value_182 < value_187
                                            value_189 = value_188
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_189:
                                            break
                                        try:
                                            def value_190():
                                                nonlocal local_t2p_l25055_8b04e3424c_180
                                                with _roots.heap.statement_context:
                                                    value_191 = local_t2p_l25043_71a1e6a8df_17.get()
                                                    _stmt_stack[-1].append(value_191)
                                                    if value_191 is None:
                                                        raise PortableFault(1, None)
                                                    value_192 = value_191.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = local_t2p_l25055_8b04e3424c_180
                                                    value_194 = value_193
                                                    if math.isnan(value_194):
                                                        value_194 = 0
                                                    elif math.isinf(value_194):
                                                        value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                                                    else:
                                                        value_194 = int(value_194)
                                                    value_195 = int(value_194) & ((1 << 64) - 1)
                                                    if value_195 < 0 or value_195 >= len(value_192.cells):
                                                        raise PortableFault(1, None)
                                                    value_196 = value_192.cells[value_195].get()
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainRe_005a5e4fc3(state, value_197)
                                            value_190()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_199():
                                                nonlocal local_t2p_l25055_8b04e3424c_180
                                                try:
                                                    value_200 = local_t2p_l25055_8b04e3424c_180
                                                    value_201 = value_200 + 1.0
                                                    local_t2p_l25055_8b04e3424c_180 = value_201
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_199()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except BaseException as value_79:
                        value_78 = value_79
                if value_78 is not None:
                    raise value_78
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_hostScroll_2659_e7eb3950ee = False
def fn_t2p_rt_browser_replay_ts_hostScroll_2659_e7eb3950ee(state, local_t2p_l25152_1a0f400d8e_0, local_t2p_l25153_a305a799c7_1, local_t2p_l25154_18137956a1_2, local_t2p_l25155_11d6bf15e2_3, local_t2p_l25156_018f776097_4):
    "Generated function: fn_t2p_rt_browser_replay_ts_hostScroll_2659_e7eb3950ee"
    global _linked_fn_t2p_rt_browser_replay_ts_hostScroll_2659_e7eb3950ee, unit_0090fdfaaad8, unit_767dd32693a4, unit_8be6cf453c95, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_hostScroll_2659_e7eb3950ee:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_hostScroll_2659_e7eb3950ee = True
    with state._heap.frame(state, (local_t2p_l25152_1a0f400d8e_0, local_t2p_l25153_a305a799c7_1, local_t2p_l25154_18137956a1_2, local_t2p_l25155_11d6bf15e2_3, local_t2p_l25156_018f776097_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("/dev/stdin")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("r")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l25157_2f69324edb_9 = value_9
                _roots.scopes[-1].append(local_t2p_l25157_2f69324edb_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l25157_2f69324edb_9
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13 != ""
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: native scrolling unavailable")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l25158_49bad01e08_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l25158_49bad01e08_17)
                            value_20 = value_19
                        raise _Return(value_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l25157_2f69324edb_9
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        value_23 = (value_22._fields[9].get() if value_22._addressed & (1 << 9) else value_22._fields[9])
                        value_24 = local_t2p_l25157_2f69324edb_9
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_26 = (value_25._fields[10].get() if value_25._addressed & (1 << 10) else value_25._fields[10])
                        value_27 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_23, value_26)
                        local_t2p_l25159_7d34669b99_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l25159_7d34669b99_27)
                    value_30 = value_29
                local_t2p_l25160_90919f7460_30 = value_30
                _roots.scopes[-1].append(local_t2p_l25160_90919f7460_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_34 = local_t2p_l25152_1a0f400d8e_0.get()
                                        local_t2p_l25161_4f8922eeb2_34 = value_34
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_36 = local_t2p_l25161_4f8922eeb2_34
                                    value_37 = value_36 == 0.0
                                    if value_37:
                                        value_38 = "0"
                                    else:
                                        value_39 = local_t2p_l25161_4f8922eeb2_34
                                        value_40 = _roots.keep(_t2p_float_text(value_39, 64, "Decimal"))
                                        value_38 = value_40
                                    value_41 = _roots.keep(value_38)
                                value_42 = "T2_BROWSER_SCROLL " + value_41
                                value_43 = value_42 + " "
                                with _roots.heap.scope_context:
                                    try:
                                        value_44 = local_t2p_l25153_a305a799c7_1.get()
                                        local_t2p_l25162_2ee20d9e89_44 = value_44
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_46 = local_t2p_l25162_2ee20d9e89_44
                                    value_47 = value_46 == 0.0
                                    if value_47:
                                        value_48 = "0"
                                    else:
                                        value_49 = local_t2p_l25162_2ee20d9e89_44
                                        value_50 = _roots.keep(_t2p_float_text(value_49, 64, "Decimal"))
                                        value_48 = value_50
                                    value_51 = _roots.keep(value_48)
                                value_52 = value_43 + value_51
                                value_53 = value_52 + " "
                                with _roots.heap.scope_context:
                                    try:
                                        value_54 = local_t2p_l25154_18137956a1_2.get()
                                        local_t2p_l25163_3a17121f3d_54 = value_54
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_56 = local_t2p_l25163_3a17121f3d_54
                                    value_57 = value_56 == 0.0
                                    if value_57:
                                        value_58 = "0"
                                    else:
                                        value_59 = local_t2p_l25163_3a17121f3d_54
                                        value_60 = _roots.keep(_t2p_float_text(value_59, 64, "Decimal"))
                                        value_58 = value_60
                                    value_61 = _roots.keep(value_58)
                                value_62 = value_53 + value_61
                                value_63 = value_62 + " "
                                with _roots.heap.scope_context:
                                    try:
                                        value_64 = local_t2p_l25155_11d6bf15e2_3.get()
                                        local_t2p_l25164_c4ca05941b_64 = value_64
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_66 = local_t2p_l25164_c4ca05941b_64
                                    value_67 = value_66 == 0.0
                                    if value_67:
                                        value_68 = "0"
                                    else:
                                        value_69 = local_t2p_l25164_c4ca05941b_64
                                        value_70 = _roots.keep(_t2p_float_text(value_69, 64, "Decimal"))
                                        value_68 = value_70
                                    value_71 = _roots.keep(value_68)
                                value_72 = value_63 + value_71
                                value_73 = value_72 + " "
                                with _roots.heap.scope_context:
                                    try:
                                        value_74 = local_t2p_l25156_018f776097_4.get()
                                        local_t2p_l25165_a72cfa3c94_74 = value_74
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_76 = local_t2p_l25165_a72cfa3c94_74
                                    value_77 = value_76 == 0.0
                                    if value_77:
                                        value_78 = "0"
                                    else:
                                        value_79 = local_t2p_l25165_a72cfa3c94_74
                                        value_80 = _roots.keep(_t2p_float_text(value_79, 64, "Decimal"))
                                        value_78 = value_80
                                    value_81 = _roots.keep(value_78)
                                value_82 = value_73 + value_81
                                value_83 = _roots.keep(value_82)
                                sys.stdout.write(" ".join([value_83]) + "\n")
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_84 = local_t2p_l25160_90919f7460_30
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(24.0)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_85, value_86)
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l25166_fbbdcd7c4e_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l25166_fbbdcd7c4e_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l25166_fbbdcd7c4e_87
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = len(value_90.cells)
                                value_92 = int(value_91) & ((1 << 64) - 1)
                                value_93 = float(value_92)
                                value_94 = value_93 != 24.0
                                value_95 = value_94
                                if not value_94:
                                    value_96 = local_t2p_l25166_fbbdcd7c4e_87
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_97, value_98)
                                    value_100 = local_t2p_l25152_1a0f400d8e_0.get()
                                    value_101 = value_99 != value_100
                                    value_95 = value_101
                                value_102 = value_95
                                if not value_95:
                                    value_103 = local_t2p_l25166_fbbdcd7c4e_87
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_104, value_105)
                                    value_107 = local_t2p_l25153_a305a799c7_1.get()
                                    value_108 = value_106 != value_107
                                    value_102 = value_108
                                if value_102:
                                    _stmt_stack.append([])
                                    try:
                                        value_109 = _Cell("t2p: invalid native scroll reply")
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_109)
                                        _stmt_stack[-1].append(value_110)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        def value_111():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_112 = _Vector([], 0)
                                                    local_t2p_l25167_37a890c4f3_112 = _roots.bind(_Cell(value_112))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_114 = _roots.keep(local_t2p_l25167_37a890c4f3_112)
                                                value_115 = value_114
                                            return value_115
                                        value_116 = _roots.keep(value_111())
                                        raise _Return(value_116)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_117 = local_t2p_l25166_fbbdcd7c4e_87
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(8.0)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_118, value_119)
                                        if 64.0 == 0.0:
                                            value_121 = float('nan') if value_120 == 0.0 or math.isnan(value_120) else math.copysign(float('inf'), value_120 * math.copysign(1.0, 64.0))
                                        else:
                                            value_121 = value_120 / 64.0
                                        value_122 = _Cell(value_121)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = local_t2p_l25166_fbbdcd7c4e_87
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell(12.0)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_124, value_125)
                                        if 64.0 == 0.0:
                                            value_127 = float('nan') if value_126 == 0.0 or math.isnan(value_126) else math.copysign(float('inf'), value_126 * math.copysign(1.0, 64.0))
                                        else:
                                            value_127 = value_126 / 64.0
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = local_t2p_l25166_fbbdcd7c4e_87
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(16.0)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_130, value_131)
                                        if 64.0 == 0.0:
                                            value_133 = float('nan') if value_132 == 0.0 or math.isnan(value_132) else math.copysign(float('inf'), value_132 * math.copysign(1.0, 64.0))
                                        else:
                                            value_133 = value_132 / 64.0
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = local_t2p_l25166_fbbdcd7c4e_87
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell(20.0)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_136, value_137)
                                        if 64.0 == 0.0:
                                            value_139 = float('nan') if value_138 == 0.0 or math.isnan(value_138) else math.copysign(float('inf'), value_138 * math.copysign(1.0, 64.0))
                                        else:
                                            value_139 = value_138 / 64.0
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _roots.keep(_Vector([value_122, value_128, value_134, value_140], 4))
                                        local_t2p_l25168_7a9d291829_141 = _roots.bind(_Cell(value_141))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_143 = _roots.keep(local_t2p_l25168_7a9d291829_141)
                                    value_144 = value_143
                                raise _Return(value_144)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_33:
                        raise
                except BaseException as value_33:
                    value_32 = value_33
                if not isinstance(value_32, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_32):
                            _stmt_stack.append([])
                            try:
                                value_145 = local_t2p_l25160_90919f7460_30
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_146)
                                _stmt_stack[-1].append(value_147)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_33:
                        value_32 = value_33
                if value_32 is not None:
                    raise value_32
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_497865c57e = False
def fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_497865c57e(state, local_t2p_l25209_36db110fc9_0, local_t2p_l25210_f2a4822d6a_1, local_t2p_l25211_a1f42ac190_2, local_t2p_l25212_089d5131fa_3, local_t2p_l25213_51fda385e9_4, local_t2p_l25214_8473b43a18_5):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_497865c57e"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_497865c57e, unit_0090fdfaaad8, unit_767dd32693a4, unit_8971d3305883, unit_8be6cf453c95, unit_978244ecfe9e, unit_a5245738e9c6, unit_b534c5afe96c, unit_caa59d59ce3c
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_497865c57e:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_6 as unit_8971d3305883
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_497865c57e = True
    with state._heap.frame(state, (local_t2p_l25209_36db110fc9_0, local_t2p_l25210_f2a4822d6a_1, local_t2p_l25211_a1f42ac190_2, local_t2p_l25212_089d5131fa_3, local_t2p_l25213_51fda385e9_4, local_t2p_l25214_8473b43a18_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l25209_36db110fc9_0.get()
                value_8 = local_t2p_l25210_f2a4822d6a_1.get()
                value_9 = value_7 == value_8
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = _Cell("t2p: distinct desktop pipes required")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_10)
                        _stmt_stack[-1].append(value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l25209_36db110fc9_0.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7(state, value_13)
                local_t2p_l25215_cf4f3dde21_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l25210_f2a4822d6a_1.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7(state, value_17)
                local_t2p_l25216_4cb59ffe56_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_20 = local_t2p_l25213_51fda385e9_4.get()
                        value_21 = value_20.encode('utf-16-le')
                        def value_22(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_23 = value_22(value_21)
                        local_t2p_l25217_2a7ad4cdd7_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l25217_2a7ad4cdd7_23)
                    value_26 = value_25
                local_t2p_l25218_3535be982b_26 = value_26
                _roots.scopes[-1].append(local_t2p_l25218_3535be982b_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_28 = local_t2p_l25214_8473b43a18_5.get()
                        value_29 = value_28.encode('utf-16-le')
                        def value_30(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_31 = value_30(value_29)
                        local_t2p_l25219_a4f6c48fb7_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l25219_a4f6c48fb7_31)
                    value_34 = value_33
                local_t2p_l25220_d0a537f098_34 = value_34
                _roots.scopes[-1].append(local_t2p_l25220_d0a537f098_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_36 = _Vector([], 0)
                        local_t2p_l25221_7a199e3d0c_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l25221_7a199e3d0c_36)
                    value_39 = value_38
                local_t2p_l25222_a3487ef0e1_39 = value_39
                _roots.scopes[-1].append(local_t2p_l25222_a3487ef0e1_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l25218_3535be982b_26
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                _stmt_stack[-1].append(value_42)
                value_43 = len(value_42.cells)
                value_44 = int(value_43) & ((1 << 64) - 1)
                value_45 = float(value_44)
                value_46 = value_45 > 2048.0
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l25220_d0a537f098_34
                    if value_48 is None:
                        raise PortableFault(1, None)
                    value_49 = value_48.get()
                    _stmt_stack[-1].append(value_49)
                    value_50 = len(value_49.cells)
                    value_51 = int(value_50) & ((1 << 64) - 1)
                    value_52 = float(value_51)
                    value_53 = value_52 > 4194304.0
                    value_47 = value_53
                if value_47:
                    _stmt_stack.append([])
                    try:
                        value_54 = _Cell("t2p: desktop request exceeds size limit")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_54)
                        _stmt_stack[-1].append(value_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l25222_a3487ef0e1_39
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l25211_a1f42ac190_2.get()
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_8971d3305883.fn_t2p_rt_browser_replay_ts_pushWord_30916__8cc95835d3(state, value_57, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l25222_a3487ef0e1_39
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l25212_089d5131fa_3.get()
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_8971d3305883.fn_t2p_rt_browser_replay_ts_pushWord_30916__8cc95835d3(state, value_62, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l25222_a3487ef0e1_39
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l25218_3535be982b_26
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_8971d3305883.fn_t2p_rt_browser_replay_ts_pushWord_30916__8cc95835d3(state, value_67, value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l25222_a3487ef0e1_39
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l25220_d0a537f098_34
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = len(value_78.cells)
                value_80 = int(value_79) & ((1 << 64) - 1)
                value_81 = float(value_80)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_8971d3305883.fn_t2p_rt_browser_replay_ts_pushWord_30916__8cc95835d3(state, value_76, value_82)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_84 = local_t2p_l25222_a3487ef0e1_39
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l25218_3535be982b_26
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_pushUnits_31049_b42345a512(state, value_85, value_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l25222_a3487ef0e1_39
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l25220_d0a537f098_34
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_pushUnits_31049_b42345a512(state, value_90, value_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = local_t2p_l25216_4cb59ffe56_18
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(0.0)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("w")
                _stmt_stack[-1].append(value_97)
                value_98 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_95, value_96, value_97)
                _stmt_stack[-1].append(value_98)
                local_t2p_l25223_308051a3ad_98 = value_98
                _roots.scopes[-1].append(local_t2p_l25223_308051a3ad_98)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_100 = local_t2p_l25223_308051a3ad_98
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                _stmt_stack[-1].append(value_101)
                value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                value_103 = value_102 != ""
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = _Cell("t2p: desktop request pipe unavailable")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_104)
                        _stmt_stack[-1].append(value_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_106 = local_t2p_l25223_308051a3ad_98
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        value_108 = (value_107._fields[9].get() if value_107._addressed & (1 << 9) else value_107._fields[9])
                        value_109 = local_t2p_l25223_308051a3ad_98
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.get()
                        value_111 = (value_110._fields[10].get() if value_110._addressed & (1 << 10) else value_110._fields[10])
                        value_112 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_108, value_111)
                        local_t2p_l25224_d0fc78adac_112 = _roots.bind(_Cell(value_112))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_114 = _roots.keep(local_t2p_l25224_d0fc78adac_112)
                    value_115 = value_114
                local_t2p_l25225_547761c0f8_115 = value_115
                _roots.scopes[-1].append(local_t2p_l25225_547761c0f8_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_117 = None
                try:
                    try:
                        try:
                            local_t2p_l25226_313515132e_118 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_120 = local_t2p_l25226_313515132e_118
                                    value_121 = local_t2p_l25222_a3487ef0e1_39
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = len(value_122.cells)
                                    value_124 = int(value_123) & ((1 << 64) - 1)
                                    value_125 = float(value_124)
                                    value_126 = value_120 < value_125
                                    value_127 = value_126
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_127:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_128 = local_t2p_l25225_547761c0f8_115
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = local_t2p_l25222_a3487ef0e1_39
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = local_t2p_l25226_313515132e_118
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = local_t2p_l25222_a3487ef0e1_39
                                            if value_134 is None:
                                                raise PortableFault(1, None)
                                            value_135 = value_134.get()
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = len(value_135.cells)
                                            value_137 = int(value_136) & ((1 << 64) - 1)
                                            value_138 = float(value_137)
                                            value_139 = local_t2p_l25226_313515132e_118
                                            value_140 = value_138 - value_139
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_61929cc2ea(state, value_129, value_131, value_133, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            local_t2p_l25227_35e7417084_142 = value_142
                                            _roots.scopes[-1].append(local_t2p_l25227_35e7417084_142)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_144 = local_t2p_l25227_35e7417084_142
                                            if value_144 is None:
                                                raise PortableFault(1, None)
                                            value_145 = value_144.get()
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = (value_145._fields[1].get() if value_145._addressed & (1 << 1) else value_145._fields[1])
                                            value_147 = value_146 != ""
                                            value_148 = value_147
                                            if not value_147:
                                                value_149 = local_t2p_l25227_35e7417084_142
                                                if value_149 is None:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149.get()
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = (value_150._fields[3].get() if value_150._addressed & (1 << 3) else value_150._fields[3])
                                                value_152 = value_151 <= 0.0
                                                value_148 = value_152
                                            value_153 = value_148
                                            if not value_148:
                                                value_154 = local_t2p_l25227_35e7417084_142
                                                if value_154 is None:
                                                    raise PortableFault(1, None)
                                                value_155 = value_154.get()
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = (value_155._fields[3].get() if value_155._addressed & (1 << 3) else value_155._fields[3])
                                                value_157 = local_t2p_l25222_a3487ef0e1_39
                                                if value_157 is None:
                                                    raise PortableFault(1, None)
                                                value_158 = value_157.get()
                                                _stmt_stack[-1].append(value_158)
                                                value_159 = len(value_158.cells)
                                                value_160 = int(value_159) & ((1 << 64) - 1)
                                                value_161 = float(value_160)
                                                value_162 = local_t2p_l25226_313515132e_118
                                                value_163 = value_161 - value_162
                                                value_164 = value_156 > value_163
                                                value_153 = value_164
                                            if value_153:
                                                def value_165():
                                                    nonlocal local_t2p_l25215_cf4f3dde21_14, local_t2p_l25216_4cb59ffe56_18, local_t2p_l25226_313515132e_118
                                                    with _roots.heap.statement_context:
                                                        value_166 = _Cell("t2p: desktop request transmission failed")
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                value_165()
                                            else:
                                                pass
                                        try:
                                            value_168 = local_t2p_l25226_313515132e_118
                                            value_169 = local_t2p_l25227_35e7417084_142
                                            if value_169 is None:
                                                raise PortableFault(1, None)
                                            value_170 = value_169.get()
                                            value_171 = (value_170._fields[3].get() if value_170._addressed & (1 << 3) else value_170._fields[3])
                                            value_172 = value_168 + value_171
                                            local_t2p_l25226_313515132e_118 = value_172
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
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
                    except _Thrown as value_118:
                        raise
                except BaseException as value_118:
                    value_117 = value_118
                if not isinstance(value_117, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_117):
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l25225_547761c0f8_115
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_174)
                                _stmt_stack[-1].append(value_175)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_118:
                        value_117 = value_118
                if value_117 is not None:
                    raise value_117
            _stmt_stack.append([])
            try:
                value_176 = local_t2p_l25215_cf4f3dde21_14
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(0.0)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("r")
                _stmt_stack[-1].append(value_179)
                value_180 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_177, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                local_t2p_l25228_eb3acde4c4_180 = value_180
                _roots.scopes[-1].append(local_t2p_l25228_eb3acde4c4_180)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_182 = local_t2p_l25228_eb3acde4c4_180
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182.get()
                _stmt_stack[-1].append(value_183)
                value_184 = (value_183._fields[1].get() if value_183._addressed & (1 << 1) else value_183._fields[1])
                value_185 = value_184 != ""
                if value_185:
                    _stmt_stack.append([])
                    try:
                        value_186 = _Cell("t2p: desktop reply pipe unavailable")
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_186)
                        _stmt_stack[-1].append(value_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_188 = local_t2p_l25228_eb3acde4c4_180
                        if value_188 is None:
                            raise PortableFault(1, None)
                        value_189 = value_188.get()
                        value_190 = (value_189._fields[9].get() if value_189._addressed & (1 << 9) else value_189._fields[9])
                        value_191 = local_t2p_l25228_eb3acde4c4_180
                        if value_191 is None:
                            raise PortableFault(1, None)
                        value_192 = value_191.get()
                        value_193 = (value_192._fields[10].get() if value_192._addressed & (1 << 10) else value_192._fields[10])
                        value_194 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_190, value_193)
                        local_t2p_l25229_ff43ec6826_194 = _roots.bind(_Cell(value_194))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_196 = _roots.keep(local_t2p_l25229_ff43ec6826_194)
                    value_197 = value_196
                local_t2p_l25230_719735c68b_197 = value_197
                _roots.scopes[-1].append(local_t2p_l25230_719735c68b_197)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_199 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_201 = local_t2p_l25230_719735c68b_197
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(8.0)
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_202, value_203)
                                _stmt_stack[-1].append(value_204)
                                local_t2p_l25231_c07f8597c2_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l25231_c07f8597c2_204)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_206 = local_t2p_l25231_c07f8597c2_204
                                if value_206 is None:
                                    raise PortableFault(1, None)
                                value_207 = value_206.get()
                                _stmt_stack[-1].append(value_207)
                                value_208 = len(value_207.cells)
                                value_209 = int(value_208) & ((1 << 64) - 1)
                                value_210 = float(value_209)
                                value_211 = value_210 != 8.0
                                if value_211:
                                    _stmt_stack.append([])
                                    try:
                                        value_212 = _Cell("t2p: desktop reply is missing")
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_212)
                                        _stmt_stack[-1].append(value_213)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_214 = local_t2p_l25231_c07f8597c2_204
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell(0.0)
                                _stmt_stack[-1].append(value_216)
                                value_217 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_215, value_216)
                                local_t2p_l25232_680a10f3e9_217 = value_217
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_219 = local_t2p_l25231_c07f8597c2_204
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = _Cell(4.0)
                                _stmt_stack[-1].append(value_221)
                                value_222 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_220, value_221)
                                local_t2p_l25233_bff6e4402a_222 = value_222
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_224 = local_t2p_l25233_bff6e4402a_222
                                value_225 = value_224 > 4194304.0
                                if value_225:
                                    _stmt_stack.append([])
                                    try:
                                        value_226 = _Cell("t2p: desktop reply exceeds size limit")
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_226)
                                        _stmt_stack[-1].append(value_227)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_228 = local_t2p_l25230_719735c68b_197
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l25233_bff6e4402a_222
                                value_231 = 2.0 * value_230
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_229, value_232)
                                _stmt_stack[-1].append(value_233)
                                local_t2p_l25234_67f590bf3a_233 = _roots.bind(_Cell(value_233))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_235 = _Vector([], 0)
                                        local_t2p_l25235_9d8b0e9d89_235 = _roots.bind(_Cell(value_235))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_237 = _roots.keep(local_t2p_l25235_9d8b0e9d89_235)
                                    value_238 = value_237
                                local_t2p_l25236_33e8295dc8_238 = _roots.bind(_Cell(value_238))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_240 = local_t2p_l25234_67f590bf3a_233.get()
                                _stmt_stack[-1].append(value_240)
                                if value_240 is None:
                                    raise PortableFault(1, None)
                                value_241 = value_240.get()
                                _stmt_stack[-1].append(value_241)
                                value_242 = len(value_241.cells)
                                value_243 = int(value_242) & ((1 << 64) - 1)
                                value_244 = float(value_243)
                                value_245 = local_t2p_l25233_bff6e4402a_222
                                value_246 = 2.0 * value_245
                                value_247 = value_244 != value_246
                                if value_247:
                                    _stmt_stack.append([])
                                    try:
                                        value_248 = _Cell("t2p: desktop reply is incomplete")
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_248)
                                        _stmt_stack[-1].append(value_249)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l25237_b59ef6c5d2_249 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_251 = local_t2p_l25237_b59ef6c5d2_249
                                            value_252 = local_t2p_l25234_67f590bf3a_233.get()
                                            if value_252 is None:
                                                raise PortableFault(1, None)
                                            value_253 = value_252.get()
                                            value_254 = len(value_253.cells)
                                            value_255 = int(value_254) & ((1 << 64) - 1)
                                            value_256 = float(value_255)
                                            value_257 = value_251 < value_256
                                            value_258 = value_257
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_258:
                                            break
                                        try:
                                            def value_259():
                                                nonlocal local_t2p_l25215_cf4f3dde21_14, local_t2p_l25216_4cb59ffe56_18, local_t2p_l25232_680a10f3e9_217, local_t2p_l25233_bff6e4402a_222, local_t2p_l25237_b59ef6c5d2_249
                                                with _roots.heap.statement_context:
                                                    value_260 = local_t2p_l25236_33e8295dc8_238.get()
                                                    _stmt_stack[-1].append(value_260)
                                                    if value_260 is None:
                                                        raise PortableFault(1, None)
                                                    value_261 = value_260.get()
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = local_t2p_l25234_67f590bf3a_233.get()
                                                    _stmt_stack[-1].append(value_262)
                                                    if value_262 is None:
                                                        raise PortableFault(1, None)
                                                    value_263 = value_262.get()
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = local_t2p_l25237_b59ef6c5d2_249
                                                    value_265 = value_264
                                                    if math.isnan(value_265):
                                                        value_265 = 0
                                                    elif math.isinf(value_265):
                                                        value_265 = ((1 << 64) - 1) if value_265 > 0 else 0
                                                    else:
                                                        value_265 = int(value_265)
                                                    value_266 = int(value_265) & ((1 << 64) - 1)
                                                    if value_266 < 0 or value_266 >= len(value_263.cells):
                                                        raise PortableFault(1, None)
                                                    value_267 = value_263.cells[value_266].get()
                                                    value_268 = local_t2p_l25234_67f590bf3a_233.get()
                                                    _stmt_stack[-1].append(value_268)
                                                    if value_268 is None:
                                                        raise PortableFault(1, None)
                                                    value_269 = value_268.get()
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = local_t2p_l25237_b59ef6c5d2_249
                                                    value_271 = value_270 + 1.0
                                                    value_272 = value_271
                                                    if math.isnan(value_272):
                                                        value_272 = 0
                                                    elif math.isinf(value_272):
                                                        value_272 = ((1 << 64) - 1) if value_272 > 0 else 0
                                                    else:
                                                        value_272 = int(value_272)
                                                    value_273 = int(value_272) & ((1 << 64) - 1)
                                                    if value_273 < 0 or value_273 >= len(value_269.cells):
                                                        raise PortableFault(1, None)
                                                    value_274 = value_269.cells[value_273].get()
                                                    value_275 = 256.0 * value_274
                                                    value_276 = value_267 + value_275
                                                    value_277 = value_261.capacity
                                                    try:
                                                        value_261.cells.append(_Cell(value_276))
                                                        value_278 = len(value_261.cells)
                                                        value_261.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                                                        if value_261.capacity != value_277:
                                                            value_261.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_259()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_279():
                                                nonlocal local_t2p_l25215_cf4f3dde21_14, local_t2p_l25216_4cb59ffe56_18, local_t2p_l25232_680a10f3e9_217, local_t2p_l25233_bff6e4402a_222, local_t2p_l25237_b59ef6c5d2_249
                                                try:
                                                    value_280 = local_t2p_l25237_b59ef6c5d2_249
                                                    value_281 = value_280 + 2.0
                                                    local_t2p_l25237_b59ef6c5d2_249 = value_281
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_279()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_282 = local_t2p_l25232_680a10f3e9_217
                                        value_283 = local_t2p_l25236_33e8295dc8_238.get()
                                        _stmt_stack[-1].append(value_283)
                                        if value_283 is None:
                                            raise PortableFault(1, None)
                                        value_284 = value_283.get()
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = 0.0
                                        if math.isnan(value_285):
                                            value_285 = 0
                                        elif math.isinf(value_285):
                                            value_285 = ((1 << 64) - 1) if value_285 > 0 else 0
                                        else:
                                            value_285 = int(value_285)
                                        value_286 = int(value_285) & ((1 << 64) - 1)
                                        value_287 = local_t2p_l25236_33e8295dc8_238.get()
                                        _stmt_stack[-1].append(value_287)
                                        if value_287 is None:
                                            raise PortableFault(1, None)
                                        value_288 = value_287.get()
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = len(value_288.cells)
                                        value_290 = int(value_289) & ((1 << 64) - 1)
                                        value_291 = float(value_290)
                                        value_292 = value_291
                                        if math.isnan(value_292):
                                            value_292 = 0
                                        elif math.isinf(value_292):
                                            value_292 = ((1 << 64) - 1) if value_292 > 0 else 0
                                        else:
                                            value_292 = int(value_292)
                                        value_293 = int(value_292) & ((1 << 64) - 1)
                                        if value_286 < 0 or value_293 < value_286 or value_293 > len(value_284.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_294 = _roots.keep(bytearray())
                                        for value_295 in range(value_286, value_293):
                                            value_296 = _roots.keep(value_284.cells[value_295].get())
                                            if not (0 <= value_296 <= 65535) or int(value_296) != value_296:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_297 = int(value_296)
                                            value_294.append(value_297 & 255)
                                            value_294.append(value_297 >> 8)
                                        try:
                                            value_298 = value_294.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_299 = _roots.keep(unit_b534c5afe96c.Type_t2p_rt_browser_program_ts_JsDesktopReply_5006b4c6aa(value_282, value_298))
                                        local_t2p_l25238_16fcc386d9_299 = _roots.bind(_Cell(value_299))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_301 = _roots.keep(local_t2p_l25238_16fcc386d9_299)
                                    value_302 = value_301
                                raise _Return(value_302)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_200:
                        raise
                except BaseException as value_200:
                    value_199 = value_200
                if not isinstance(value_199, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_199):
                            _stmt_stack.append([])
                            try:
                                value_303 = local_t2p_l25230_719735c68b_197
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                value_305 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_304)
                                _stmt_stack[-1].append(value_305)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_200:
                        value_199 = value_200
                if value_199 is not None:
                    raise value_199
            _stmt_stack.append([])
            try:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
