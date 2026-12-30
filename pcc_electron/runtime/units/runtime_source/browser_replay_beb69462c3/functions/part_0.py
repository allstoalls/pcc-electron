# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_documentClicks__949aa711df = False
def fn_t2p_rt_browser_replay_ts_documentClicks__949aa711df(state, local_t2p_l24926_dba031438b_0, local_t2p_l24927_b1e7b5b1c4_1, local_t2p_l24928_9aba60a697_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_documentClicks__949aa711df"
    global _linked_fn_t2p_rt_browser_replay_ts_documentClicks__949aa711df, unit_0090fdfaaad8, unit_5194114b9483, unit_557cc4ea44b0, unit_6035fb4eccae, unit_6ae9d39a37b1, unit_767dd32693a4, unit_7c4329879645, unit_8be6cf453c95, unit_978244ecfe9e, unit_afafec92a2a5, unit_b534c5afe96c, unit_bc6bfd611a40, unit_c5355aa02fa6
    if not _linked_fn_t2p_rt_browser_replay_ts_documentClicks__949aa711df:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_inputs_fe08f3d5e5 as unit_6035fb4eccae
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        _linked_fn_t2p_rt_browser_replay_ts_documentClicks__949aa711df = True
    with state._heap.frame(state, (local_t2p_l24926_dba031438b_0, local_t2p_l24927_b1e7b5b1c4_1, local_t2p_l24928_9aba60a697_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("TAGC_DOCUMENT_CLICKS")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l24929_5fc5329de8_5 = value_5
                _roots.scopes[-1].append(local_t2p_l24929_5fc5329de8_5)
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
                value_7 = local_t2p_l24929_5fc5329de8_5
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = not (value_9)
                value_11 = value_10
                if not value_10:
                    value_12 = local_t2p_l24929_5fc5329de8_5
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                    value_15 = value_14 != "1"
                    value_11 = value_15
                if value_11:
                    _stmt_stack.append([])
                    try:
                        raise _Return(None)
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
                value_16 = _Cell("/dev/stdin")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("r")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l24930_bf22ff7a1d_19 = value_19
                _roots.scopes[-1].append(local_t2p_l24930_bf22ff7a1d_19)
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
                value_21 = local_t2p_l24930_bf22ff7a1d_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                value_24 = value_23 != ""
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("t2p: native document input unavailable")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_25)
                        _stmt_stack[-1].append(value_26)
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
                        raise _Return(None)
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
                        value_27 = local_t2p_l24930_bf22ff7a1d_19
                        if value_27 is None:
                            raise PortableFault(1, None)
                        value_28 = value_27.get()
                        value_29 = (value_28._fields[9].get() if value_28._addressed & (1 << 9) else value_28._fields[9])
                        value_30 = local_t2p_l24930_bf22ff7a1d_19
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        value_32 = (value_31._fields[10].get() if value_31._addressed & (1 << 10) else value_31._fields[10])
                        value_33 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_29, value_32)
                        local_t2p_l24931_02941aa479_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l24931_02941aa479_33)
                    value_36 = value_35
                local_t2p_l24932_accbbcac1a_36 = _roots.bind(_Cell(value_36))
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
                value_38 = local_t2p_l24926_dba031438b_0.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                local_t2p_l24933_0a73780151_40 = _roots.bind(_Cell(value_40))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l24934_d7ff4ab54a_41 = 1.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_43 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_45 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_45:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_46 = local_t2p_l24932_accbbcac1a_36.get()
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(8.0)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_47, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            local_t2p_l24935_b08a6684b2_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l24935_b08a6684b2_49)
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
                                            value_51 = local_t2p_l24935_b08a6684b2_49
                                            if value_51 is None:
                                                raise PortableFault(1, None)
                                            value_52 = value_51.get()
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = len(value_52.cells)
                                            value_54 = int(value_53) & ((1 << 64) - 1)
                                            value_55 = float(value_54)
                                            value_56 = value_55 == 0.0
                                            if value_56:
                                                def value_57():
                                                    nonlocal local_t2p_l24934_d7ff4ab54a_41
                                                    with _roots.heap.statement_context:
                                                        raise _Return(None)
                                                value_57()
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_58 = local_t2p_l24935_b08a6684b2_49
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_59, value_60)
                                            local_t2p_l24936_58efc25321_61 = value_61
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
                                            value_63 = local_t2p_l24935_b08a6684b2_49
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _Cell(4.0)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_64, value_65)
                                            local_t2p_l24937_d3aa5592b6_66 = value_66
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
                                            value_68 = local_t2p_l24937_d3aa5592b6_66
                                            value_69 = value_68 >= 2147483648.0
                                            local_t2p_l24938_1cdd363d1d_69 = value_69
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_71 = local_t2p_l24937_d3aa5592b6_66
                                            value_72 = value_71 >= 3221225472.0
                                            local_t2p_l24939_4b6fc039be_72 = value_72
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_74 = local_t2p_l24939_4b6fc039be_72
                                            if value_74:
                                                value_76 = local_t2p_l24937_d3aa5592b6_66
                                                value_77 = value_76 - 3221225472.0
                                                value_75 = value_77
                                            else:
                                                value_78 = local_t2p_l24938_1cdd363d1d_69
                                                if value_78:
                                                    value_80 = local_t2p_l24937_d3aa5592b6_66
                                                    value_81 = value_80 - 2147483648.0
                                                    value_79 = value_81
                                                else:
                                                    value_82 = local_t2p_l24937_d3aa5592b6_66
                                                    value_79 = value_82
                                                value_75 = value_79
                                            local_t2p_l24940_2f8ddb33a8_82 = value_75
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
                                            local_t2p_l24941_bd197df5d9_83 = ""
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_85 = -(1.0)
                                            local_t2p_l24942_46c231fee3_85 = value_85
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_87 = -(1.0)
                                            local_t2p_l24943_d63dbc146d_87 = value_87
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l24938_1cdd363d1d_69
                                            if value_89:
                                                def value_90():
                                                    nonlocal local_t2p_l24934_d7ff4ab54a_41, local_t2p_l24936_58efc25321_61, local_t2p_l24937_d3aa5592b6_66, local_t2p_l24938_1cdd363d1d_69, local_t2p_l24939_4b6fc039be_72, local_t2p_l24940_2f8ddb33a8_82, local_t2p_l24941_bd197df5d9_83, local_t2p_l24942_46c231fee3_85, local_t2p_l24943_d63dbc146d_87
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_91 = local_t2p_l24932_accbbcac1a_36.get()
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = _Cell(value_91)
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_92, value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            local_t2p_l24944_64bbae886b_94 = value_94
                                                            _roots.scopes[-1].append(local_t2p_l24944_64bbae886b_94)
                                                        with _roots.heap.statement_context:
                                                            value_96 = local_t2p_l24944_64bbae886b_94
                                                            if value_96 is None:
                                                                raise PortableFault(1, None)
                                                            value_97 = value_96.get()
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = len(value_97.cells)
                                                            value_99 = int(value_98) & ((1 << 64) - 1)
                                                            value_100 = float(value_99)
                                                            value_101 = value_100 != 4.0
                                                            if value_101:
                                                                with _roots.heap.statement_context:
                                                                    value_102 = _Cell("t2p: incomplete native edit")
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_102)
                                                                    _stmt_stack[-1].append(value_103)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_104 = local_t2p_l24944_64bbae886b_94
                                                            value_105 = _Cell(value_104)
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _Cell(0.0)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_105, value_106)
                                                            local_t2p_l24945_4075865b16_107 = value_107
                                                        with _roots.heap.statement_context:
                                                            value_109 = local_t2p_l24945_4075865b16_107
                                                            value_110 = value_109 > 8192.0
                                                            value_111 = value_110
                                                            if not value_110:
                                                                value_112 = local_t2p_l24945_4075865b16_107
                                                                if 2.0 == 0.0:
                                                                    value_113 = float('nan')
                                                                else:
                                                                    try:
                                                                        value_113 = math.fmod(value_112, 2.0)
                                                                    except ValueError:
                                                                        value_113 = float('nan')
                                                                value_114 = value_113 != 0.0
                                                                value_111 = value_114
                                                            if value_111:
                                                                with _roots.heap.statement_context:
                                                                    value_115 = _Cell("t2p: invalid native edit size")
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_115)
                                                                    _stmt_stack[-1].append(value_116)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_117 = local_t2p_l24932_accbbcac1a_36.get()
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = _Cell(value_117)
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = local_t2p_l24945_4075865b16_107
                                                            value_120 = _Cell(value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            value_121 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_118, value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            local_t2p_l24946_29fae21769_121 = value_121
                                                            _roots.scopes[-1].append(local_t2p_l24946_29fae21769_121)
                                                        with _roots.heap.statement_context:
                                                            value_123 = local_t2p_l24946_29fae21769_121
                                                            if value_123 is None:
                                                                raise PortableFault(1, None)
                                                            value_124 = value_123.get()
                                                            _stmt_stack[-1].append(value_124)
                                                            value_125 = len(value_124.cells)
                                                            value_126 = int(value_125) & ((1 << 64) - 1)
                                                            value_127 = float(value_126)
                                                            value_128 = local_t2p_l24945_4075865b16_107
                                                            value_129 = value_127 != value_128
                                                            if value_129:
                                                                with _roots.heap.statement_context:
                                                                    value_130 = _Cell("t2p: incomplete native edit")
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_130)
                                                                    _stmt_stack[-1].append(value_131)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_132 = _Vector([], 0)
                                                                    local_t2p_l24947_c289e64329_132 = _roots.bind(_Cell(value_132))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_134 = _roots.keep(local_t2p_l24947_c289e64329_132)
                                                                value_135 = value_134
                                                            local_t2p_l24948_7faee1b167_135 = value_135
                                                            _roots.scopes[-1].append(local_t2p_l24948_7faee1b167_135)
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                local_t2p_l24949_e8e9248f9e_136 = 0.0
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_138 = local_t2p_l24949_e8e9248f9e_136
                                                                        value_139 = local_t2p_l24946_29fae21769_121
                                                                        if value_139 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_140 = value_139.get()
                                                                        value_141 = len(value_140.cells)
                                                                        value_142 = int(value_141) & ((1 << 64) - 1)
                                                                        value_143 = float(value_142)
                                                                        value_144 = value_138 < value_143
                                                                        value_145 = value_144
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_145:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_146 = local_t2p_l24948_7faee1b167_135
                                                                            if value_146 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_147 = value_146.get()
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = local_t2p_l24946_29fae21769_121
                                                                            if value_148 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_149 = value_148.get()
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = local_t2p_l24949_e8e9248f9e_136
                                                                            value_151 = value_150
                                                                            if math.isnan(value_151):
                                                                                value_151 = 0
                                                                            elif math.isinf(value_151):
                                                                                value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                                                            else:
                                                                                value_151 = int(value_151)
                                                                            value_152 = int(value_151) & ((1 << 64) - 1)
                                                                            if value_152 < 0 or value_152 >= len(value_149.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_153 = value_149.cells[value_152].get()
                                                                            value_154 = local_t2p_l24946_29fae21769_121
                                                                            if value_154 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_155 = value_154.get()
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = local_t2p_l24949_e8e9248f9e_136
                                                                            value_157 = value_156 + 1.0
                                                                            value_158 = value_157
                                                                            if math.isnan(value_158):
                                                                                value_158 = 0
                                                                            elif math.isinf(value_158):
                                                                                value_158 = ((1 << 64) - 1) if value_158 > 0 else 0
                                                                            else:
                                                                                value_158 = int(value_158)
                                                                            value_159 = int(value_158) & ((1 << 64) - 1)
                                                                            if value_159 < 0 or value_159 >= len(value_155.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_160 = value_155.cells[value_159].get()
                                                                            value_161 = 256.0 * value_160
                                                                            value_162 = value_153 + value_161
                                                                            value_163 = value_147.capacity
                                                                            try:
                                                                                value_147.cells.append(_Cell(value_162))
                                                                                value_164 = len(value_147.cells)
                                                                                value_147.capacity = value_163 if value_164 <= value_163 else max(value_164, max(1, value_163 * 2))
                                                                                if value_147.capacity != value_163:
                                                                                    value_147.owner = object()
                                                                            except (MemoryError, OverflowError):
                                                                                raise PortableFault(1, None)
                                                                    except _Continue:
                                                                        pass
                                                                    except _Break:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_165 = local_t2p_l24949_e8e9248f9e_136
                                                                            value_166 = value_165 + 2.0
                                                                            local_t2p_l24949_e8e9248f9e_136 = value_166
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                        with _roots.heap.statement_context:
                                                            value_167 = local_t2p_l24948_7faee1b167_135
                                                            if value_167 is None:
                                                                raise PortableFault(1, None)
                                                            value_168 = value_167.get()
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = 0.0
                                                            if math.isnan(value_169):
                                                                value_169 = 0
                                                            elif math.isinf(value_169):
                                                                value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                                            else:
                                                                value_169 = int(value_169)
                                                            value_170 = int(value_169) & ((1 << 64) - 1)
                                                            value_171 = local_t2p_l24948_7faee1b167_135
                                                            if value_171 is None:
                                                                raise PortableFault(1, None)
                                                            value_172 = value_171.get()
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = len(value_172.cells)
                                                            value_174 = int(value_173) & ((1 << 64) - 1)
                                                            value_175 = float(value_174)
                                                            value_176 = value_175
                                                            if math.isnan(value_176):
                                                                value_176 = 0
                                                            elif math.isinf(value_176):
                                                                value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                                                            else:
                                                                value_176 = int(value_176)
                                                            value_177 = int(value_176) & ((1 << 64) - 1)
                                                            if value_170 < 0 or value_177 < value_170 or value_177 > len(value_168.cells):
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            value_178 = _roots.keep(bytearray())
                                                            for value_179 in range(value_170, value_177):
                                                                value_180 = _roots.keep(value_168.cells[value_179].get())
                                                                if not (0 <= value_180 <= 65535) or int(value_180) != value_180:
                                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                                value_181 = int(value_180)
                                                                value_178.append(value_181 & 255)
                                                                value_178.append(value_181 >> 8)
                                                            try:
                                                                value_182 = value_178.decode('utf-16-le')
                                                            except UnicodeDecodeError:
                                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                            local_t2p_l24941_bd197df5d9_83 = value_182
                                                        with _roots.heap.statement_context:
                                                            value_183 = local_t2p_l24939_4b6fc039be_72
                                                            if value_183:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_184 = local_t2p_l24932_accbbcac1a_36.get()
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = _Cell(value_184)
                                                                        _stmt_stack[-1].append(value_185)
                                                                        value_186 = _Cell(8.0)
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_185, value_186)
                                                                        _stmt_stack[-1].append(value_187)
                                                                        local_t2p_l24950_392932dbbe_187 = value_187
                                                                        _roots.scopes[-1].append(local_t2p_l24950_392932dbbe_187)
                                                                    with _roots.heap.statement_context:
                                                                        value_189 = local_t2p_l24950_392932dbbe_187
                                                                        if value_189 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_190 = value_189.get()
                                                                        _stmt_stack[-1].append(value_190)
                                                                        value_191 = len(value_190.cells)
                                                                        value_192 = int(value_191) & ((1 << 64) - 1)
                                                                        value_193 = float(value_192)
                                                                        value_194 = value_193 != 8.0
                                                                        if value_194:
                                                                            with _roots.heap.statement_context:
                                                                                value_195 = _Cell("t2p: incomplete native input selection")
                                                                                _stmt_stack[-1].append(value_195)
                                                                                value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_195)
                                                                                _stmt_stack[-1].append(value_196)
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return(None)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_197 = local_t2p_l24950_392932dbbe_187
                                                                        value_198 = _Cell(value_197)
                                                                        _stmt_stack[-1].append(value_198)
                                                                        value_199 = _Cell(0.0)
                                                                        _stmt_stack[-1].append(value_199)
                                                                        value_200 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_198, value_199)
                                                                        local_t2p_l24942_46c231fee3_85 = value_200
                                                                    with _roots.heap.statement_context:
                                                                        value_201 = local_t2p_l24950_392932dbbe_187
                                                                        value_202 = _Cell(value_201)
                                                                        _stmt_stack[-1].append(value_202)
                                                                        value_203 = _Cell(4.0)
                                                                        _stmt_stack[-1].append(value_203)
                                                                        value_204 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_202, value_203)
                                                                        local_t2p_l24943_d63dbc146d_87 = value_204
                                                                    with _roots.heap.statement_context:
                                                                        value_205 = local_t2p_l24942_46c231fee3_85
                                                                        value_206 = local_t2p_l24943_d63dbc146d_87
                                                                        value_207 = value_205 > value_206
                                                                        value_208 = value_207
                                                                        if not value_207:
                                                                            value_209 = local_t2p_l24943_d63dbc146d_87
                                                                            value_210 = local_t2p_l24948_7faee1b167_135
                                                                            if value_210 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_211 = value_210.get()
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = len(value_211.cells)
                                                                            value_213 = int(value_212) & ((1 << 64) - 1)
                                                                            value_214 = float(value_213)
                                                                            value_215 = value_209 > value_214
                                                                            value_208 = value_215
                                                                        if value_208:
                                                                            with _roots.heap.statement_context:
                                                                                value_216 = _Cell("t2p: invalid native input selection")
                                                                                _stmt_stack[-1].append(value_216)
                                                                                value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_216)
                                                                                _stmt_stack[-1].append(value_217)
                                                                            with _roots.heap.statement_context:
                                                                                raise _Return(None)
                                                                        else:
                                                                            pass
                                                            else:
                                                                pass
                                                value_90()
                                            else:
                                                pass
                                        try:
                                            value_218 = local_t2p_l24933_0a73780151_40.get()
                                            if value_218 is None:
                                                raise PortableFault(1, None)
                                            value_219 = value_218.get()
                                            value_220 = (value_219._fields[1].get() if value_219._addressed & (1 << 1) else value_219._fields[1])
                                            if value_220 is None:
                                                raise PortableFault(1, None)
                                            value_221 = value_220.get()
                                            value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
                                            local_t2p_l24951_ae4f97c7e2_222 = _roots.bind(_Cell(value_222))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_224 = local_t2p_l24936_58efc25321_61
                                            value_225 = local_t2p_l24934_d7ff4ab54a_41
                                            value_226 = value_224 != value_225
                                            if value_226:
                                                def value_227():
                                                    nonlocal local_t2p_l24934_d7ff4ab54a_41, local_t2p_l24936_58efc25321_61, local_t2p_l24937_d3aa5592b6_66, local_t2p_l24938_1cdd363d1d_69, local_t2p_l24939_4b6fc039be_72, local_t2p_l24940_2f8ddb33a8_82, local_t2p_l24941_bd197df5d9_83, local_t2p_l24942_46c231fee3_85, local_t2p_l24943_d63dbc146d_87
                                                    with _roots.heap.statement_context:
                                                        raise _Continue()
                                                value_227()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_228 = local_t2p_l24937_d3aa5592b6_66
                                            value_229 = value_228 == 2147483646.0
                                            value_230 = value_229
                                            if not value_229:
                                                value_231 = local_t2p_l24937_d3aa5592b6_66
                                                value_232 = value_231 == 2147483647.0
                                                value_230 = value_232
                                            if value_230:
                                                def value_233():
                                                    nonlocal local_t2p_l24934_d7ff4ab54a_41, local_t2p_l24936_58efc25321_61, local_t2p_l24937_d3aa5592b6_66, local_t2p_l24938_1cdd363d1d_69, local_t2p_l24939_4b6fc039be_72, local_t2p_l24940_2f8ddb33a8_82, local_t2p_l24941_bd197df5d9_83, local_t2p_l24942_46c231fee3_85, local_t2p_l24943_d63dbc146d_87
                                                    with _roots.heap.statement_context:
                                                        value_234 = local_t2p_l24933_0a73780151_40.get()
                                                        _stmt_stack[-1].append(value_234)
                                                        if value_234 is None:
                                                            raise PortableFault(1, None)
                                                        value_235 = value_234.get()
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = (value_235._fields[10].get() if value_235._addressed & (1 << 10) else value_235._fields[10])
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = local_t2p_l24937_d3aa5592b6_66
                                                        value_239 = value_238 == 2147483647.0
                                                        value_240 = _Cell(value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserWindowF_eaddfc9e13(state, value_237, value_240)
                                                value_233()
                                            else:
                                                def value_242():
                                                    nonlocal local_t2p_l24934_d7ff4ab54a_41, local_t2p_l24936_58efc25321_61, local_t2p_l24937_d3aa5592b6_66, local_t2p_l24938_1cdd363d1d_69, local_t2p_l24939_4b6fc039be_72, local_t2p_l24940_2f8ddb33a8_82, local_t2p_l24941_bd197df5d9_83, local_t2p_l24942_46c231fee3_85, local_t2p_l24943_d63dbc146d_87
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_243 = local_t2p_l24940_2f8ddb33a8_82
                                                            value_244 = local_t2p_l24951_ae4f97c7e2_222.get()
                                                            _stmt_stack[-1].append(value_244)
                                                            if value_244 is None:
                                                                raise PortableFault(1, None)
                                                            value_245 = value_244.get()
                                                            _stmt_stack[-1].append(value_245)
                                                            value_246 = (value_245._fields[1].get() if value_245._addressed & (1 << 1) else value_245._fields[1])
                                                            _stmt_stack[-1].append(value_246)
                                                            if value_246 is None:
                                                                raise PortableFault(1, None)
                                                            value_247 = value_246.get()
                                                            _stmt_stack[-1].append(value_247)
                                                            value_248 = len(value_247.cells)
                                                            value_249 = int(value_248) & ((1 << 64) - 1)
                                                            value_250 = float(value_249)
                                                            value_251 = value_243 >= value_250
                                                            if value_251:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        try:
                                                            value_252 = local_t2p_l24951_ae4f97c7e2_222.get()
                                                            if value_252 is None:
                                                                raise PortableFault(1, None)
                                                            value_253 = value_252.get()
                                                            value_254 = (value_253._fields[1].get() if value_253._addressed & (1 << 1) else value_253._fields[1])
                                                            if value_254 is None:
                                                                raise PortableFault(1, None)
                                                            value_255 = value_254.get()
                                                            value_256 = local_t2p_l24940_2f8ddb33a8_82
                                                            value_257 = value_256
                                                            if math.isnan(value_257):
                                                                value_257 = 0
                                                            elif math.isinf(value_257):
                                                                value_257 = ((1 << 64) - 1) if value_257 > 0 else 0
                                                            else:
                                                                value_257 = int(value_257)
                                                            value_258 = int(value_257) & ((1 << 64) - 1)
                                                            if value_258 < 0 or value_258 >= len(value_255.cells):
                                                                raise PortableFault(1, None)
                                                            value_259 = value_255.cells[value_258].get()
                                                            local_t2p_l24952_caa798bc04_259 = value_259
                                                            _roots.scopes[-1].append(local_t2p_l24952_caa798bc04_259)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_261 = local_t2p_l24951_ae4f97c7e2_222.get()
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = _Cell(value_261)
                                                            _stmt_stack[-1].append(value_262)
                                                            value_263 = local_t2p_l24940_2f8ddb33a8_82
                                                            value_264 = _Cell(value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            value_265 = _Cell("disabled")
                                                            _stmt_stack[-1].append(value_265)
                                                            value_266 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_262, value_264, value_265)
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = value_266.tag
                                                            value_268 = value_267 != 1
                                                            if value_268:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_269 = local_t2p_l24938_1cdd363d1d_69
                                                            if value_269:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_270 = local_t2p_l24951_ae4f97c7e2_222.get()
                                                                        _stmt_stack[-1].append(value_270)
                                                                        value_271 = _Cell(value_270)
                                                                        _stmt_stack[-1].append(value_271)
                                                                        value_272 = local_t2p_l24940_2f8ddb33a8_82
                                                                        value_273 = _Cell(value_272)
                                                                        _stmt_stack[-1].append(value_273)
                                                                        value_274 = _Cell("type")
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_271, value_273, value_274)
                                                                        _stmt_stack[-1].append(value_275)
                                                                        local_t2p_l24953_9a7aa1d61b_275 = value_275
                                                                        _roots.scopes[-1].append(local_t2p_l24953_9a7aa1d61b_275)
                                                                    with _roots.heap.statement_context:
                                                                        value_277 = local_t2p_l24952_caa798bc04_259
                                                                        if value_277 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_278 = value_277.get()
                                                                        _stmt_stack[-1].append(value_278)
                                                                        value_279 = (value_278._fields[2].get() if value_278._addressed & (1 << 2) else value_278._fields[2])
                                                                        value_280 = value_279 != "input"
                                                                        value_281 = value_280
                                                                        if not value_280:
                                                                            value_282 = local_t2p_l24953_9a7aa1d61b_275
                                                                            value_283 = _storage._read_tag_722c8d56560652(value_282, _roots.operands[-1])
                                                                            value_284 = value_283 != 4
                                                                            value_281 = value_284
                                                                        value_285 = value_281
                                                                        if not value_281:
                                                                            value_286 = local_t2p_l24953_9a7aa1d61b_275
                                                                            if value_286.tag != 4:
                                                                                raise PortableFault(1, None)
                                                                            value_287 = value_286._read(0)
                                                                            value_288 = value_287 != "password"
                                                                            value_285 = value_288
                                                                        value_289 = value_285
                                                                        if not value_285:
                                                                            value_290 = local_t2p_l24951_ae4f97c7e2_222.get()
                                                                            _stmt_stack[-1].append(value_290)
                                                                            value_291 = _Cell(value_290)
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = local_t2p_l24940_2f8ddb33a8_82
                                                                            value_293 = _Cell(value_292)
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = _Cell("readonly")
                                                                            _stmt_stack[-1].append(value_294)
                                                                            value_295 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_291, value_293, value_294)
                                                                            _stmt_stack[-1].append(value_295)
                                                                            value_296 = value_295.tag
                                                                            value_297 = value_296 != 1
                                                                            value_289 = value_297
                                                                        if value_289:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Continue()
                                                                        else:
                                                                            pass
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_298 = local_t2p_l24952_caa798bc04_259
                                                                    if value_298 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_299 = value_298.get()
                                                                    _stmt_stack[-1].append(value_299)
                                                                    value_300 = (value_299._fields[2].get() if value_299._addressed & (1 << 2) else value_299._fields[2])
                                                                    value_301 = value_300 != "button"
                                                                    if value_301:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                        try:
                                                            value_302 = local_t2p_l24940_2f8ddb33a8_82
                                                            local_t2p_l24954_605ad920c3_302 = value_302
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            local_t2p_l24955_54b944eeca_303 = False
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_305 = local_t2p_l24954_605ad920c3_302
                                                                    value_306 = value_305 >= 0.0
                                                                    value_307 = value_306
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_307:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_308 = local_t2p_l24951_ae4f97c7e2_222.get()
                                                                        _stmt_stack[-1].append(value_308)
                                                                        value_309 = _Cell(value_308)
                                                                        _stmt_stack[-1].append(value_309)
                                                                        value_310 = local_t2p_l24954_605ad920c3_302
                                                                        value_311 = _Cell(value_310)
                                                                        _stmt_stack[-1].append(value_311)
                                                                        value_312 = _Cell("hidden")
                                                                        _stmt_stack[-1].append(value_312)
                                                                        value_313 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_309, value_311, value_312)
                                                                        _stmt_stack[-1].append(value_313)
                                                                        value_314 = value_313.tag
                                                                        value_315 = value_314 != 1
                                                                        if value_315:
                                                                            try:
                                                                                local_t2p_l24955_54b944eeca_303 = True
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_316 = local_t2p_l24954_605ad920c3_302
                                                                        value_317 = value_316 == 0.0
                                                                        if value_317:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Break()
                                                                        else:
                                                                            pass
                                                                    try:
                                                                        value_318 = local_t2p_l24951_ae4f97c7e2_222.get()
                                                                        if value_318 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_319 = value_318.get()
                                                                        value_320 = (value_319._fields[1].get() if value_319._addressed & (1 << 1) else value_319._fields[1])
                                                                        if value_320 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_321 = value_320.get()
                                                                        value_322 = local_t2p_l24954_605ad920c3_302
                                                                        value_323 = value_322
                                                                        if math.isnan(value_323):
                                                                            value_323 = 0
                                                                        elif math.isinf(value_323):
                                                                            value_323 = ((1 << 64) - 1) if value_323 > 0 else 0
                                                                        else:
                                                                            value_323 = int(value_323)
                                                                        value_324 = int(value_323) & ((1 << 64) - 1)
                                                                        if value_324 < 0 or value_324 >= len(value_321.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_325 = value_321.cells[value_324].get()
                                                                        if value_325 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_326 = value_325.get()
                                                                        value_327 = (value_326._fields[5].get() if value_326._addressed & (1 << 5) else value_326._fields[5])
                                                                        local_t2p_l24954_605ad920c3_302 = value_327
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
                                                        with _roots.heap.statement_context:
                                                            value_328 = local_t2p_l24955_54b944eeca_303
                                                            value_329 = value_328
                                                            if not value_328:
                                                                value_330 = local_t2p_l24954_605ad920c3_302
                                                                value_331 = value_330 != 0.0
                                                                value_329 = value_331
                                                            if value_329:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_332 = local_t2p_l24933_0a73780151_40.get()
                                                            _stmt_stack[-1].append(value_332)
                                                            if value_332 is None:
                                                                raise PortableFault(1, None)
                                                            value_333 = value_332.get()
                                                            _stmt_stack[-1].append(value_333)
                                                            value_334 = (value_333._fields[1].get() if value_333._addressed & (1 << 1) else value_333._fields[1])
                                                            _stmt_stack[-1].append(value_334)
                                                            value_335 = _Cell(value_334)
                                                            _stmt_stack[-1].append(value_335)
                                                            value_336 = local_t2p_l24940_2f8ddb33a8_82
                                                            value_337 = _Cell(value_336)
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_335, value_337)
                                                            _stmt_stack[-1].append(value_338)
                                                            local_t2p_l24956_bb3f3d66e9_338 = value_338
                                                            _roots.scopes[-1].append(local_t2p_l24956_bb3f3d66e9_338)
                                                        with _roots.heap.statement_context:
                                                            value_340 = local_t2p_l24938_1cdd363d1d_69
                                                            if value_340:
                                                                with _roots.heap.statement_context:
                                                                    value_341 = local_t2p_l24933_0a73780151_40.get()
                                                                    _stmt_stack[-1].append(value_341)
                                                                    if value_341 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_342 = value_341.get()
                                                                    _stmt_stack[-1].append(value_342)
                                                                    value_343 = (value_342._fields[10].get() if value_342._addressed & (1 << 10) else value_342._fields[10])
                                                                    _stmt_stack[-1].append(value_343)
                                                                    if value_343 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_344 = value_343.get()
                                                                    _stmt_stack[-1].append(value_344)
                                                                    value_345 = (value_344._fields[1].get() if value_344._addressed & (1 << 1) else value_344._fields[1])
                                                                    value_346 = local_t2p_l24940_2f8ddb33a8_82
                                                                    value_347 = value_345 != value_346
                                                                    value_348 = value_347
                                                                    if value_347:
                                                                        value_349 = local_t2p_l24933_0a73780151_40.get()
                                                                        _stmt_stack[-1].append(value_349)
                                                                        if value_349 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_350 = value_349.get()
                                                                        _stmt_stack[-1].append(value_350)
                                                                        value_351 = (value_350._fields[10].get() if value_350._addressed & (1 << 10) else value_350._fields[10])
                                                                        _stmt_stack[-1].append(value_351)
                                                                        if value_351 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_352 = value_351.get()
                                                                        _stmt_stack[-1].append(value_352)
                                                                        value_353 = (value_352._fields[9].get() if value_352._addressed & (1 << 9) else value_352._fields[9])
                                                                        _stmt_stack[-1].append(value_353)
                                                                        value_354 = local_t2p_l24940_2f8ddb33a8_82
                                                                        value_355 = -(1.0)
                                                                        if value_353 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_356 = value_353.invoke(value_354, False, False, value_355)
                                                                        value_348 = value_356
                                                                    if value_348:
                                                                        with _roots.heap.statement_context:
                                                                            value_357 = local_t2p_l24933_0a73780151_40.get()
                                                                            _stmt_stack[-1].append(value_357)
                                                                            if value_357 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_358 = value_357.get()
                                                                            _stmt_stack[-1].append(value_358)
                                                                            value_359 = (value_358._fields[10].get() if value_358._addressed & (1 << 10) else value_358._fields[10])
                                                                            _stmt_stack[-1].append(value_359)
                                                                            value_360 = _Cell(value_359)
                                                                            _stmt_stack[-1].append(value_360)
                                                                            value_361 = local_t2p_l24940_2f8ddb33a8_82
                                                                            value_362 = _Cell(value_361)
                                                                            _stmt_stack[-1].append(value_362)
                                                                            value_363 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserFocusSe_c9209cf353(state, value_360, value_362)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_364 = local_t2p_l24933_0a73780151_40.get()
                                                                    _stmt_stack[-1].append(value_364)
                                                                    if value_364 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_365 = value_364.get()
                                                                    _stmt_stack[-1].append(value_365)
                                                                    value_366 = (value_365._fields[8].get() if value_365._addressed & (1 << 8) else value_365._fields[8])
                                                                    _stmt_stack[-1].append(value_366)
                                                                    value_367 = _Cell(value_366)
                                                                    _stmt_stack[-1].append(value_367)
                                                                    value_368 = local_t2p_l24940_2f8ddb33a8_82
                                                                    value_369 = _Cell(value_368)
                                                                    _stmt_stack[-1].append(value_369)
                                                                    value_370 = local_t2p_l24941_bd197df5d9_83
                                                                    value_371 = _Cell(value_370)
                                                                    _stmt_stack[-1].append(value_371)
                                                                    value_372 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_df156bed7f(state, value_367, value_369, value_371)
                                                                with _roots.heap.statement_context:
                                                                    value_373 = local_t2p_l24939_4b6fc039be_72
                                                                    if value_373:
                                                                        with _roots.heap.statement_context:
                                                                            value_374 = local_t2p_l24933_0a73780151_40.get()
                                                                            _stmt_stack[-1].append(value_374)
                                                                            if value_374 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_375 = value_374.get()
                                                                            _stmt_stack[-1].append(value_375)
                                                                            value_376 = (value_375._fields[8].get() if value_375._addressed & (1 << 8) else value_375._fields[8])
                                                                            _stmt_stack[-1].append(value_376)
                                                                            value_377 = _Cell(value_376)
                                                                            _stmt_stack[-1].append(value_377)
                                                                            value_378 = local_t2p_l24940_2f8ddb33a8_82
                                                                            value_379 = _Cell(value_378)
                                                                            _stmt_stack[-1].append(value_379)
                                                                            value_380 = local_t2p_l24942_46c231fee3_85
                                                                            value_381 = _Cell(value_380)
                                                                            _stmt_stack[-1].append(value_381)
                                                                            value_382 = local_t2p_l24943_d63dbc146d_87
                                                                            value_383 = _Cell(value_382)
                                                                            _stmt_stack[-1].append(value_383)
                                                                            value_384 = unit_6035fb4eccae.fn_t2p_rt_browser_inputs_ts_jsBrowserInputN_7cd94efcfe(state, value_377, value_379, value_381, value_383)
                                                                    else:
                                                                        pass
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_385 = local_t2p_l24933_0a73780151_40.get()
                                                            _stmt_stack[-1].append(value_385)
                                                            if value_385 is None:
                                                                raise PortableFault(1, None)
                                                            value_386 = value_385.get()
                                                            _stmt_stack[-1].append(value_386)
                                                            value_387 = (value_386._fields[3].get() if value_386._addressed & (1 << 3) else value_386._fields[3])
                                                            _stmt_stack[-1].append(value_387)
                                                            value_388 = _Cell(value_387)
                                                            _stmt_stack[-1].append(value_388)
                                                            value_389 = _Cell("Event")
                                                            _stmt_stack[-1].append(value_389)
                                                            value_390 = local_t2p_l24938_1cdd363d1d_69
                                                            if value_390:
                                                                value_391 = "input"
                                                            else:
                                                                value_391 = "click"
                                                            value_392 = _Cell(value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = _Cell(True)
                                                            _stmt_stack[-1].append(value_393)
                                                            value_394 = local_t2p_l24938_1cdd363d1d_69
                                                            value_395 = not (value_394)
                                                            value_396 = _Cell(value_395)
                                                            _stmt_stack[-1].append(value_396)
                                                            value_397 = _Cell(True)
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = _Cell(True)
                                                            _stmt_stack[-1].append(value_398)
                                                            value_399 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_388, value_389, value_392, value_393, value_396, value_397, value_398)
                                                            _stmt_stack[-1].append(value_399)
                                                            local_t2p_l24957_c0674023d8_399 = value_399
                                                            _roots.scopes[-1].append(local_t2p_l24957_c0674023d8_399)
                                                        with _roots.heap.statement_context:
                                                            value_401 = local_t2p_l24933_0a73780151_40.get()
                                                            _stmt_stack[-1].append(value_401)
                                                            if value_401 is None:
                                                                raise PortableFault(1, None)
                                                            value_402 = value_401.get()
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = (value_402._fields[3].get() if value_402._addressed & (1 << 3) else value_402._fields[3])
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = _Cell(value_403)
                                                            _stmt_stack[-1].append(value_404)
                                                            value_405 = local_t2p_l24956_bb3f3d66e9_338
                                                            value_406 = _storage._copy_722c8d56560652(value_405, False)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = _Cell(value_406)
                                                            _stmt_stack[-1].append(value_407)
                                                            value_408 = local_t2p_l24957_c0674023d8_399
                                                            value_409 = _Cell(value_408)
                                                            _stmt_stack[-1].append(value_409)
                                                            value_410 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserDispat_107b11c032(state, value_404, value_407, value_409)
                                                        with _roots.heap.statement_context:
                                                            value_411 = local_t2p_l24938_1cdd363d1d_69
                                                            value_412 = not (value_411)
                                                            if value_412:
                                                                with _roots.heap.statement_context:
                                                                    value_413 = local_t2p_l24933_0a73780151_40.get()
                                                                    _stmt_stack[-1].append(value_413)
                                                                    if value_413 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_414 = value_413.get()
                                                                    _stmt_stack[-1].append(value_414)
                                                                    value_415 = (value_414._fields[3].get() if value_414._addressed & (1 << 3) else value_414._fields[3])
                                                                    _stmt_stack[-1].append(value_415)
                                                                    value_416 = _Cell(value_415)
                                                                    _stmt_stack[-1].append(value_416)
                                                                    value_417 = local_t2p_l24940_2f8ddb33a8_82
                                                                    value_418 = _Cell(value_417)
                                                                    _stmt_stack[-1].append(value_418)
                                                                    value_419 = local_t2p_l24957_c0674023d8_399
                                                                    value_420 = _Cell(value_419)
                                                                    _stmt_stack[-1].append(value_420)
                                                                    value_421 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserActiva_e4dc2ded38(state, value_416, value_418, value_420)
                                                            else:
                                                                pass
                                                value_242()
                                        _stmt_stack.append([])
                                        try:
                                            value_422 = local_t2p_l24927_b1e7b5b1c4_1.get()
                                            _stmt_stack[-1].append(value_422)
                                            if value_422 is None:
                                                raise PortableFault(1, None)
                                            value_423 = value_422.invoke()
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
                                            value_424 = local_t2p_l24933_0a73780151_40.get()
                                            _stmt_stack[-1].append(value_424)
                                            if value_424 is None:
                                                raise PortableFault(1, None)
                                            value_425 = value_424.get()
                                            _stmt_stack[-1].append(value_425)
                                            value_426 = (value_425._fields[13].get() if value_425._addressed & (1 << 13) else value_425._fields[13])
                                            _stmt_stack[-1].append(value_426)
                                            value_427 = _Cell(value_426)
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_427)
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
                                            while True:
                                                _stmt_stack.append([])
                                                try:
                                                    value_429 = local_t2p_l24926_dba031438b_0.get()
                                                    _stmt_stack[-1].append(value_429)
                                                    value_430 = _Cell(value_429)
                                                    _stmt_stack[-1].append(value_430)
                                                    value_431 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, value_430)
                                                    value_432 = value_431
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
                                                if not value_432:
                                                    break
                                                try:
                                                    def value_433():
                                                        nonlocal local_t2p_l24934_d7ff4ab54a_41, local_t2p_l24936_58efc25321_61, local_t2p_l24937_d3aa5592b6_66, local_t2p_l24938_1cdd363d1d_69, local_t2p_l24939_4b6fc039be_72, local_t2p_l24940_2f8ddb33a8_82, local_t2p_l24941_bd197df5d9_83, local_t2p_l24942_46c231fee3_85, local_t2p_l24943_d63dbc146d_87
                                                        with _roots.heap.statement_context:
                                                            value_434 = local_t2p_l24933_0a73780151_40.get()
                                                            _stmt_stack[-1].append(value_434)
                                                            if value_434 is None:
                                                                raise PortableFault(1, None)
                                                            value_435 = value_434.get()
                                                            _stmt_stack[-1].append(value_435)
                                                            value_436 = (value_435._fields[13].get() if value_435._addressed & (1 << 13) else value_435._fields[13])
                                                            _stmt_stack[-1].append(value_436)
                                                            value_437 = _Cell(value_436)
                                                            _stmt_stack[-1].append(value_437)
                                                            value_438 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_437)
                                                    value_433()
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
                                        _stmt_stack.append([])
                                        try:
                                            value_439 = local_t2p_l24933_0a73780151_40.get()
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell(value_439)
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_jsBrows_1004d5fc57(state, value_440)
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
                                            value_442 = local_t2p_l24934_d7ff4ab54a_41
                                            value_443 = value_442 + 1.0
                                            local_t2p_l24934_d7ff4ab54a_41 = value_443
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_444 = local_t2p_l24928_9aba60a697_2.get()
                                            _stmt_stack[-1].append(value_444)
                                            if value_444 is None:
                                                raise PortableFault(1, None)
                                            value_445 = value_444.invoke()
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
                                            value_446 = local_t2p_l24933_0a73780151_40.get()
                                            _stmt_stack[-1].append(value_446)
                                            if value_446 is None:
                                                raise PortableFault(1, None)
                                            value_447 = value_446.get()
                                            _stmt_stack[-1].append(value_447)
                                            value_448 = (value_447._fields[13].get() if value_447._addressed & (1 << 13) else value_447._fields[13])
                                            _stmt_stack[-1].append(value_448)
                                            if value_448 is None:
                                                raise PortableFault(1, None)
                                            value_449 = value_448.get()
                                            _stmt_stack[-1].append(value_449)
                                            value_450 = (value_449._fields[1].get() if value_449._addressed & (1 << 1) else value_449._fields[1])
                                            _stmt_stack[-1].append(value_450)
                                            if value_450 is None:
                                                raise PortableFault(1, None)
                                            value_451 = value_450.get()
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = len(value_451.cells)
                                            value_453 = int(value_452) & ((1 << 64) - 1)
                                            value_454 = float(value_453)
                                            value_455 = value_454 > 0.0
                                            if value_455:
                                                def value_456():
                                                    nonlocal local_t2p_l24934_d7ff4ab54a_41, local_t2p_l24936_58efc25321_61, local_t2p_l24937_d3aa5592b6_66, local_t2p_l24938_1cdd363d1d_69, local_t2p_l24939_4b6fc039be_72, local_t2p_l24940_2f8ddb33a8_82, local_t2p_l24941_bd197df5d9_83, local_t2p_l24942_46c231fee3_85, local_t2p_l24943_d63dbc146d_87
                                                    with _roots.heap.statement_context:
                                                        value_457 = local_t2p_l24933_0a73780151_40.get()
                                                        _stmt_stack[-1].append(value_457)
                                                        if value_457 is None:
                                                            raise PortableFault(1, None)
                                                        value_458 = value_457.get()
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = (value_458._fields[13].get() if value_458._addressed & (1 << 13) else value_458._fields[13])
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = _Cell(value_459)
                                                        _stmt_stack[-1].append(value_460)
                                                        value_461 = _Cell(50.0)
                                                        _stmt_stack[-1].append(value_461)
                                                        value_462 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_460, value_461)
                                                value_456()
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
                    except _Thrown as value_44:
                        raise
                except BaseException as value_44:
                    value_43 = value_44
                if not isinstance(value_43, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_43):
                            _stmt_stack.append([])
                            try:
                                value_463 = local_t2p_l24932_accbbcac1a_36.get()
                                _stmt_stack[-1].append(value_463)
                                value_464 = _Cell(value_463)
                                _stmt_stack[-1].append(value_464)
                                value_465 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_464)
                                _stmt_stack[-1].append(value_465)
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
                    except BaseException as value_44:
                        value_43 = value_44
                if value_43 is not None:
                    raise value_43
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_67e1630511 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_67e1630511(state, local_t2p_l24961_ffd8be91f1_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_67e1630511"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_67e1630511, unit_83262983a516
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_67e1630511:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_67e1630511 = True
    with state._heap.frame(state, (local_t2p_l24961_ffd8be91f1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = state.global_t2p_rt_browser_replay_ts_operationKeys_7_92a46811e3.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l24961_ffd8be91f1_0.get()
                value_5 = value_3.capacity
                try:
                    value_3.cells.append(_Cell(value_4))
                    value_6 = len(value_3.cells)
                    value_3.capacity = value_5 if value_6 <= value_5 else max(value_6, max(1, value_5 * 2))
                    if value_3.capacity != value_5:
                        value_3.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966 = False
def fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966(state, local_t2p_l24992_b6e911dbea_0, local_t2p_l24993_95b9236d58_1, local_t2p_l24994_b99b848ffd_2, local_t2p_l24995_b6e8139640_3, local_t2p_l24996_f868223d38_4, local_t2p_l24997_73e0b2e422_5, local_t2p_l24998_0d2a8eeae0_6, local_t2p_l24999_83effd1095_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966"
    global _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966, unit_41a0f735a912, unit_502dee50c8d5, unit_8971d3305883, unit_bf1fa2fbb3cc
    if not _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_1 as unit_502dee50c8d5
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_6 as unit_8971d3305883
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_e as unit_bf1fa2fbb3cc
        _linked_fn_t2p_rt_browser_replay_ts_preloadReplay_9_0812f98966 = True
    with state._heap.frame(state, (local_t2p_l24992_b6e911dbea_0, local_t2p_l24993_95b9236d58_1, local_t2p_l24994_b99b848ffd_2, local_t2p_l24995_b6e8139640_3, local_t2p_l24996_f868223d38_4, local_t2p_l24997_73e0b2e422_5, local_t2p_l24998_0d2a8eeae0_6, local_t2p_l24999_83effd1095_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l25000_37fdcd56a0_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l25000_37fdcd56a0_9)
                    value_12 = value_11
                local_t2p_l25001_f61850b574_12 = _roots.bind(_Cell(value_12))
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
                value_14 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l24992_b6e911dbea_0.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l24993_95b9236d58_1.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l24996_f868223d38_4.get()
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l24997_73e0b2e422_5.get()
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l24994_b99b848ffd_2.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l24995_b6e8139640_3.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l25001_f61850b574_12.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            def value_31(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_32 = capture0.get()
                                    value_33 = _Cell(value_32)
                                    value_34 = capture1.get()
                                    value_35 = _Cell(value_34)
                                    value_36 = capture2.get()
                                    value_37 = _Cell(value_36)
                                    return value_31(value_33, value_35, value_37)
                                return _Function(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0, invoke, clone, state._function_code(unit_bf1fa2fbb3cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_0949b46fe0), (state, capture0, capture1, capture2,))
                            value_38 = _roots.keep(value_31(value_26, value_28, value_30))
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            def value_40():
                                def invoke():
                                    return unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_95c3c7f504(state)
                                def clone():
                                    return value_40()
                                return _Function(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_95c3c7f504, invoke, clone, state._function_code(unit_8971d3305883.fn_t2p_rt_browser_replay_ts_t2p_static_fn_9_95c3c7f504), (state, ))
                            value_41 = _roots.keep(value_40())
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l24998_0d2a8eeae0_6.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l24999_83effd1095_7.get()
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18(state, value_18, value_20, value_22, value_24, value_39, value_42, value_44, value_46)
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
                    except _Thrown as value_15:
                        raise
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l25002_1b022867bb_47 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_49 = local_t2p_l25002_1b022867bb_47
                                            value_50 = local_t2p_l25001_f61850b574_12.get()
                                            if value_50 is None:
                                                raise PortableFault(1, None)
                                            value_51 = value_50.get()
                                            value_52 = len(value_51.cells)
                                            value_53 = int(value_52) & ((1 << 64) - 1)
                                            value_54 = float(value_53)
                                            value_55 = value_49 < value_54
                                            value_56 = value_55
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_56:
                                            break
                                        try:
                                            def value_57():
                                                nonlocal local_t2p_l25002_1b022867bb_47
                                                with _roots.heap.statement_context:
                                                    value_58 = local_t2p_l25001_f61850b574_12.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58.get()
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = local_t2p_l25002_1b022867bb_47
                                                    value_61 = value_60
                                                    if math.isnan(value_61):
                                                        value_61 = 0
                                                    elif math.isinf(value_61):
                                                        value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                                    else:
                                                        value_61 = int(value_61)
                                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                                    if value_62 < 0 or value_62 >= len(value_59.cells):
                                                        raise PortableFault(1, None)
                                                    value_63 = value_59.cells[value_62].get()
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadReti_a1835d5de6(state, value_64)
                                            value_57()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_66():
                                                nonlocal local_t2p_l25002_1b022867bb_47
                                                try:
                                                    value_67 = local_t2p_l25002_1b022867bb_47
                                                    value_68 = value_67 + 1.0
                                                    local_t2p_l25002_1b022867bb_47 = value_68
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_66()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_bb3bdef52c = False
def fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_bb3bdef52c(state, local_t2p_l25106_ee92c1410a_0, local_t2p_l25107_2030b5a1d7_1, local_t2p_l25108_db98910caa_2) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_bb3bdef52c"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_bb3bdef52c, unit_302496467c1c, unit_5194114b9483, unit_7c4329879645, unit_b534c5afe96c, unit_c5355aa02fa6, unit_cc821871b314
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_bb3bdef52c:
        from pcc_js.runtime.units.runtime_source import host_clock_f78a409b2f as unit_302496467c1c
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_bb3bdef52c = True
    with state._heap.frame(state, (local_t2p_l25106_ee92c1410a_0, local_t2p_l25107_2030b5a1d7_1, local_t2p_l25108_db98910caa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l25106_ee92c1410a_0.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                local_t2p_l25109_3a8551e4d8_6 = value_6
                _roots.scopes[-1].append(local_t2p_l25109_3a8551e4d8_6)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                local_t2p_l25110_5a25413861_8 = value_8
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
                value_10 = local_t2p_l25109_3a8551e4d8_6
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                local_t2p_l25111_fb7ee1f7c7_16 = value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_18 = local_t2p_l25108_db98910caa_2.get()
                value_19 = not (value_18)
                value_20 = value_19
                if not value_19:
                    value_21 = local_t2p_l25109_3a8551e4d8_6
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    value_23 = (value_22._fields[13].get() if value_22._addressed & (1 << 13) else value_22._fields[13])
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    value_25 = (value_24._fields[3].get() if value_24._addressed & (1 << 3) else value_24._fields[3])
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    value_27 = len(value_26.cells)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_29 != 0.0
                    value_20 = value_30
                value_31 = value_20
                if not value_20:
                    value_32 = local_t2p_l25109_3a8551e4d8_6
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    value_34 = (value_33._fields[15].get() if value_33._addressed & (1 << 15) else value_33._fields[15])
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    value_38 = len(value_37.cells)
                    value_39 = int(value_38) & ((1 << 64) - 1)
                    value_40 = float(value_39)
                    value_41 = value_40 != 0.0
                    value_31 = value_41
                local_t2p_l25112_6f48156dd5_41 = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l25107_2030b5a1d7_1.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.invoke()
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
                value_45 = local_t2p_l25109_3a8551e4d8_6
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _stmt_stack[-1].append(value_46)
                value_47 = (value_46._fields[13].get() if value_46._addressed & (1 << 13) else value_46._fields[13])
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_48)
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
                try:
                    local_t2p_l25113_de549b2e5b_49 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_51 = local_t2p_l25113_de549b2e5b_49
                            value_52 = value_51 < 48.0
                            value_53 = value_52
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_53:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l25109_3a8551e4d8_6
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[10].get() if value_55._addressed & (1 << 10) else value_55._fields[10])
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserSelecti_ffe7f1f0af(state, value_57)
                                value_59 = not (value_58)
                                value_60 = value_59
                                if value_59:
                                    value_61 = local_t2p_l25106_ee92c1410a_0.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316(state, value_62)
                                    value_64 = not (value_63)
                                    value_60 = value_64
                                value_65 = value_60
                                if value_60:
                                    value_66 = local_t2p_l25106_ee92c1410a_0.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, value_67)
                                    value_69 = not (value_68)
                                    value_65 = value_69
                                value_70 = value_65
                                if value_65:
                                    value_71 = local_t2p_l25109_3a8551e4d8_6
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = (value_72._fields[13].get() if value_72._addressed & (1 << 13) else value_72._fields[13])
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_31040d44e5(state, value_74)
                                    value_76 = not (value_75)
                                    value_70 = value_76
                                if value_70:
                                    with _roots.heap.statement_context:
                                        raise _Break()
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
                                local_t2p_l25112_6f48156dd5_41 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l25109_3a8551e4d8_6
                                if value_77 is None:
                                    raise PortableFault(1, None)
                                value_78 = value_77.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = (value_78._fields[13].get() if value_78._addressed & (1 << 13) else value_78._fields[13])
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_80)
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
                                value_82 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                                value_83 = local_t2p_l25110_5a25413861_8
                                value_84 = value_82 - value_83
                                if 60.0 == 0.0:
                                    value_85 = float('nan') if 1000.0 == 0.0 or math.isnan(1000.0) else math.copysign(float('inf'), 1000.0 * math.copysign(1.0, 60.0))
                                else:
                                    value_85 = 1000.0 / 60.0
                                value_86 = value_84 >= value_85
                                if value_86:
                                    with _roots.heap.statement_context:
                                        raise _Break()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_87 = local_t2p_l25113_de549b2e5b_49
                                value_88 = value_87 + 1.0
                                local_t2p_l25113_de549b2e5b_49 = value_88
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
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l25109_3a8551e4d8_6
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de(state, value_90)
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
                value_92 = local_t2p_l25109_3a8551e4d8_6
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = (value_93._fields[13].get() if value_93._addressed & (1 << 13) else value_93._fields[13])
                _stmt_stack[-1].append(value_94)
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _stmt_stack[-1].append(value_95)
                value_96 = (value_95._fields[3].get() if value_95._addressed & (1 << 3) else value_95._fields[3])
                _stmt_stack[-1].append(value_96)
                if value_96 is None:
                    raise PortableFault(1, None)
                value_97 = value_96.get()
                _stmt_stack[-1].append(value_97)
                value_98 = len(value_97.cells)
                value_99 = int(value_98) & ((1 << 64) - 1)
                value_100 = float(value_99)
                value_101 = value_100 > 0.0
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l25109_3a8551e4d8_6
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = (value_103._fields[13].get() if value_103._addressed & (1 << 13) else value_103._fields[13])
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l25109_3a8551e4d8_6
                        if value_106 is None:
                            raise PortableFault(1, None)
                        value_107 = value_106.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = (value_107._fields[11].get() if value_107._addressed & (1 << 11) else value_107._fields[11])
                        _stmt_stack[-1].append(value_108)
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = (value_109._fields[6].get() if value_109._addressed & (1 << 6) else value_109._fields[6])
                        _stmt_stack[-1].append(value_110)
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110.invoke()
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, value_105, value_112)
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
                value_114 = local_t2p_l25109_3a8551e4d8_6
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_jsBrows_1004d5fc57(state, value_115)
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
                value_117 = local_t2p_l25109_3a8551e4d8_6
                if value_117 is None:
                    raise PortableFault(1, None)
                value_118 = value_117.get()
                _stmt_stack[-1].append(value_118)
                value_119 = (value_118._fields[13].get() if value_118._addressed & (1 << 13) else value_118._fields[13])
                _stmt_stack[-1].append(value_119)
                if value_119 is None:
                    raise PortableFault(1, None)
                value_120 = value_119.get()
                _stmt_stack[-1].append(value_120)
                value_121 = (value_120._fields[1].get() if value_120._addressed & (1 << 1) else value_120._fields[1])
                _stmt_stack[-1].append(value_121)
                if value_121 is None:
                    raise PortableFault(1, None)
                value_122 = value_121.get()
                _stmt_stack[-1].append(value_122)
                value_123 = len(value_122.cells)
                value_124 = int(value_123) & ((1 << 64) - 1)
                value_125 = float(value_124)
                value_126 = value_125 > 0.0
                if value_126:
                    _stmt_stack.append([])
                    try:
                        if 60.0 == 0.0:
                            value_127 = float('nan') if 1000.0 == 0.0 or math.isnan(1000.0) else math.copysign(float('inf'), 1000.0 * math.copysign(1.0, 60.0))
                        else:
                            value_127 = 1000.0 / 60.0
                        value_128 = unit_302496467c1c.fn_t2p_rt_host_clock_ts_hostElapsedMillisec_232e19e0ba(state)
                        value_129 = local_t2p_l25110_5a25413861_8
                        value_130 = value_128 - value_129
                        value_131 = value_127 - value_130
                        local_t2p_l25114_68e322e94e_131 = value_131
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
                        value_133 = local_t2p_l25112_6f48156dd5_41
                        value_134 = not (value_133)
                        value_135 = value_134
                        if value_134:
                            value_136 = local_t2p_l25109_3a8551e4d8_6
                            if value_136 is None:
                                raise PortableFault(1, None)
                            value_137 = value_136.get()
                            value_138 = (value_137._fields[13].get() if value_137._addressed & (1 << 13) else value_137._fields[13])
                            if value_138 is None:
                                raise PortableFault(1, None)
                            value_139 = value_138.get()
                            value_140 = (value_139._fields[3].get() if value_139._addressed & (1 << 3) else value_139._fields[3])
                            if value_140 is None:
                                raise PortableFault(1, None)
                            value_141 = value_140.get()
                            value_142 = len(value_141.cells)
                            value_143 = int(value_142) & ((1 << 64) - 1)
                            value_144 = float(value_143)
                            value_145 = value_144 == 0.0
                            value_135 = value_145
                        value_146 = value_135
                        if value_135:
                            value_147 = local_t2p_l25111_fb7ee1f7c7_16
                            value_148 = local_t2p_l25109_3a8551e4d8_6
                            if value_148 is None:
                                raise PortableFault(1, None)
                            value_149 = value_148.get()
                            value_150 = (value_149._fields[1].get() if value_149._addressed & (1 << 1) else value_149._fields[1])
                            if value_150 is None:
                                raise PortableFault(1, None)
                            value_151 = value_150.get()
                            value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                            if value_152 is None:
                                raise PortableFault(1, None)
                            value_153 = value_152.get()
                            value_154 = (value_153._fields[4].get() if value_153._addressed & (1 << 4) else value_153._fields[4])
                            value_155 = value_147 == value_154
                            value_146 = value_155
                        local_t2p_l25115_3071c93622_155 = value_146
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l25109_3a8551e4d8_6
                        if value_157 is None:
                            raise PortableFault(1, None)
                        value_158 = value_157.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = (value_158._fields[13].get() if value_158._addressed & (1 << 13) else value_158._fields[13])
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = local_t2p_l25115_3071c93622_155
                        value_162 = value_161
                        if value_161:
                            value_163 = local_t2p_l25114_68e322e94e_131
                            value_164 = value_163 > 0.0
                            value_162 = value_164
                        if value_162:
                            value_166 = local_t2p_l25114_68e322e94e_131
                            value_165 = value_166
                        else:
                            value_165 = 0.0
                        value_167 = _Cell(value_165)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_160, value_167)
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
                value_169 = local_t2p_l25109_3a8551e4d8_6
                if value_169 is None:
                    raise PortableFault(1, None)
                value_170 = value_169.get()
                _stmt_stack[-1].append(value_170)
                value_171 = (value_170._fields[13].get() if value_170._addressed & (1 << 13) else value_170._fields[13])
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_172)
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

_linked_fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b = False
def fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b(state, local_t2p_l25169_ef3987bda1_0, local_t2p_l25170_fa24aaf6e0_1, local_t2p_l25171_197f7675e5_2, local_t2p_l25172_6528c41d99_3):
    "Generated function: fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b"
    global _linked_fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b, unit_767dd32693a4, unit_8be6cf453c95, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b = True
    with state._heap.frame(state, (local_t2p_l25169_ef3987bda1_0, local_t2p_l25170_fa24aaf6e0_1, local_t2p_l25171_197f7675e5_2, local_t2p_l25172_6528c41d99_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("/dev/stdin")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(0.0)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("r")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_5, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l25173_d502472f84_8 = value_8
                _roots.scopes[-1].append(local_t2p_l25173_d502472f84_8)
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
                value_10 = local_t2p_l25173_d502472f84_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = value_12 != ""
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: native text measurement unavailable")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
                        _stmt_stack[-1].append(value_15)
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
                                value_16 = _Vector([], 0)
                                local_t2p_l25174_2f58230e36_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l25174_2f58230e36_16)
                            value_19 = value_18
                        raise _Return(value_19)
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
                        value_20 = local_t2p_l25173_d502472f84_8
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        value_22 = (value_21._fields[9].get() if value_21._addressed & (1 << 9) else value_21._fields[9])
                        value_23 = local_t2p_l25173_d502472f84_8
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        value_25 = (value_24._fields[10].get() if value_24._addressed & (1 << 10) else value_24._fields[10])
                        value_26 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_22, value_25)
                        local_t2p_l25175_e073d02f10_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l25175_e073d02f10_26)
                    value_29 = value_28
                local_t2p_l25176_c52aad2a88_29 = value_29
                _roots.scopes[-1].append(local_t2p_l25176_c52aad2a88_29)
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
                value_31 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_33 = local_t2p_l25169_ef3987bda1_0.get()
                                    local_t2p_l25177_47db0097f4_33 = value_33
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = local_t2p_l25177_47db0097f4_33
                                value_36 = value_35 == 0.0
                                if value_36:
                                    value_37 = "0"
                                else:
                                    value_38 = local_t2p_l25177_47db0097f4_33
                                    value_39 = _roots.keep(_t2p_float_text(value_38, 64, "Decimal"))
                                    value_37 = value_39
                                value_40 = _roots.keep(value_37)
                            value_41 = "T2_BROWSER_RANGE " + value_40
                            value_42 = value_41 + " "
                            with _roots.heap.scope_context:
                                try:
                                    value_43 = local_t2p_l25170_fa24aaf6e0_1.get()
                                    local_t2p_l25178_7969c09d20_43 = value_43
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l25178_7969c09d20_43
                                value_46 = value_45 == 0.0
                                if value_46:
                                    value_47 = "0"
                                else:
                                    value_48 = local_t2p_l25178_7969c09d20_43
                                    value_49 = _roots.keep(_t2p_float_text(value_48, 64, "Decimal"))
                                    value_47 = value_49
                                value_50 = _roots.keep(value_47)
                            value_51 = value_42 + value_50
                            value_52 = value_51 + " "
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = local_t2p_l25171_197f7675e5_2.get()
                                    local_t2p_l25179_addfb42cee_53 = value_53
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_55 = local_t2p_l25179_addfb42cee_53
                                value_56 = value_55 == 0.0
                                if value_56:
                                    value_57 = "0"
                                else:
                                    value_58 = local_t2p_l25179_addfb42cee_53
                                    value_59 = _roots.keep(_t2p_float_text(value_58, 64, "Decimal"))
                                    value_57 = value_59
                                value_60 = _roots.keep(value_57)
                            value_61 = value_52 + value_60
                            value_62 = value_61 + " "
                            with _roots.heap.scope_context:
                                try:
                                    value_63 = local_t2p_l25172_6528c41d99_3.get()
                                    local_t2p_l25180_c7d1b46dbf_63 = value_63
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_65 = local_t2p_l25180_c7d1b46dbf_63
                                value_66 = value_65 == 0.0
                                if value_66:
                                    value_67 = "0"
                                else:
                                    value_68 = local_t2p_l25180_c7d1b46dbf_63
                                    value_69 = _roots.keep(_t2p_float_text(value_68, 64, "Decimal"))
                                    value_67 = value_69
                                value_70 = _roots.keep(value_67)
                            value_71 = value_62 + value_70
                            value_72 = _roots.keep(value_71)
                            sys.stdout.write(" ".join([value_72]) + "\n")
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
                            value_73 = local_t2p_l25176_c52aad2a88_29
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(32.0)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_74, value_75)
                            _stmt_stack[-1].append(value_76)
                            raise _Return(value_76)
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
                    except _Thrown as value_32:
                        raise
                except BaseException as value_32:
                    value_31 = value_32
                if not isinstance(value_31, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_31):
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l25176_c52aad2a88_29
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_78)
                                _stmt_stack[-1].append(value_79)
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
                    except BaseException as value_32:
                        value_31 = value_32
                if value_31 is not None:
                    raise value_31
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

