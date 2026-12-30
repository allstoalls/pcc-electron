# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1(state, local_t2p_l25332_a55cd9d16f_0, local_t2p_l25333_7d96031b0e_1, local_t2p_l25334_4c55b0b486_2, local_t2p_l25335_02dbec22e2_3, local_t2p_l25336_a3dffb720a_4, local_t2p_l25337_4ec3cdafe2_5, local_t2p_l25338_b7115e8a97_6, local_t2p_l25339_9ca30622ed_7, local_t2p_l25340_9d643a5bec_8, local_t2p_l25341_e6e665269f_9) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1, unit_129b7a1e05cc, unit_5194114b9483, unit_79b938eedb28, unit_978244ecfe9e, unit_a5780ddeb5b5, unit_afafec92a2a5, unit_b534c5afe96c, unit_c5355aa02fa6, unit_caa59d59ce3c, unit_e5f333c942a7
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_css_document_442e0bce56 as unit_a5780ddeb5b5
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1 = True
    with state._heap.frame(state, (local_t2p_l25332_a55cd9d16f_0, local_t2p_l25333_7d96031b0e_1, local_t2p_l25334_4c55b0b486_2, local_t2p_l25335_02dbec22e2_3, local_t2p_l25336_a3dffb720a_4, local_t2p_l25337_4ec3cdafe2_5, local_t2p_l25338_b7115e8a97_6, local_t2p_l25339_9ca30622ed_7, local_t2p_l25340_9d643a5bec_8, local_t2p_l25341_e6e665269f_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l25336_a3dffb720a_4.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 > 1.0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("t2p: a document requires one ordered stylesheet catalog")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_17)
                        _stmt_stack[-1].append(value_18)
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
                        return None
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
                value_19 = local_t2p_l25336_a3dffb720a_4.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 == 1.0
                if value_24:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = local_t2p_l25334_4c55b0b486_2.get()
                                    value_26 = local_t2p_l25337_4ec3cdafe2_5.get()
                                    value_27 = -(1.0)
                                    value_28 = -(1.0)
                                    value_29 = unit_79b938eedb28.Type_t2p_rt_css_cascade_ts_CssEnvironment_782_763c25e2c9(value_25, value_26, value_27, value_28)
                                    local_t2p_l25342_4924ac66e2_29 = _roots.bind(_Cell(value_29))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_31 = _roots.keep(local_t2p_l25342_4924ac66e2_29)
                                value_32 = value_31
                            local_t2p_l25343_b1db071b3f_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l25343_b1db071b3f_32)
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
                            value_34 = local_t2p_l25341_e6e665269f_9.get()
                            _stmt_stack[-1].append(value_34)
                            if value_34 is None:
                                raise PortableFault(1, None)
                            value_35 = value_34.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = (value_35._fields[12].get() if value_35._addressed & (1 << 12) else value_35._fields[12])
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l25341_e6e665269f_9.get()
                            _stmt_stack[-1].append(value_38)
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = (value_39._fields[11].get() if value_39._addressed & (1 << 11) else value_39._fields[11])
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l25332_a55cd9d16f_0.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _storage._copy_722c8d56560652(value_42, False)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l25336_a3dffb720a_4.get()
                            _stmt_stack[-1].append(value_45)
                            if value_45 is None:
                                raise PortableFault(1, None)
                            value_46 = value_45.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = 0.0
                            if math.isnan(value_47):
                                value_47 = 0
                            elif math.isinf(value_47):
                                value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                            else:
                                value_47 = int(value_47)
                            value_48 = int(value_47) & ((1 << 64) - 1)
                            if value_48 < 0 or value_48 >= len(value_46.cells):
                                raise PortableFault(1, None)
                            value_49 = value_46.cells[value_48].get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l25343_b1db071b3f_32
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_a5780ddeb5b5.fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347(state, value_41, value_44, value_50, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = value_37.capacity
                            try:
                                value_37.cells.append(_Cell(value_53))
                                value_55 = len(value_37.cells)
                                value_37.capacity = value_54 if value_55 <= value_54 else max(value_55, max(1, value_54 * 2))
                                if value_37.capacity != value_54:
                                    value_37.owner = object()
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
                value_56 = local_t2p_l25341_e6e665269f_9.get()
                _stmt_stack[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _stmt_stack[-1].append(value_57)
                value_58 = (value_57._fields[13].get() if value_57._addressed & (1 << 13) else value_57._fields[13])
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5499b4870d(state, value_59)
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
                value_61 = _Cell("PCC_DOCUMENT_RX")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l25344_d060357ddb_62 = value_62
                _roots.scopes[-1].append(local_t2p_l25344_d060357ddb_62)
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
                value_64 = _Cell("PCC_DOCUMENT_TX")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l25345_fd6bb2e330_65 = value_65
                _roots.scopes[-1].append(local_t2p_l25345_fd6bb2e330_65)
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
                value_67 = local_t2p_l25344_d060357ddb_62
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                value_70 = local_t2p_l25345_fd6bb2e330_65
                if value_70 is None:
                    raise PortableFault(1, None)
                value_71 = value_70.get()
                _stmt_stack[-1].append(value_71)
                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                value_73 = value_69 != value_72
                if value_73:
                    _stmt_stack.append([])
                    try:
                        value_74 = _Cell("t2p: incomplete desktop session channel")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_74)
                        _stmt_stack[-1].append(value_75)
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
                value_76 = local_t2p_l25344_d060357ddb_62
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l25341_e6e665269f_9.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l25344_d060357ddb_62
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l25345_fd6bb2e330_65
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        def value_85(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_86 = capture0.get()
                                value_87 = _Cell(value_86)
                                value_88 = capture1.get()
                                value_89 = _Cell(value_88)
                                return value_85(value_87, value_89)
                            return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788), (state, capture0, capture1,))
                        value_90 = _roots.keep(value_85(value_82, value_84))
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserAttac_db8b8c9697(state, value_80, value_91)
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
                value_93 = local_t2p_l25338_b7115e8a97_6.get()
                value_94 = value_93
                if not value_93:
                    value_95 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d(state)
                    value_94 = value_95
                if value_94:
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l25341_e6e665269f_9.get()
                        _stmt_stack[-1].append(value_96)
                        if value_96 is None:
                            raise PortableFault(1, None)
                        value_97 = value_96.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = (value_97._fields[10].get() if value_97._addressed & (1 << 10) else value_97._fields[10])
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_jsBrowserEnableI_c82045e00a(state, value_99)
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
                value_101 = local_t2p_l25339_9ca30622ed_7.get()
                value_102 = not (value_101)
                value_103 = value_102
                if value_102:
                    value_104 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d(state)
                    value_103 = value_104
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_105 = None
                        try:
                            value_107 = local_t2p_l25341_e6e665269f_9.get()
                            _stmt_stack[-1].append(value_107)
                            if value_107 is None:
                                raise PortableFault(1, None)
                            value_108 = value_107.get()
                            _stmt_stack[-1].append(value_108)
                            value_109 = (value_108._fields[15].get() if value_108._addressed & (1 << 15) else value_108._fields[15])
                            _stmt_stack[-1].append(value_109)
                            if value_109 is None:
                                raise PortableFault(1, None)
                            value_110 = value_109.get()
                            _stmt_stack[-1].append(value_110)
                            value_106 = value_110
                        except PortableFault as value_111:
                            value_105 = value_111
                            value_106 = None
                        def value_112():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_jsBrowserClickS_a750d344c8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_112()
                            return _Function(unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_jsBrowserClickS_a750d344c8, invoke, clone, state._function_code(unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_jsBrowserClickS_a750d344c8), (state, ))
                        value_113 = _roots.keep(value_112())
                        if value_105 is not None:
                            raise value_105
                        value_106._cell(3).value = value_113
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
                value_114 = local_t2p_l25340_9d643a5bec_8.get()
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l25341_e6e665269f_9.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l25333_7d96031b0e_1.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserScrip_161c6e0d41(state, value_116, value_118)
                _stmt_stack[-1].append(value_119)
                if value_114 is None:
                    raise PortableFault(1, None)
                value_114.value = value_119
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
                value_120 = local_t2p_l25335_02dbec22e2_3.get()
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l25341_e6e665269f_9.get()
                _stmt_stack[-1].append(value_121)
                if value_120 is None:
                    raise PortableFault(1, None)
                value_122 = value_120.invoke(value_121)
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

def fn_t2p_rt_browser_replay_ts_serviceChannels_a933611391(state):
    "Generated function: fn_t2p_rt_browser_replay_ts_serviceChannels_a933611391"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l71924_496f40f26d_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l71924_496f40f26d_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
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
