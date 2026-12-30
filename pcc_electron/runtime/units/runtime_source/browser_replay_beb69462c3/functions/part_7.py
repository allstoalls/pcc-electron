# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_4e02469e7d = False
def fn_t2p_rt_browser_replay_ts_jsBrowserWindow_4e02469e7d(state, local_t2p_l25083_6df443b5ac_0, local_t2p_l25084_9a0a316763_1, local_t2p_l25085_bb76938853_2, local_t2p_l25086_d5d14ec8e0_3) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserWindow_4e02469e7d"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_4e02469e7d, unit_0090fdfaaad8, unit_5194114b9483, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_4e02469e7d:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserWindow_4e02469e7d = True
    with state._heap.frame(state, (local_t2p_l25083_6df443b5ac_0, local_t2p_l25084_9a0a316763_1, local_t2p_l25085_bb76938853_2, local_t2p_l25086_d5d14ec8e0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l25085_bb76938853_2.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = value_9 != 16.0
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l25085_bb76938853_2.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(0.0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_13, value_14)
                    value_16 = local_t2p_l25084_9a0a316763_1.get()
                    value_17 = value_15 != value_16
                    value_11 = value_17
                value_18 = value_11
                if not value_11:
                    value_19 = local_t2p_l25085_bb76938853_2.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(12.0)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_20, value_21)
                    value_23 = local_t2p_l25086_d5d14ec8e0_3.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = len(value_24.cells)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = float(value_26)
                    value_28 = value_22 != value_27
                    value_18 = value_28
                value_29 = value_18
                if not value_18:
                    value_30 = local_t2p_l25086_d5d14ec8e0_3.get()
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = float(value_33)
                    value_35 = value_34 > 8192.0
                    value_29 = value_35
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_36 = _Cell("t2p: invalid native event record")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_36)
                        _stmt_stack[-1].append(value_37)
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
                        return False
                    finally:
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
                value_38 = local_t2p_l25085_bb76938853_2.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(4.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_39, value_40)
                local_t2p_l25087_b8d642358d_41 = value_41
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
                value_43 = local_t2p_l25085_bb76938853_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(8.0)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_44, value_45)
                local_t2p_l25088_08061dd769_46 = value_46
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
                value_48 = local_t2p_l25087_b8d642358d_41
                value_49 = value_48 > 8.0
                value_50 = value_49
                if not value_49:
                    value_51 = local_t2p_l25087_b8d642358d_41
                    value_52 = value_51 == 1.0
                    if value_52:
                        value_54 = local_t2p_l25086_d5d14ec8e0_3.get()
                        _stmt_stack[-1].append(value_54)
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = len(value_55.cells)
                        value_57 = int(value_56) & ((1 << 64) - 1)
                        value_58 = float(value_57)
                        value_59 = value_58 != 28.0
                        value_53 = value_59
                    else:
                        value_60 = local_t2p_l25087_b8d642358d_41
                        value_61 = value_60 == 2.0
                        if value_61:
                            value_63 = local_t2p_l25086_d5d14ec8e0_3.get()
                            _stmt_stack[-1].append(value_63)
                            if value_63 is None:
                                raise PortableFault(1, None)
                            value_64 = value_63.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = len(value_64.cells)
                            value_66 = int(value_65) & ((1 << 64) - 1)
                            value_67 = float(value_66)
                            value_68 = value_67 == 0.0
                            value_69 = value_68
                            if not value_68:
                                value_70 = local_t2p_l25086_d5d14ec8e0_3.get()
                                _stmt_stack[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = len(value_71.cells)
                                value_73 = int(value_72) & ((1 << 64) - 1)
                                value_74 = float(value_73)
                                if 2.0 == 0.0:
                                    value_75 = float('nan')
                                else:
                                    try:
                                        value_75 = math.fmod(value_74, 2.0)
                                    except ValueError:
                                        value_75 = float('nan')
                                value_76 = value_75 != 0.0
                                value_69 = value_76
                            value_62 = value_69
                        else:
                            value_77 = local_t2p_l25086_d5d14ec8e0_3.get()
                            _stmt_stack[-1].append(value_77)
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = len(value_78.cells)
                            value_80 = int(value_79) & ((1 << 64) - 1)
                            value_81 = float(value_80)
                            value_82 = value_81 != 0.0
                            value_62 = value_82
                        value_53 = value_62
                    value_50 = value_53
                value_83 = value_50
                if not value_50:
                    value_84 = local_t2p_l25087_b8d642358d_41
                    value_85 = value_84 == 0.0
                    value_86 = value_85
                    if not value_85:
                        value_87 = local_t2p_l25087_b8d642358d_41
                        value_88 = value_87 >= 6.0
                        value_86 = value_88
                    if value_86:
                        value_90 = local_t2p_l25088_08061dd769_46
                        value_91 = value_90 != 0.0
                        value_89 = value_91
                    else:
                        value_92 = local_t2p_l25088_08061dd769_46
                        value_93 = value_92 < 1.0
                        value_94 = value_93
                        if not value_93:
                            value_95 = local_t2p_l25088_08061dd769_46
                            value_96 = local_t2p_l25083_6df443b5ac_0.get()
                            _stmt_stack[-1].append(value_96)
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = (value_97._fields[1].get() if value_97._addressed & (1 << 1) else value_97._fields[1])
                            _stmt_stack[-1].append(value_98)
                            if value_98 is None:
                                raise PortableFault(1, None)
                            value_99 = value_98.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = (value_99._fields[0].get() if value_99._addressed & (1 << 0) else value_99._fields[0])
                            _stmt_stack[-1].append(value_100)
                            if value_100 is None:
                                raise PortableFault(1, None)
                            value_101 = value_100.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = (value_101._fields[1].get() if value_101._addressed & (1 << 1) else value_101._fields[1])
                            _stmt_stack[-1].append(value_102)
                            if value_102 is None:
                                raise PortableFault(1, None)
                            value_103 = value_102.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = len(value_103.cells)
                            value_105 = int(value_104) & ((1 << 64) - 1)
                            value_106 = float(value_105)
                            value_107 = value_95 >= value_106
                            value_94 = value_107
                        value_89 = value_94
                    value_83 = value_89
                if value_83:
                    _stmt_stack.append([])
                    try:
                        value_108 = _Cell("t2p: invalid native event shape")
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_108)
                        _stmt_stack[-1].append(value_109)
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
                        return False
                    finally:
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
                value_110 = local_t2p_l25087_b8d642358d_41
                value_111 = value_110 == 6.0
                if value_111:
                    try:
                        return False
                    finally:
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
            try:
                value_112 = local_t2p_l25083_6df443b5ac_0.get()
                if value_112 is None:
                    raise PortableFault(1, None)
                value_113 = value_112.get()
                value_114 = (value_113._fields[10].get() if value_113._addressed & (1 << 10) else value_113._fields[10])
                local_t2p_l25089_43a662b1b8_114 = value_114
                _roots.scopes[-1].append(local_t2p_l25089_43a662b1b8_114)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_116 = local_t2p_l25087_b8d642358d_41
                value_117 = value_116 == 7.0
                value_118 = value_117
                if not value_117:
                    value_119 = local_t2p_l25087_b8d642358d_41
                    value_120 = value_119 == 8.0
                    value_118 = value_120
                if value_118:
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l25089_43a662b1b8_114
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l25087_b8d642358d_41
                        value_124 = value_123 == 7.0
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13(state, value_122, value_125)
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
                value_127 = local_t2p_l25087_b8d642358d_41
                value_128 = value_127 == 1.0
                if value_128:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_129 = _Vector([], 0)
                                    local_t2p_l25090_5e419f5275_129 = _roots.bind(_Cell(value_129))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_131 = _roots.keep(local_t2p_l25090_5e419f5275_129)
                                value_132 = value_131
                            local_t2p_l25091_15010cb2f1_132 = _roots.bind(_Cell(value_132))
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
                                local_t2p_l25092_af69596cba_133 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_135 = local_t2p_l25092_af69596cba_133
                                        value_136 = value_135 < 7.0
                                        value_137 = value_136
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_137:
                                        break
                                    try:
                                        def value_138():
                                            nonlocal local_t2p_l25087_b8d642358d_41, local_t2p_l25088_08061dd769_46, local_t2p_l25092_af69596cba_133
                                            with _roots.heap.statement_context:
                                                value_139 = local_t2p_l25091_15010cb2f1_132.get()
                                                _stmt_stack[-1].append(value_139)
                                                if value_139 is None:
                                                    raise PortableFault(1, None)
                                                value_140 = value_139.get()
                                                _stmt_stack[-1].append(value_140)
                                                value_141 = local_t2p_l25086_d5d14ec8e0_3.get()
                                                _stmt_stack[-1].append(value_141)
                                                value_142 = _Cell(value_141)
                                                _stmt_stack[-1].append(value_142)
                                                value_143 = local_t2p_l25092_af69596cba_133
                                                value_144 = value_143 * 4.0
                                                value_145 = _Cell(value_144)
                                                _stmt_stack[-1].append(value_145)
                                                value_146 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_signed_18425____865e0221a7(state, value_142, value_145)
                                                value_147 = value_140.capacity
                                                try:
                                                    value_140.cells.append(_Cell(value_146))
                                                    value_148 = len(value_140.cells)
                                                    value_140.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                                                    if value_140.capacity != value_147:
                                                        value_140.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_138()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_149():
                                            nonlocal local_t2p_l25087_b8d642358d_41, local_t2p_l25088_08061dd769_46, local_t2p_l25092_af69596cba_133
                                            try:
                                                value_150 = local_t2p_l25092_af69596cba_133
                                                value_151 = value_150 + 1.0
                                                local_t2p_l25092_af69596cba_133 = value_151
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_149()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_152 = local_t2p_l25091_15010cb2f1_132.get()
                            _stmt_stack[-1].append(value_152)
                            if value_152 is None:
                                raise PortableFault(1, None)
                            value_153 = value_152.get()
                            _stmt_stack[-1].append(value_153)
                            value_154 = 6.0
                            if math.isnan(value_154):
                                value_154 = 0
                            elif math.isinf(value_154):
                                value_154 = ((1 << 64) - 1) if value_154 > 0 else 0
                            else:
                                value_154 = int(value_154)
                            value_155 = int(value_154) & ((1 << 64) - 1)
                            if value_155 < 0 or value_155 >= len(value_153.cells):
                                raise PortableFault(1, None)
                            value_156 = value_153.cells[value_155].get()
                            value_157 = value_156 < 0.0
                            value_158 = value_157
                            if not value_157:
                                value_159 = local_t2p_l25091_15010cb2f1_132.get()
                                _stmt_stack[-1].append(value_159)
                                if value_159 is None:
                                    raise PortableFault(1, None)
                                value_160 = value_159.get()
                                _stmt_stack[-1].append(value_160)
                                value_161 = 6.0
                                if math.isnan(value_161):
                                    value_161 = 0
                                elif math.isinf(value_161):
                                    value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                                else:
                                    value_161 = int(value_161)
                                value_162 = int(value_161) & ((1 << 64) - 1)
                                if value_162 < 0 or value_162 >= len(value_160.cells):
                                    raise PortableFault(1, None)
                                value_163 = value_160.cells[value_162].get()
                                value_164 = value_163 > 15.0
                                value_158 = value_164
                            if value_158:
                                _stmt_stack.append([])
                                try:
                                    value_165 = _Cell("t2p: invalid input modifiers")
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_165)
                                    _stmt_stack[-1].append(value_166)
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
                                    return False
                                finally:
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
                            value_167 = local_t2p_l25089_43a662b1b8_114
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = local_t2p_l25088_08061dd769_46
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = local_t2p_l25091_15010cb2f1_132.get()
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserNativeA_8268eb1022(state, value_168, value_170, value_172)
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
            with _roots.heap.statement_context:
                value_174 = local_t2p_l25087_b8d642358d_41
                value_175 = value_174 == 2.0
                if value_175:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_176 = _Vector([], 0)
                                    local_t2p_l25093_b4599137cd_176 = _roots.bind(_Cell(value_176))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_178 = _roots.keep(local_t2p_l25093_b4599137cd_176)
                                value_179 = value_178
                            local_t2p_l25094_1185a9f1cb_179 = _roots.bind(_Cell(value_179))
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
                                local_t2p_l25095_788f2705b4_180 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_182 = local_t2p_l25095_788f2705b4_180
                                        value_183 = local_t2p_l25086_d5d14ec8e0_3.get()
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
                                            nonlocal local_t2p_l25087_b8d642358d_41, local_t2p_l25088_08061dd769_46, local_t2p_l25095_788f2705b4_180
                                            with _roots.heap.statement_context:
                                                value_191 = local_t2p_l25094_1185a9f1cb_179.get()
                                                _stmt_stack[-1].append(value_191)
                                                if value_191 is None:
                                                    raise PortableFault(1, None)
                                                value_192 = value_191.get()
                                                _stmt_stack[-1].append(value_192)
                                                value_193 = local_t2p_l25086_d5d14ec8e0_3.get()
                                                _stmt_stack[-1].append(value_193)
                                                if value_193 is None:
                                                    raise PortableFault(1, None)
                                                value_194 = value_193.get()
                                                _stmt_stack[-1].append(value_194)
                                                value_195 = local_t2p_l25095_788f2705b4_180
                                                value_196 = value_195
                                                if math.isnan(value_196):
                                                    value_196 = 0
                                                elif math.isinf(value_196):
                                                    value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                                                else:
                                                    value_196 = int(value_196)
                                                value_197 = int(value_196) & ((1 << 64) - 1)
                                                if value_197 < 0 or value_197 >= len(value_194.cells):
                                                    raise PortableFault(1, None)
                                                value_198 = value_194.cells[value_197].get()
                                                value_199 = local_t2p_l25086_d5d14ec8e0_3.get()
                                                _stmt_stack[-1].append(value_199)
                                                if value_199 is None:
                                                    raise PortableFault(1, None)
                                                value_200 = value_199.get()
                                                _stmt_stack[-1].append(value_200)
                                                value_201 = local_t2p_l25095_788f2705b4_180
                                                value_202 = value_201 + 1.0
                                                value_203 = value_202
                                                if math.isnan(value_203):
                                                    value_203 = 0
                                                elif math.isinf(value_203):
                                                    value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
                                                else:
                                                    value_203 = int(value_203)
                                                value_204 = int(value_203) & ((1 << 64) - 1)
                                                if value_204 < 0 or value_204 >= len(value_200.cells):
                                                    raise PortableFault(1, None)
                                                value_205 = value_200.cells[value_204].get()
                                                value_206 = 256.0 * value_205
                                                value_207 = value_198 + value_206
                                                value_208 = value_192.capacity
                                                try:
                                                    value_192.cells.append(_Cell(value_207))
                                                    value_209 = len(value_192.cells)
                                                    value_192.capacity = value_208 if value_209 <= value_208 else max(value_209, max(1, value_208 * 2))
                                                    if value_192.capacity != value_208:
                                                        value_192.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_190()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_210():
                                            nonlocal local_t2p_l25087_b8d642358d_41, local_t2p_l25088_08061dd769_46, local_t2p_l25095_788f2705b4_180
                                            try:
                                                value_211 = local_t2p_l25095_788f2705b4_180
                                                value_212 = value_211 + 2.0
                                                local_t2p_l25095_788f2705b4_180 = value_212
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_210()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_213 = local_t2p_l25089_43a662b1b8_114
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = local_t2p_l25088_08061dd769_46
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell("insertText")
                            _stmt_stack[-1].append(value_217)
                            value_218 = local_t2p_l25094_1185a9f1cb_179.get()
                            _stmt_stack[-1].append(value_218)
                            if value_218 is None:
                                raise PortableFault(1, None)
                            value_219 = value_218.get()
                            _stmt_stack[-1].append(value_219)
                            value_220 = 0.0
                            if math.isnan(value_220):
                                value_220 = 0
                            elif math.isinf(value_220):
                                value_220 = ((1 << 64) - 1) if value_220 > 0 else 0
                            else:
                                value_220 = int(value_220)
                            value_221 = int(value_220) & ((1 << 64) - 1)
                            value_222 = local_t2p_l25094_1185a9f1cb_179.get()
                            _stmt_stack[-1].append(value_222)
                            if value_222 is None:
                                raise PortableFault(1, None)
                            value_223 = value_222.get()
                            _stmt_stack[-1].append(value_223)
                            value_224 = len(value_223.cells)
                            value_225 = int(value_224) & ((1 << 64) - 1)
                            value_226 = float(value_225)
                            value_227 = value_226
                            if math.isnan(value_227):
                                value_227 = 0
                            elif math.isinf(value_227):
                                value_227 = ((1 << 64) - 1) if value_227 > 0 else 0
                            else:
                                value_227 = int(value_227)
                            value_228 = int(value_227) & ((1 << 64) - 1)
                            if value_221 < 0 or value_228 < value_221 or value_228 > len(value_219.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_229 = _roots.keep(bytearray())
                            for value_230 in range(value_221, value_228):
                                value_231 = _roots.keep(value_219.cells[value_230].get())
                                if not (0 <= value_231 <= 65535) or int(value_231) != value_231:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_232 = int(value_231)
                                value_229.append(value_232 & 255)
                                value_229.append(value_232 >> 8)
                            try:
                                value_233 = value_229.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserNativeE_2d2cfa067e(state, value_214, value_216, value_217, value_234)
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
            _stmt_stack.append([])
            try:
                value_236 = local_t2p_l25087_b8d642358d_41
                value_237 = value_236 >= 3.0
                value_238 = value_237
                if value_237:
                    value_239 = local_t2p_l25087_b8d642358d_41
                    value_240 = value_239 <= 5.0
                    value_238 = value_240
                if value_238:
                    _stmt_stack.append([])
                    try:
                        value_241 = local_t2p_l25089_43a662b1b8_114
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = local_t2p_l25088_08061dd769_46
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = local_t2p_l25087_b8d642358d_41
                        value_246 = value_245 == 3.0
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = local_t2p_l25087_b8d642358d_41
                        value_249 = value_248 == 5.0
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserNativeK_e26c57c3ff(state, value_242, value_244, value_247, value_250)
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
            try:
                return True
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_93058ddeb4(state) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_93058ddeb4"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c4eb3a87b(state, local_t2p_l25356_4bbffbf2c1_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_6c4eb3a87b"
    with state._heap.frame(state, (local_t2p_l25356_4bbffbf2c1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value