_linked_fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7 = False
def fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7(state, local_t2p_l25196_05bb18a419_0) -> str:
    "Generated function: fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7"
    global _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_documentDescrip_2914c13fc7 = True
    with state._heap.frame(state, (local_t2p_l25196_05bb18a419_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l25196_05bb18a419_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l25197_6ffb6b8e65_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l25197_6ffb6b8e65_5)
                    value_8 = value_7
                local_t2p_l25198_375dc11189_8 = value_8
                _roots.scopes[-1].append(local_t2p_l25198_375dc11189_8)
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
                value_10 = local_t2p_l25198_375dc11189_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 < 1.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l25198_375dc11189_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = len(value_18.cells)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    value_21 = float(value_20)
                    value_22 = value_21 > 6.0
                    value_16 = value_22
                value_23 = value_16
                if not value_16:
                    value_24 = local_t2p_l25198_375dc11189_8
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 0.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_28 = value_25.cells[value_27].get()
                    value_29 = value_28 == 48.0
                    value_23 = value_29
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("t2p: invalid desktop descriptor")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_30)
                        _stmt_stack[-1].append(value_31)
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
                local_t2p_l25199_f1802650f5_31 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l25200_350dbf395e_32 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_34 = local_t2p_l25200_350dbf395e_32
                            value_35 = local_t2p_l25198_375dc11189_8
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_34 < value_39
                            value_41 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_41:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_42 = local_t2p_l25198_375dc11189_8
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l25200_350dbf395e_32
                                value_45 = value_44
                                if math.isnan(value_45):
                                    value_45 = 0
                                elif math.isinf(value_45):
                                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                else:
                                    value_45 = int(value_45)
                                value_46 = int(value_45) & ((1 << 64) - 1)
                                if value_46 < 0 or value_46 >= len(value_43.cells):
                                    raise PortableFault(1, None)
                                value_47 = value_43.cells[value_46].get()
                                value_48 = value_47 < 48.0
                                value_49 = value_48
                                if not value_48:
                                    value_50 = local_t2p_l25198_375dc11189_8
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l25200_350dbf395e_32
                                    value_53 = value_52
                                    if math.isnan(value_53):
                                        value_53 = 0
                                    elif math.isinf(value_53):
                                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                    else:
                                        value_53 = int(value_53)
                                    value_54 = int(value_53) & ((1 << 64) - 1)
                                    if value_54 < 0 or value_54 >= len(value_51.cells):
                                        raise PortableFault(1, None)
                                    value_55 = value_51.cells[value_54].get()
                                    value_56 = value_55 > 57.0
                                    value_49 = value_56
                                if value_49:
                                    with _roots.heap.statement_context:
                                        value_57 = _Cell("t2p: invalid desktop descriptor")
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_57)
                                        _stmt_stack[-1].append(value_58)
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
                                value_59 = local_t2p_l25199_f1802650f5_31
                                value_60 = value_59 * 10.0
                                value_61 = local_t2p_l25198_375dc11189_8
                                if value_61 is None:
                                    raise PortableFault(1, None)
                                value_62 = value_61.get()
                                value_63 = local_t2p_l25200_350dbf395e_32
                                value_64 = value_63
                                if math.isnan(value_64):
                                    value_64 = 0
                                elif math.isinf(value_64):
                                    value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                else:
                                    value_64 = int(value_64)
                                value_65 = int(value_64) & ((1 << 64) - 1)
                                if value_65 < 0 or value_65 >= len(value_62.cells):
                                    raise PortableFault(1, None)
                                value_66 = value_62.cells[value_65].get()
                                value_67 = value_60 + value_66
                                value_68 = value_67 - 48.0
                                local_t2p_l25199_f1802650f5_31 = value_68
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
                                value_69 = local_t2p_l25200_350dbf395e_32
                                value_70 = value_69 + 1.0
                                local_t2p_l25200_350dbf395e_32 = value_70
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
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l25199_f1802650f5_31
                value_72 = value_71 < 3.0
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = _Cell("t2p: standard streams cannot carry desktop requests")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_73)
                        _stmt_stack[-1].append(value_74)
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
                value_75 = local_t2p_l25196_05bb18a419_0.get()
                value_76 = "/dev/fd/" + value_75
                return value_76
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_2a93095426(state, local_t2p_l25239_8977d2a572_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_2a93095426"
    with state._heap.frame(state, (local_t2p_l25239_8977d2a572_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_55af15c361(state, local_t2p_l25241_55460aee9f_0) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_55af15c361"
    with state._heap.frame(state, (local_t2p_l25241_55460aee9f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5(state, local_t2p_l25393_3a07c29383_0, local_t2p_l25394_7280f16093_1, local_t2p_l25395_9987949249_2, local_t2p_l25396_e22e8ba113_3, local_t2p_l25397_99bdc56032_4, local_t2p_l25398_68741cfa1b_5, local_t2p_l25399_e7b57b4f9c_6, local_t2p_l25400_515d200daa_7, local_t2p_l25401_268cfea4a1_8):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5, unit_0090fdfaaad8, unit_978244ecfe9e, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f3e448c5f5 = True
    with state._heap.frame(state, (local_t2p_l25393_3a07c29383_0, local_t2p_l25394_7280f16093_1, local_t2p_l25395_9987949249_2, local_t2p_l25396_e22e8ba113_3, local_t2p_l25397_99bdc56032_4, local_t2p_l25398_68741cfa1b_5, local_t2p_l25399_e7b57b4f9c_6, local_t2p_l25400_515d200daa_7, local_t2p_l25401_268cfea4a1_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l25401_268cfea4a1_8.get()
                value_11 = value_10 < 0.0
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l25401_268cfea4a1_8.get()
                    value_14 = local_t2p_l25395_9987949249_2.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                    _stmt_stack[-1].append(value_16)
                    if value_16 is None:
                        raise PortableFault(1, None)
                    value_17 = value_16.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = len(value_17.cells)
                    value_19 = int(value_18) & ((1 << 64) - 1)
                    value_20 = float(value_19)
                    value_21 = value_13 >= value_20
                    value_12 = value_21
                value_22 = value_12
                if not value_12:
                    value_23 = local_t2p_l25393_3a07c29383_0.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = (value_24._fields[13].get() if value_24._addressed & (1 << 13) else value_24._fields[13])
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[7].get() if value_26._addressed & (1 << 7) else value_26._fields[7])
                    value_22 = value_27
                if value_22:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Vector([], 0)
                                local_t2p_l25402_2c22b86489_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l25402_2c22b86489_28)
                            value_31 = value_30
                        _roots.operands[0].append(value_31)
                        return value_31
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
                value_32 = local_t2p_l25397_99bdc56032_4.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = local_t2p_l25395_9987949249_2.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[4].get() if value_35._addressed & (1 << 4) else value_35._fields[4])
                value_37 = value_33 != value_36
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l25400_515d200daa_7.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.invoke()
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
                    local_t2p_l25403_636ea8dd53_39 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_41 = local_t2p_l25403_636ea8dd53_39
                            value_42 = local_t2p_l25398_68741cfa1b_5.get()
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = len(value_44.cells)
                            value_46 = int(value_45) & ((1 << 64) - 1)
                            value_47 = float(value_46)
                            value_48 = value_41 < value_47
                            value_49 = value_48
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_49:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_50 = local_t2p_l25398_68741cfa1b_5.get()
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l25403_636ea8dd53_39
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
                                value_56 = value_52.cells[value_55].get()
                                value_57 = local_t2p_l25401_268cfea4a1_8.get()
                                value_58 = value_56 == value_57
                                if value_58:
                                    with _roots.heap.statement_context:
                                        def value_59():
                                            nonlocal local_t2p_l25403_636ea8dd53_39
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_60 = local_t2p_l25399_e7b57b4f9c_6.get()
                                                    if value_60 is None:
                                                        raise PortableFault(1, None)
                                                    value_61 = value_60.get()
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    value_63 = local_t2p_l25403_636ea8dd53_39
                                                    value_64 = value_63
                                                    if math.isnan(value_64):
                                                        value_64 = 0
                                                    elif math.isinf(value_64):
                                                        value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                    else:
                                                        value_64 = int(value_64)
                                                    value_65 = int(value_64) & ((1 << 64) - 1)
                                                    if value_65 < 0 or value_65 >= len(value_62.cells):
                                                        raise PortableFault(1, None)
                                                    value_66 = value_62.cells[value_65].get()
                                                    value_67 = _Cell(value_66)
                                                    value_68 = _Vector([value_67], 1)
                                                    local_t2p_l25404_105a8a9df8_68 = _roots.bind(_Cell(value_68))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_70 = _roots.keep(local_t2p_l25404_105a8a9df8_68)
                                                value_71 = value_70
                                            return value_71
                                        value_72 = _roots.keep(value_59())
                                        _roots.operands[0].append(value_72)
                                        return value_72
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_73 = local_t2p_l25403_636ea8dd53_39
                                value_74 = value_73 + 1.0
                                local_t2p_l25403_636ea8dd53_39 = value_74
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l25394_7280f16093_1.get()
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l25396_e22e8ba113_3.get()
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                value_78 = local_t2p_l25401_268cfea4a1_8.get()
                if value_75 is None:
                    raise PortableFault(1, None)
                value_79 = value_75.invoke(value_77, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l25405_03235db269_79 = value_79
                _roots.scopes[-1].append(local_t2p_l25405_03235db269_79)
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
                value_81 = local_t2p_l25405_03235db269_79
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = len(value_82.cells)
                value_84 = int(value_83) & ((1 << 64) - 1)
                value_85 = float(value_84)
                value_86 = value_85 != 64.0
                value_87 = value_86
                if not value_86:
                    value_88 = local_t2p_l25405_03235db269_79
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = _Cell(0.0)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_89, value_90)
                    value_92 = local_t2p_l25396_e22e8ba113_3.get()
                    _stmt_stack[-1].append(value_92)
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92.get()
                    value_94 = value_91 != value_93
                    value_87 = value_94
                value_95 = value_87
                if not value_87:
                    value_96 = local_t2p_l25405_03235db269_79
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell(4.0)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_97, value_98)
                    value_100 = local_t2p_l25401_268cfea4a1_8.get()
                    value_101 = value_99 != value_100
                    value_95 = value_101
                if value_95:
                    _stmt_stack.append([])
                    try:
                        value_102 = _Cell("t2p: invalid native document box reply")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_102)
                        _stmt_stack[-1].append(value_103)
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
                                value_104 = _Vector([], 0)
                                local_t2p_l25406_97e5ecbb8c_104 = _roots.bind(_Cell(value_104))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_106 = _roots.keep(local_t2p_l25406_97e5ecbb8c_104)
                            value_107 = value_106
                        _roots.operands[0].append(value_107)
                        return value_107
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
                        value_108 = _Vector([], 0)
                        local_t2p_l25407_cff8c5f973_108 = _roots.bind(_Cell(value_108))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = _roots.keep(local_t2p_l25407_cff8c5f973_108)
                    value_111 = value_110
                local_t2p_l25408_b0f5d4aee9_111 = value_111
                _roots.scopes[-1].append(local_t2p_l25408_b0f5d4aee9_111)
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
                try:
                    local_t2p_l25409_287c08e89c_112 = 8.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_114 = local_t2p_l25409_287c08e89c_112
                            value_115 = value_114 < 64.0
                            value_116 = value_115
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_116:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l25405_03235db269_79
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = local_t2p_l25409_287c08e89c_112
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_118, value_120)
                                local_t2p_l25410_61800a51e7_121 = value_121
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
                                value_123 = local_t2p_l25410_61800a51e7_121
                                value_124 = value_123 >= 2147483648.0
                                if value_124:
                                    value_126 = local_t2p_l25410_61800a51e7_121
                                    value_127 = value_126 - 4294967296.0
                                    value_125 = value_127
                                else:
                                    value_128 = local_t2p_l25410_61800a51e7_121
                                    value_125 = value_128
                                if 64.0 == 0.0:
                                    value_129 = float('nan') if value_125 == 0.0 or math.isnan(value_125) else math.copysign(float('inf'), value_125 * math.copysign(1.0, 64.0))
                                else:
                                    value_129 = value_125 / 64.0
                                local_t2p_l25411_12d088efa3_129 = value_129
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
                                value_131 = local_t2p_l25409_287c08e89c_112
                                value_132 = value_131 >= 16.0
                                value_133 = value_132
                                if value_132:
                                    value_134 = local_t2p_l25411_12d088efa3_129
                                    value_135 = value_134 < 0.0
                                    value_133 = value_135
                                if value_133:
                                    with _roots.heap.statement_context:
                                        value_136 = _Cell("t2p: negative native box dimension")
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_136)
                                        _stmt_stack[-1].append(value_137)
                                    with _roots.heap.statement_context:
                                        def value_138():
                                            nonlocal local_t2p_l25409_287c08e89c_112, local_t2p_l25410_61800a51e7_121, local_t2p_l25411_12d088efa3_129
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_139 = _Vector([], 0)
                                                    local_t2p_l25412_7fc9210afb_139 = _roots.bind(_Cell(value_139))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_141 = _roots.keep(local_t2p_l25412_7fc9210afb_139)
                                                value_142 = value_141
                                            return value_142
                                        value_143 = _roots.keep(value_138())
                                        _roots.operands[0].append(value_143)
                                        return value_143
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
                                value_144 = local_t2p_l25408_b0f5d4aee9_111
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_145 = value_144.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l25411_12d088efa3_129
                                value_147 = value_145.capacity
                                try:
                                    value_145.cells.append(_Cell(value_146))
                                    value_148 = len(value_145.cells)
                                    value_145.capacity = value_147 if value_148 <= value_147 else max(value_148, max(1, value_147 * 2))
                                    if value_145.capacity != value_147:
                                        value_145.owner = object()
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_149 = local_t2p_l25409_287c08e89c_112
                                value_150 = value_149 + 4.0
                                local_t2p_l25409_287c08e89c_112 = value_150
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
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l25408_b0f5d4aee9_111
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                _stmt_stack[-1].append(value_152)
                value_153 = 13.0
                if math.isnan(value_153):
                    value_153 = 0
                elif math.isinf(value_153):
                    value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                else:
                    value_153 = int(value_153)
                value_154 = int(value_153) & ((1 << 64) - 1)
                if value_154 < 0 or value_154 >= len(value_152.cells):
                    raise PortableFault(1, None)
                value_155 = value_152.cells[value_154].get()
                value_156 = value_155 <= 0.0
                if value_156:
                    _stmt_stack.append([])
                    try:
                        value_157 = _Cell("t2p: native document requires a positive pixel scale")
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_157)
                        _stmt_stack[-1].append(value_158)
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
                                value_159 = _Vector([], 0)
                                local_t2p_l25413_b40f3ea04e_159 = _roots.bind(_Cell(value_159))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_161 = _roots.keep(local_t2p_l25413_b40f3ea04e_159)
                            value_162 = value_161
                        _roots.operands[0].append(value_162)
                        return value_162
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
                value_163 = local_t2p_l25408_b0f5d4aee9_111
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                value_165 = 8.0
                if math.isnan(value_165):
                    value_165 = 0
                elif math.isinf(value_165):
                    value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                else:
                    value_165 = int(value_165)
                value_166 = int(value_165) & ((1 << 64) - 1)
                if value_166 < 0 or value_166 >= len(value_164.cells):
                    raise PortableFault(1, None)
                value_167 = value_164.cells[value_166].get()
                value_168 = local_t2p_l25408_b0f5d4aee9_111
                if value_168 is None:
                    raise PortableFault(1, None)
                value_169 = value_168.get()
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
                value_172 = value_169.cells[value_171].get()
                value_173 = value_167 * value_172
                value_174 = value_173 + 0.5
                local_t2p_l25414_a2f86b8591_174 = value_174
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_176 = local_t2p_l25408_b0f5d4aee9_111
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                value_178 = 9.0
                if math.isnan(value_178):
                    value_178 = 0
                elif math.isinf(value_178):
                    value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                else:
                    value_178 = int(value_178)
                value_179 = int(value_178) & ((1 << 64) - 1)
                if value_179 < 0 or value_179 >= len(value_177.cells):
                    raise PortableFault(1, None)
                value_180 = value_177.cells[value_179].get()
                value_181 = local_t2p_l25408_b0f5d4aee9_111
                if value_181 is None:
                    raise PortableFault(1, None)
                value_182 = value_181.get()
                value_183 = 13.0
                if math.isnan(value_183):
                    value_183 = 0
                elif math.isinf(value_183):
                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                else:
                    value_183 = int(value_183)
                value_184 = int(value_183) & ((1 << 64) - 1)
                if value_184 < 0 or value_184 >= len(value_182.cells):
                    raise PortableFault(1, None)
                value_185 = value_182.cells[value_184].get()
                value_186 = value_180 * value_185
                value_187 = value_186 + 0.5
                local_t2p_l25415_dca22a90c4_187 = value_187
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_189 = local_t2p_l25408_b0f5d4aee9_111
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.get()
                        value_191 = 0.0
                        if math.isnan(value_191):
                            value_191 = 0
                        elif math.isinf(value_191):
                            value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                        else:
                            value_191 = int(value_191)
                        value_192 = int(value_191) & ((1 << 64) - 1)
                        if value_192 < 0 or value_192 >= len(value_190.cells):
                            raise PortableFault(1, None)
                        value_193 = value_190.cells[value_192].get()
                        value_194 = local_t2p_l25408_b0f5d4aee9_111
                        if value_194 is None:
                            raise PortableFault(1, None)
                        value_195 = value_194.get()
                        value_196 = 1.0
                        if math.isnan(value_196):
                            value_196 = 0
                        elif math.isinf(value_196):
                            value_196 = ((1 << 64) - 1) if value_196 > 0 else 0
                        else:
                            value_196 = int(value_196)
                        value_197 = int(value_196) & ((1 << 64) - 1)
                        if value_197 < 0 or value_197 >= len(value_195.cells):
                            raise PortableFault(1, None)
                        value_198 = value_195.cells[value_197].get()
                        value_199 = local_t2p_l25408_b0f5d4aee9_111
                        if value_199 is None:
                            raise PortableFault(1, None)
                        value_200 = value_199.get()
                        value_201 = 2.0
                        if math.isnan(value_201):
                            value_201 = 0
                        elif math.isinf(value_201):
                            value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                        else:
                            value_201 = int(value_201)
                        value_202 = int(value_201) & ((1 << 64) - 1)
                        if value_202 < 0 or value_202 >= len(value_200.cells):
                            raise PortableFault(1, None)
                        value_203 = value_200.cells[value_202].get()
                        value_204 = local_t2p_l25408_b0f5d4aee9_111
                        if value_204 is None:
                            raise PortableFault(1, None)
                        value_205 = value_204.get()
                        value_206 = 3.0
                        if math.isnan(value_206):
                            value_206 = 0
                        elif math.isinf(value_206):
                            value_206 = ((1 << 64) - 1) if value_206 > 0 else 0
                        else:
                            value_206 = int(value_206)
                        value_207 = int(value_206) & ((1 << 64) - 1)
                        if value_207 < 0 or value_207 >= len(value_205.cells):
                            raise PortableFault(1, None)
                        value_208 = value_205.cells[value_207].get()
                        value_209 = local_t2p_l25408_b0f5d4aee9_111
                        if value_209 is None:
                            raise PortableFault(1, None)
                        value_210 = value_209.get()
                        value_211 = 4.0
                        if math.isnan(value_211):
                            value_211 = 0
                        elif math.isinf(value_211):
                            value_211 = ((1 << 64) - 1) if value_211 > 0 else 0
                        else:
                            value_211 = int(value_211)
                        value_212 = int(value_211) & ((1 << 64) - 1)
                        if value_212 < 0 or value_212 >= len(value_210.cells):
                            raise PortableFault(1, None)
                        value_213 = value_210.cells[value_212].get()
                        value_214 = local_t2p_l25408_b0f5d4aee9_111
                        if value_214 is None:
                            raise PortableFault(1, None)
                        value_215 = value_214.get()
                        value_216 = 5.0
                        if math.isnan(value_216):
                            value_216 = 0
                        elif math.isinf(value_216):
                            value_216 = ((1 << 64) - 1) if value_216 > 0 else 0
                        else:
                            value_216 = int(value_216)
                        value_217 = int(value_216) & ((1 << 64) - 1)
                        if value_217 < 0 or value_217 >= len(value_215.cells):
                            raise PortableFault(1, None)
                        value_218 = value_215.cells[value_217].get()
                        value_219 = local_t2p_l25408_b0f5d4aee9_111
                        if value_219 is None:
                            raise PortableFault(1, None)
                        value_220 = value_219.get()
                        value_221 = 6.0
                        if math.isnan(value_221):
                            value_221 = 0
                        elif math.isinf(value_221):
                            value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                        else:
                            value_221 = int(value_221)
                        value_222 = int(value_221) & ((1 << 64) - 1)
                        if value_222 < 0 or value_222 >= len(value_220.cells):
                            raise PortableFault(1, None)
                        value_223 = value_220.cells[value_222].get()
                        value_224 = local_t2p_l25408_b0f5d4aee9_111
                        if value_224 is None:
                            raise PortableFault(1, None)
                        value_225 = value_224.get()
                        value_226 = 7.0
                        if math.isnan(value_226):
                            value_226 = 0
                        elif math.isinf(value_226):
                            value_226 = ((1 << 64) - 1) if value_226 > 0 else 0
                        else:
                            value_226 = int(value_226)
                        value_227 = int(value_226) & ((1 << 64) - 1)
                        if value_227 < 0 or value_227 >= len(value_225.cells):
                            raise PortableFault(1, None)
                        value_228 = value_225.cells[value_227].get()
                        value_229 = local_t2p_l25408_b0f5d4aee9_111
                        if value_229 is None:
                            raise PortableFault(1, None)
                        value_230 = value_229.get()
                        value_231 = 8.0
                        if math.isnan(value_231):
                            value_231 = 0
                        elif math.isinf(value_231):
                            value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                        else:
                            value_231 = int(value_231)
                        value_232 = int(value_231) & ((1 << 64) - 1)
                        if value_232 < 0 or value_232 >= len(value_230.cells):
                            raise PortableFault(1, None)
                        value_233 = value_230.cells[value_232].get()
                        value_234 = local_t2p_l25408_b0f5d4aee9_111
                        if value_234 is None:
                            raise PortableFault(1, None)
                        value_235 = value_234.get()
                        value_236 = 9.0
                        if math.isnan(value_236):
                            value_236 = 0
                        elif math.isinf(value_236):
                            value_236 = ((1 << 64) - 1) if value_236 > 0 else 0
                        else:
                            value_236 = int(value_236)
                        value_237 = int(value_236) & ((1 << 64) - 1)
                        if value_237 < 0 or value_237 >= len(value_235.cells):
                            raise PortableFault(1, None)
                        value_238 = value_235.cells[value_237].get()
                        value_239 = local_t2p_l25408_b0f5d4aee9_111
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239.get()
                        value_241 = 10.0
                        if math.isnan(value_241):
                            value_241 = 0
                        elif math.isinf(value_241):
                            value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                        else:
                            value_241 = int(value_241)
                        value_242 = int(value_241) & ((1 << 64) - 1)
                        if value_242 < 0 or value_242 >= len(value_240.cells):
                            raise PortableFault(1, None)
                        value_243 = value_240.cells[value_242].get()
                        value_244 = local_t2p_l25408_b0f5d4aee9_111
                        if value_244 is None:
                            raise PortableFault(1, None)
                        value_245 = value_244.get()
                        value_246 = 11.0
                        if math.isnan(value_246):
                            value_246 = 0
                        elif math.isinf(value_246):
                            value_246 = ((1 << 64) - 1) if value_246 > 0 else 0
                        else:
                            value_246 = int(value_246)
                        value_247 = int(value_246) & ((1 << 64) - 1)
                        if value_247 < 0 or value_247 >= len(value_245.cells):
                            raise PortableFault(1, None)
                        value_248 = value_245.cells[value_247].get()
                        value_249 = local_t2p_l25408_b0f5d4aee9_111
                        if value_249 is None:
                            raise PortableFault(1, None)
                        value_250 = value_249.get()
                        value_251 = 12.0
                        if math.isnan(value_251):
                            value_251 = 0
                        elif math.isinf(value_251):
                            value_251 = ((1 << 64) - 1) if value_251 > 0 else 0
                        else:
                            value_251 = int(value_251)
                        value_252 = int(value_251) & ((1 << 64) - 1)
                        if value_252 < 0 or value_252 >= len(value_250.cells):
                            raise PortableFault(1, None)
                        value_253 = value_250.cells[value_252].get()
                        value_254 = local_t2p_l25414_a2f86b8591_174
                        value_255 = local_t2p_l25414_a2f86b8591_174
                        if 1.0 == 0.0:
                            value_256 = float('nan')
                        else:
                            try:
                                value_256 = math.fmod(value_255, 1.0)
                            except ValueError:
                                value_256 = float('nan')
                        value_257 = value_254 - value_256
                        value_258 = local_t2p_l25415_dca22a90c4_187
                        value_259 = local_t2p_l25415_dca22a90c4_187
                        if 1.0 == 0.0:
                            value_260 = float('nan')
                        else:
                            try:
                                value_260 = math.fmod(value_259, 1.0)
                            except ValueError:
                                value_260 = float('nan')
                        value_261 = value_258 - value_260
                        value_262 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_JsBrowserBox_388_a131552af1(value_193, value_198, value_203, value_208, value_213, value_218, value_223, value_228, value_253, value_233, value_238, value_243, value_248, value_257, value_261)
                        local_t2p_l25416_092f2d284a_262 = _roots.bind(_Cell(value_262))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = _roots.keep(local_t2p_l25416_092f2d284a_262)
                    value_265 = value_264
                local_t2p_l25417_019e690f87_265 = value_265
                _roots.scopes[-1].append(local_t2p_l25417_019e690f87_265)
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
                value_267 = local_t2p_l25398_68741cfa1b_5.get()
                _stmt_stack[-1].append(value_267)
                if value_267 is None:
                    raise PortableFault(1, None)
                value_268 = value_267.get()
                _stmt_stack[-1].append(value_268)
                if value_268 is None:
                    raise PortableFault(1, None)
                value_269 = value_268.get()
                _stmt_stack[-1].append(value_269)
                value_270 = local_t2p_l25401_268cfea4a1_8.get()
                value_271 = value_269.capacity
                try:
                    value_269.cells.append(_Cell(value_270))
                    value_272 = len(value_269.cells)
                    value_269.capacity = value_271 if value_272 <= value_271 else max(value_272, max(1, value_271 * 2))
                    if value_269.capacity != value_271:
                        value_269.owner = object()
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
            _stmt_stack.append([])
            try:
                value_273 = local_t2p_l25399_e7b57b4f9c_6.get()
                _stmt_stack[-1].append(value_273)
                if value_273 is None:
                    raise PortableFault(1, None)
                value_274 = value_273.get()
                _stmt_stack[-1].append(value_274)
                if value_274 is None:
                    raise PortableFault(1, None)
                value_275 = value_274.get()
                _stmt_stack[-1].append(value_275)
                value_276 = local_t2p_l25417_019e690f87_265
                value_277 = value_275.capacity
                try:
                    value_275.cells.append(_Cell(value_276))
                    value_278 = len(value_275.cells)
                    value_275.capacity = value_277 if value_278 <= value_277 else max(value_278, max(1, value_277 * 2))
                    if value_275.capacity != value_277:
                        value_275.owner = object()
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_279 = local_t2p_l25417_019e690f87_265
                        value_280 = _Cell(value_279)
                        value_281 = _Vector([value_280], 1)
                        local_t2p_l25418_00248ad5dc_281 = _roots.bind(_Cell(value_281))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_283 = _roots.keep(local_t2p_l25418_00248ad5dc_281)
                    value_284 = value_283
                _roots.operands[0].append(value_284)
                return value_284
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

def fn_t2p_rt_browser_replay_ts_installOperatio_efc11ff331(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_installOperatio_efc11ff331"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_2a93095426(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_2a93095426, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_7_2a93095426), (state, ))
                value_2 = _roots.keep(value_1())
                _roots.operands[0].append(value_2)
                return value_2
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

def fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_8d996bebd6(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_u7432705f72_8d996bebd6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_browser_replay_ts_installOperatio_efc11ff331(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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
