# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_5ebee499e0 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_5ebee499e0(state, local_t2p_l25184_e6bc6e8d23_0, local_t2p_l25185_cf7b3ec4c0_1, local_t2p_l25186_ffa9f689d8_2, local_t2p_l25187_e2e6d17ef0_3):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_5ebee499e0"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_5ebee499e0, unit_259b81372571, unit_a5245738e9c6, unit_e5f333c942a7
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_5ebee499e0:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_2 as unit_259b81372571
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_5ebee499e0 = True
    with state._heap.frame(state, (local_t2p_l25184_e6bc6e8d23_0, local_t2p_l25185_cf7b3ec4c0_1, local_t2p_l25186_ffa9f689d8_2, local_t2p_l25187_e2e6d17ef0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l25184_e6bc6e8d23_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                local_t2p_l25188_2e1de61f28_9 = value_9
                _roots.scopes[-1].append(local_t2p_l25188_2e1de61f28_9)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l25189_9102e2a1c9_10 = _roots.bind(_Cell(0.0))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = -(1.0)
                local_t2p_l25190_a7e759ae93_12 = _roots.bind(_Cell(value_12))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l25191_d6993f5a9a_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l25191_d6993f5a9a_14)
                    value_17 = value_16
                local_t2p_l25192_e946531283_17 = _roots.bind(_Cell(value_17))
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
                        local_t2p_l25193_1bc23ef834_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l25193_1bc23ef834_19)
                    value_22 = value_21
                local_t2p_l25194_5559c9c352_22 = _roots.bind(_Cell(value_22))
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
                value_24 = local_t2p_l25185_cf7b3ec4c0_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l25188_2e1de61f28_9
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _roots.keep(local_t2p_l25189_9102e2a1c9_10)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _roots.keep(local_t2p_l25190_a7e759ae93_12)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _roots.keep(local_t2p_l25192_e946531283_17)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _roots.keep(local_t2p_l25194_5559c9c352_22)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                def value_36(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke():
                        return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_90d0f35122(state, capture0, capture1, capture2, capture3, capture4, capture5)
                    def clone():
                        value_37 = capture0.get()
                        value_38 = value_37.clone() if value_37 is not None else None
                        value_39 = _Cell(value_38)
                        value_40 = capture1.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture2.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture3.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture4.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture5.get()
                        value_49 = _Cell(value_48)
                        return value_36(value_39, value_41, value_43, value_45, value_47, value_49)
                    return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_90d0f35122, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_90d0f35122), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_50 = _roots.keep(value_36(value_25, value_27, value_29, value_31, value_33, value_35))
                local_t2p_l25195_8317d6af16_50 = value_50
                _roots.scopes[-1].append(local_t2p_l25195_8317d6af16_50)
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
                value_52 = None
                try:
                    value_54 = local_t2p_l25184_e6bc6e8d23_0.get()
                    _stmt_stack[-1].append(value_54)
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    _stmt_stack[-1].append(value_55)
                    value_56 = (value_55._fields[15].get() if value_55._addressed & (1 << 15) else value_55._fields[15])
                    _stmt_stack[-1].append(value_56)
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _stmt_stack[-1].append(value_57)
                    value_53 = value_57
                except PortableFault as value_58:
                    value_52 = value_58
                    value_53 = None
                value_59 = local_t2p_l25184_e6bc6e8d23_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l25188_2e1de61f28_9
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _roots.keep(local_t2p_l25189_9102e2a1c9_10)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _roots.keep(local_t2p_l25190_a7e759ae93_12)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _roots.keep(local_t2p_l25192_e946531283_17)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _roots.keep(local_t2p_l25194_5559c9c352_22)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l25195_8317d6af16_50
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke(argument7, argument8, argument9, argument10):
                        return unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture2.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture3.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture4.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture5.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture6.get()
                        value_87 = value_86.clone() if value_86 is not None else None
                        value_88 = _Cell(value_87)
                        return value_73(value_75, value_77, value_79, value_81, value_83, value_85, value_88)
                    return _Function(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26, invoke, clone, state._function_code(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_2bec676e26), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_89 = _roots.keep(value_73(value_60, value_62, value_64, value_66, value_68, value_70, value_72))
                if value_52 is not None:
                    raise value_52
                value_53._cell(3).value = value_89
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
                value_90 = None
                try:
                    value_92 = local_t2p_l25184_e6bc6e8d23_0.get()
                    _stmt_stack[-1].append(value_92)
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92.get()
                    _stmt_stack[-1].append(value_93)
                    value_94 = (value_93._fields[15].get() if value_93._addressed & (1 << 15) else value_93._fields[15])
                    _stmt_stack[-1].append(value_94)
                    if value_94 is None:
                        raise PortableFault(1, None)
                    value_95 = value_94.get()
                    _stmt_stack[-1].append(value_95)
                    value_91 = value_95
                except PortableFault as value_96:
                    value_90 = value_96
                    value_91 = None
                value_97 = local_t2p_l25184_e6bc6e8d23_0.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l25187_e2e6d17ef0_3.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l25188_2e1de61f28_9
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _roots.keep(local_t2p_l25189_9102e2a1c9_10)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _roots.keep(local_t2p_l25190_a7e759ae93_12)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l25195_8317d6af16_50
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                def value_109(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6, argument7, argument8):
                        return unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_110 = capture0.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture1.get()
                        value_113 = value_112.clone() if value_112 is not None else None
                        value_114 = _Cell(value_113)
                        value_115 = capture2.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture3.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture4.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture5.get()
                        value_122 = value_121.clone() if value_121 is not None else None
                        value_123 = _Cell(value_122)
                        return value_109(value_111, value_114, value_116, value_118, value_120, value_123)
                    return _Function(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1, invoke, clone, state._function_code(unit_259b81372571.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b8dc108ae1), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_124 = _roots.keep(value_109(value_98, value_100, value_102, value_104, value_106, value_108))
                if value_90 is not None:
                    raise value_90
                value_91._cell(2).value = value_124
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
                value_125 = None
                try:
                    value_127 = local_t2p_l25184_e6bc6e8d23_0.get()
                    _stmt_stack[-1].append(value_127)
                    if value_127 is None:
                        raise PortableFault(1, None)
                    value_128 = value_127.get()
                    _stmt_stack[-1].append(value_128)
                    value_129 = (value_128._fields[15].get() if value_128._addressed & (1 << 15) else value_128._fields[15])
                    _stmt_stack[-1].append(value_129)
                    if value_129 is None:
                        raise PortableFault(1, None)
                    value_130 = value_129.get()
                    _stmt_stack[-1].append(value_130)
                    value_126 = value_130
                except PortableFault as value_131:
                    value_125 = value_131
                    value_126 = None
                value_132 = local_t2p_l25184_e6bc6e8d23_0.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l25186_ffa9f689d8_2.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l25188_2e1de61f28_9
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _roots.keep(local_t2p_l25189_9102e2a1c9_10)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _roots.keep(local_t2p_l25190_a7e759ae93_12)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _roots.keep(local_t2p_l25192_e946531283_17)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _roots.keep(local_t2p_l25194_5559c9c352_22)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = local_t2p_l25195_8317d6af16_50
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                def value_148(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_149 = capture0.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture1.get()
                        value_152 = value_151.clone() if value_151 is not None else None
                        value_153 = _Cell(value_152)
                        value_154 = capture2.get()
                        value_155 = _Cell(value_154)
                        value_156 = capture3.get()
                        value_157 = _Cell(value_156)
                        value_158 = capture4.get()
                        value_159 = _Cell(value_158)
                        value_160 = capture5.get()
                        value_161 = _Cell(value_160)
                        value_162 = capture6.get()
                        value_163 = _Cell(value_162)
                        value_164 = capture7.get()
                        value_165 = value_164.clone() if value_164 is not None else None
                        value_166 = _Cell(value_165)
                        return value_148(value_150, value_153, value_155, value_157, value_159, value_161, value_163, value_166)
                    return _Function(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5, invoke, clone, state._function_code(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_167 = _roots.keep(value_148(value_133, value_135, value_137, value_139, value_141, value_143, value_145, value_147))
                if value_125 is not None:
                    raise value_125
                value_126._cell(1).value = value_167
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
            try:
                value_168 = local_t2p_l25195_8317d6af16_50
                _roots.operands[0].append(value_168)
                return value_168
            finally:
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

def fn_t2p_rt_browser_replay_ts_pushWord_30916__8cc95835d3(state, local_t2p_l25201_b5688e44f7_0, local_t2p_l25202_24878d8dfb_1) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_pushWord_30916__8cc95835d3"
    with state._heap.frame(state, (local_t2p_l25201_b5688e44f7_0, local_t2p_l25202_24878d8dfb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l25202_24878d8dfb_1.get()
                local_t2p_l25203_2037586d7f_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l25204_3e10a574cb_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l25204_3e10a574cb_4
                            value_7 = value_6 < 4.0
                            value_8 = value_7
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_8:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_9 = local_t2p_l25201_b5688e44f7_0.get()
                                _stmt_stack[-1].append(value_9)
                                if value_9 is None:
                                    raise PortableFault(1, None)
                                value_10 = value_9.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = local_t2p_l25203_2037586d7f_3
                                if 256.0 == 0.0:
                                    value_12 = float('nan')
                                else:
                                    try:
                                        value_12 = math.fmod(value_11, 256.0)
                                    except ValueError:
                                        value_12 = float('nan')
                                value_13 = value_10.capacity
                                try:
                                    value_10.cells.append(_Cell(value_12))
                                    value_14 = len(value_10.cells)
                                    value_10.capacity = value_13 if value_14 <= value_13 else max(value_14, max(1, value_13 * 2))
                                    if value_10.capacity != value_13:
                                        value_10.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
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
                            try:
                                value_15 = local_t2p_l25203_2037586d7f_3
                                value_16 = local_t2p_l25203_2037586d7f_3
                                if 256.0 == 0.0:
                                    value_17 = float('nan')
                                else:
                                    try:
                                        value_17 = math.fmod(value_16, 256.0)
                                    except ValueError:
                                        value_17 = float('nan')
                                value_18 = value_15 - value_17
                                if 256.0 == 0.0:
                                    value_19 = float('nan') if value_18 == 0.0 or math.isnan(value_18) else math.copysign(float('inf'), value_18 * math.copysign(1.0, 256.0))
                                else:
                                    value_19 = value_18 / 256.0
                                local_t2p_l25203_2037586d7f_3 = value_19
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
                            try:
                                value_20 = local_t2p_l25204_3e10a574cb_4
                                value_21 = value_20 + 1.0
                                local_t2p_l25204_3e10a574cb_4 = value_21
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_95c3c7f504(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_95c3c7f504"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_afa29a5a9c(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_afa29a5a9c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
