# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_fb7d6ed286(state, local_t2p_l25056_b9f8b06a9e_0, local_t2p_l25057_014546672c_1, local_t2p_l25058_0419a3dbdc_2, local_t2p_l25059_6ff8e8db0f_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_fb7d6ed286"
    with state._heap.frame(state, (local_t2p_l25056_b9f8b06a9e_0, local_t2p_l25057_014546672c_1, local_t2p_l25058_0419a3dbdc_2, local_t2p_l25059_6ff8e8db0f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l25056_b9f8b06a9e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l25057_014546672c_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l25058_0419a3dbdc_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l25059_6ff8e8db0f_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315(state, value_6, value_8, value_10, value_12, value_13)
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

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315(state, local_t2p_l25071_2af2388d1b_0, local_t2p_l25072_6c66f5355f_1, local_t2p_l25073_09de1f4002_2, local_t2p_l25074_e846ea6c78_3, local_t2p_l25075_d1aba00195_4) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315, unit_211ccd2b3946, unit_7c4329879645, unit_8be6cf453c95, unit_978244ecfe9e, unit_b534c5afe96c, unit_c5355aa02fa6, unit_caa59d59ce3c, unit_cc821871b314
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_5 as unit_211ccd2b3946
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_6 as unit_7c4329879645
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_8 as unit_cc821871b314
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315 = True
    with state._heap.frame(state, (local_t2p_l25071_2af2388d1b_0, local_t2p_l25072_6c66f5355f_1, local_t2p_l25073_09de1f4002_2, local_t2p_l25074_e846ea6c78_3, local_t2p_l25075_d1aba00195_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l25071_2af2388d1b_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                local_t2p_l25076_19d08f8304_8 = _roots.bind(_Cell(value_8))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l25076_19d08f8304_8.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[13].get() if value_11._addressed & (1 << 13) else value_11._fields[13])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_13)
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
                local_t2p_l25077_8966a4a1ac_14 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l25078_e325f19402_15 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l25079_9fdde90647_16 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l25075_d1aba00195_4.get()
                value_19 = value_18
                if value_18:
                    value_20 = local_t2p_l25074_e846ea6c78_3.get()
                    value_19 = value_20
                value_21 = value_19
                if value_19:
                    value_22 = local_t2p_l25076_19d08f8304_8.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_hasInitialConte_798fd55797(state, value_23)
                    value_21 = value_24
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l25073_09de1f4002_2.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.invoke()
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
                value_27 = local_t2p_l25074_e846ea6c78_3.get()
                if value_27:
                    _stmt_stack.append([])
                    try:
                        value_28 = None
                        try:
                            value_30 = local_t2p_l25076_19d08f8304_8.get()
                            _stmt_stack[-1].append(value_30)
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = (value_31._fields[15].get() if value_31._addressed & (1 << 15) else value_31._fields[15])
                            _stmt_stack[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _stmt_stack[-1].append(value_33)
                            value_29 = value_33
                        except PortableFault as value_34:
                            value_28 = value_34
                            value_29 = None
                        value_35 = local_t2p_l25073_09de1f4002_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l25076_19d08f8304_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        def value_39(capture0, capture1):
                            def invoke():
                                return unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f(state, capture0, capture1)
                            def clone():
                                value_40 = capture0.get()
                                value_41 = value_40.clone() if value_40 is not None else None
                                value_42 = _Cell(value_41)
                                value_43 = capture1.get()
                                value_44 = _Cell(value_43)
                                return value_39(value_42, value_44)
                            return _Function(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f, invoke, clone, state._function_code(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_553b4fea8f), (state, capture0, capture1,))
                        value_45 = _roots.keep(value_39(value_36, value_38))
                        if value_28 is not None:
                            raise value_28
                        value_29._cell(0).value = value_45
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
                while True:
                    try:
                        value_46 = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_46:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_47 = local_t2p_l25072_6c66f5355f_1.get()
                            _stmt_stack[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.invoke()
                            if value_48:
                                try:
                                    local_t2p_l25078_e325f19402_15 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l25071_2af2388d1b_0.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_b2e6579316(state, value_50)
                                    value_52 = not (value_51)
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l25077_8966a4a1ac_14, local_t2p_l25078_e325f19402_15, local_t2p_l25079_9fdde90647_16
                                            with _roots.heap.statement_context:
                                                value_54 = local_t2p_l25074_e846ea6c78_3.get()
                                                value_55 = value_54
                                                if value_54:
                                                    value_56 = local_t2p_l25078_e325f19402_15
                                                    value_55 = value_56
                                                value_57 = value_55
                                                if value_55:
                                                    value_58 = local_t2p_l25079_9fdde90647_16
                                                    value_59 = not (value_58)
                                                    value_57 = value_59
                                                value_60 = value_57
                                                if value_57:
                                                    value_61 = local_t2p_l25076_19d08f8304_8.get()
                                                    _stmt_stack[-1].append(value_61)
                                                    if value_61 is None:
                                                        raise PortableFault(1, None)
                                                    value_62 = value_61.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = (value_62._fields[5].get() if value_62._addressed & (1 << 5) else value_62._fields[5])
                                                    _stmt_stack[-1].append(value_63)
                                                    if value_63 is None:
                                                        raise PortableFault(1, None)
                                                    value_64 = value_63.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = (value_64._fields[4].get() if value_64._addressed & (1 << 4) else value_64._fields[4])
                                                    _stmt_stack[-1].append(value_65)
                                                    if value_65 is None:
                                                        raise PortableFault(1, None)
                                                    value_66 = value_65.get()
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = len(value_66.cells)
                                                    value_68 = int(value_67) & ((1 << 64) - 1)
                                                    value_69 = float(value_68)
                                                    value_70 = value_69 > 0.0
                                                    value_60 = value_70
                                                if value_60:
                                                    with _roots.heap.statement_context:
                                                        value_71 = local_t2p_l25073_09de1f4002_2.get()
                                                        _stmt_stack[-1].append(value_71)
                                                        if value_71 is None:
                                                            raise PortableFault(1, None)
                                                        value_72 = value_71.invoke()
                                                    try:
                                                        local_t2p_l25079_9fdde90647_16 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_73 = local_t2p_l25071_2af2388d1b_0.get()
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = _Cell(value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_15c69e8f1b(state, value_74)
                                                value_76 = not (value_75)
                                                if value_76:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                else:
                                                    pass
                                        value_53()
                                    else:
                                        pass
                        try:
                            value_77 = local_t2p_l25077_8966a4a1ac_14
                            value_78 = value_77 + 1.0
                            local_t2p_l25077_8966a4a1ac_14 = value_78
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_79 = local_t2p_l25077_8966a4a1ac_14
                            value_80 = value_79 > 1024.0
                            if value_80:
                                _stmt_stack.append([])
                                try:
                                    value_81 = _Cell("t2p: browser startup did not settle within its task budget")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_81)
                                    _stmt_stack[-1].append(value_82)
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
                            value_83 = local_t2p_l25076_19d08f8304_8.get()
                            _stmt_stack[-1].append(value_83)
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = (value_84._fields[13].get() if value_84._addressed & (1 << 13) else value_84._fields[13])
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_86)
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
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            _stmt_stack.append([])
            try:
                value_88 = local_t2p_l25076_19d08f8304_8.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_cc821871b314.fn_t2p_rt_browser_document_owner_ts_jsBrows_7fe97c40de(state, value_89)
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
                value_91 = local_t2p_l25076_19d08f8304_8.get()
                _stmt_stack[-1].append(value_91)
                if value_91 is None:
                    raise PortableFault(1, None)
                value_92 = value_91.get()
                _stmt_stack[-1].append(value_92)
                value_93 = (value_92._fields[13].get() if value_92._addressed & (1 << 13) else value_92._fields[13])
                _stmt_stack[-1].append(value_93)
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _stmt_stack[-1].append(value_94)
                value_95 = (value_94._fields[3].get() if value_94._addressed & (1 << 3) else value_94._fields[3])
                _stmt_stack[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _stmt_stack[-1].append(value_96)
                value_97 = len(value_96.cells)
                value_98 = int(value_97) & ((1 << 64) - 1)
                value_99 = float(value_98)
                value_100 = value_99 > 0.0
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l25076_19d08f8304_8.get()
                        _stmt_stack[-1].append(value_101)
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = (value_102._fields[13].get() if value_102._addressed & (1 << 13) else value_102._fields[13])
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = local_t2p_l25076_19d08f8304_8.get()
                        _stmt_stack[-1].append(value_105)
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = (value_106._fields[11].get() if value_106._addressed & (1 << 11) else value_106._fields[11])
                        _stmt_stack[-1].append(value_107)
                        if value_107 is None:
                            raise PortableFault(1, None)
                        value_108 = value_107.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = (value_108._fields[6].get() if value_108._addressed & (1 << 6) else value_108._fields[6])
                        _stmt_stack[-1].append(value_109)
                        if value_109 is None:
                            raise PortableFault(1, None)
                        value_110 = value_109.invoke()
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_ac685ce88d(state, value_104, value_111)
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
                value_113 = local_t2p_l25076_19d08f8304_8.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_7c4329879645.fn_t2p_rt_browser_document_owner_ts_jsBrows_1004d5fc57(state, value_114)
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
                value_116 = None
                try:
                    value_118 = local_t2p_l25076_19d08f8304_8.get()
                    _stmt_stack[-1].append(value_118)
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    _stmt_stack[-1].append(value_119)
                    value_120 = (value_119._fields[15].get() if value_119._addressed & (1 << 15) else value_119._fields[15])
                    _stmt_stack[-1].append(value_120)
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120.get()
                    _stmt_stack[-1].append(value_121)
                    value_117 = value_121
                except PortableFault as value_122:
                    value_116 = value_122
                    value_117 = None
                def value_123():
                    def invoke():
                        return unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_15a7e022b4(state)
                    def clone():
                        return value_123()
                    return _Function(unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_15a7e022b4, invoke, clone, state._function_code(unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_15a7e022b4), (state, ))
                value_124 = _roots.keep(value_123())
                if value_116 is not None:
                    raise value_116
                value_117._cell(0).value = value_124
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
                value_125 = local_t2p_l25073_09de1f4002_2.get()
                _stmt_stack[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.invoke()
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
                value_127 = local_t2p_l25075_d1aba00195_4.get()
                value_128 = not (value_127)
                value_129 = value_128
                if value_128:
                    value_130 = local_t2p_l25076_19d08f8304_8.get()
                    _stmt_stack[-1].append(value_130)
                    if value_130 is None:
                        raise PortableFault(1, None)
                    value_131 = value_130.get()
                    _stmt_stack[-1].append(value_131)
                    value_132 = (value_131._fields[13].get() if value_131._addressed & (1 << 13) else value_131._fields[13])
                    _stmt_stack[-1].append(value_132)
                    if value_132 is None:
                        raise PortableFault(1, None)
                    value_133 = value_132.get()
                    _stmt_stack[-1].append(value_133)
                    value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                    _stmt_stack[-1].append(value_134)
                    if value_134 is None:
                        raise PortableFault(1, None)
                    value_135 = value_134.get()
                    _stmt_stack[-1].append(value_135)
                    value_136 = len(value_135.cells)
                    value_137 = int(value_136) & ((1 << 64) - 1)
                    value_138 = float(value_137)
                    value_139 = value_138 > 0.0
                    value_129 = value_139
                if value_129:
                    _stmt_stack.append([])
                    try:
                        value_140 = local_t2p_l25076_19d08f8304_8.get()
                        _stmt_stack[-1].append(value_140)
                        if value_140 is None:
                            raise PortableFault(1, None)
                        value_141 = value_140.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = (value_141._fields[13].get() if value_141._addressed & (1 << 13) else value_141._fields[13])
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(50.0)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_5392f27694(state, value_143, value_144)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18 = False
def fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18(state, local_t2p_l25116_b51bf4b43e_0, local_t2p_l25117_e2b1ebcb2f_1, local_t2p_l25118_bee4e7eede_2, local_t2p_l25119_bf8d9488e1_3, local_t2p_l25120_404f8a90c9_4, local_t2p_l25121_dacf868d7f_5, local_t2p_l25122_dacd096ada_6, local_t2p_l25123_cbba4bd38a_7) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18"
    global _linked_fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18, unit_0090fdfaaad8, unit_129b7a1e05cc, unit_1fd1babd2492, unit_211ccd2b3946, unit_3b5955ba2f69, unit_51fda80c043a, unit_64879266731e, unit_8be6cf453c95, unit_978244ecfe9e, unit_a5245738e9c6, unit_afafec92a2a5, unit_b534c5afe96c, unit_c5355aa02fa6, unit_caa59d59ce3c, unit_e5f333c942a7
    if not _linked_fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_4 as unit_129b7a1e05cc
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_5 as unit_211ccd2b3946
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_9 as unit_3b5955ba2f69
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_7 as unit_64879266731e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        from pcc_js.runtime.units.runtime_source import host_process_f0c43f12fc as unit_afafec92a2a5
        from pcc_electron.runtime.units.runtime_source import browser_program_c8805f8a6d as unit_b534c5afe96c
        from pcc_web.runtime.units.runtime_source import browser_document_tasks_041ea066a5 as unit_c5355aa02fa6
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        _linked_fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18 = True
    with state._heap.frame(state, (local_t2p_l25116_b51bf4b43e_0, local_t2p_l25117_e2b1ebcb2f_1, local_t2p_l25118_bee4e7eede_2, local_t2p_l25119_bf8d9488e1_3, local_t2p_l25120_404f8a90c9_4, local_t2p_l25121_dacf868d7f_5, local_t2p_l25122_dacd096ada_6, local_t2p_l25123_cbba4bd38a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_9 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = _Cell("PCC_DOCUMENT_EVENTS")
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l25124_2c6ab64983_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l25124_2c6ab64983_12)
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
                                value_14 = _Cell("PCC_DOCUMENT_LAYOUT")
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l25125_918977ae3b_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l25125_918977ae3b_15)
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
                                value_17 = local_t2p_l25124_2c6ab64983_12
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                                value_20 = value_19
                                if value_19:
                                    value_21 = local_t2p_l25124_2c6ab64983_12
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                                    value_24 = value_23 == "1"
                                    value_20 = value_24
                                local_t2p_l25126_9109fc6e3f_24 = value_20
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_26 = local_t2p_l25125_918977ae3b_15
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                                value_29 = value_28
                                if value_28:
                                    value_30 = local_t2p_l25125_918977ae3b_15
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                    value_33 = value_32 == "1"
                                    value_29 = value_33
                                local_t2p_l25127_25c60d27bc_33 = value_29
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l25119_bf8d9488e1_3.get()
                                value_36 = value_35
                                if value_35:
                                    value_37 = local_t2p_l25127_25c60d27bc_33
                                    value_38 = not (value_37)
                                    value_39 = value_38
                                    if not value_38:
                                        value_40 = _Cell("PCC_DOCUMENT_TRACE_ERRORS")
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = unit_afafec92a2a5.fn_t2p_rt_host_process_ts_hostProcessEnviro_8b4e8bc08c(state, value_40)
                                        _stmt_stack[-1].append(value_41)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_42 = value_41.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                        value_44 = value_43 == "1"
                                        value_39 = value_44
                                    value_36 = value_39
                                local_t2p_l25128_95421d8dda_44 = value_36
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
                                value_46 = local_t2p_l25126_9109fc6e3f_24
                                value_47 = value_46
                                if value_46:
                                    value_48 = local_t2p_l25127_25c60d27bc_33
                                    value_49 = not (value_48)
                                    value_50 = value_49
                                    if not value_49:
                                        value_51 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d(state)
                                        value_50 = value_51
                                    value_47 = value_50
                                if value_47:
                                    _stmt_stack.append([])
                                    try:
                                        value_52 = _Cell("t2p: live events require an exclusive measured document")
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_52)
                                        _stmt_stack[-1].append(value_53)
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
                                def value_54():
                                    def invoke():
                                        return unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_93058ddeb4(state)
                                    def clone():
                                        return value_54()
                                    return _Function(unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_93058ddeb4, invoke, clone, state._function_code(unit_64879266731e.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_93058ddeb4), (state, ))
                                value_55 = _roots.keep(value_54())
                                local_t2p_l25129_be5cdcc3df_55 = _roots.bind(_Cell(value_55))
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
                                value_57 = local_t2p_l25116_b51bf4b43e_0.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = _storage._copy_722c8d56560652(value_57, False)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l25117_e2b1ebcb2f_1.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l25118_bee4e7eede_2.get()
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l25120_404f8a90c9_4.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l25122_dacd096ada_6.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l25123_cbba4bd38a_7.get()
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = local_t2p_l25126_9109fc6e3f_24
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = local_t2p_l25127_25c60d27bc_33
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _roots.keep(local_t2p_l25129_be5cdcc3df_55)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                def value_76(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                                    def invoke(argument9):
                                        return unit_3b5955ba2f69.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, _Cell(argument9))
                                    def clone():
                                        value_77 = capture0.get()
                                        value_78 = _storage._copy_722c8d56560652(value_77, True)
                                        value_79 = _Cell(value_78)
                                        value_80 = capture1.get()
                                        value_81 = _Cell(value_80)
                                        value_82 = capture2.get()
                                        value_83 = _Cell(value_82)
                                        value_84 = capture3.get()
                                        value_85 = value_84.clone() if value_84 is not None else None
                                        value_86 = _Cell(value_85)
                                        value_87 = capture4.get()
                                        value_88 = _Cell(value_87)
                                        value_89 = capture5.get()
                                        value_90 = _Cell(value_89)
                                        value_91 = capture6.get()
                                        value_92 = _Cell(value_91)
                                        value_93 = capture7.get()
                                        value_94 = _Cell(value_93)
                                        value_95 = capture8.get()
                                        value_96 = _Cell(value_95)
                                        return value_76(value_79, value_81, value_83, value_86, value_88, value_90, value_92, value_94, value_96)
                                    return _Function(unit_3b5955ba2f69.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1, invoke, clone, state._function_code(unit_3b5955ba2f69.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_fa507de5e1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                                value_97 = _roots.keep(value_76(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75))
                                local_t2p_l25130_6c10d5e348_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l25130_6c10d5e348_97)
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
                                value_99 = local_t2p_l25116_b51bf4b43e_0.get()
                                _stmt_stack[-1].append(value_99)
                                value_100 = _storage._copy_722c8d56560652(value_99, False)
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = local_t2p_l25117_e2b1ebcb2f_1.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l25118_bee4e7eede_2.get()
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                def value_106():
                                    def invoke(argument0):
                                        return unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97(state, _Cell(argument0))
                                    def clone():
                                        return value_106()
                                    return _Function(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97, invoke, clone, state._function_code(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_854ffe7c97), (state, ))
                                value_107 = _roots.keep(value_106())
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = local_t2p_l25128_95421d8dda_44
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                def value_111(capture0):
                                    def invoke(argument1, argument2):
                                        return unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f7e79a7ba3(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_112 = capture0.get()
                                        value_113 = _Cell(value_112)
                                        return value_111(value_113)
                                    return _Function(unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f7e79a7ba3, invoke, clone, state._function_code(unit_129b7a1e05cc.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_f7e79a7ba3), (state, capture0,))
                                value_114 = _roots.keep(value_111(value_110))
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = local_t2p_l25130_6c10d5e348_97
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_56e9634e0b(state, value_101, value_103, value_105, value_108, value_115, value_117)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l25131_0fae0be2ea_118 = _roots.bind(_Cell(value_118))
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
                                value_120 = None
                                try:
                                    try:
                                        def value_122():
                                            nonlocal local_t2p_l25126_9109fc6e3f_24, local_t2p_l25127_25c60d27bc_33, local_t2p_l25128_95421d8dda_44
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_123 = local_t2p_l25131_0fae0be2ea_118.get()
                                                    if value_123 is None:
                                                        raise PortableFault(1, None)
                                                    value_124 = value_123.get()
                                                    value_125 = (value_124._fields[0].get() if value_124._addressed & (1 << 0) else value_124._fields[0])
                                                    local_t2p_l25132_551678eb55_125 = value_125
                                                    _roots.scopes[-1].append(local_t2p_l25132_551678eb55_125)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_127 = local_t2p_l25132_551678eb55_125
                                                    value_128 = _Cell(value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_54ad7b8d4f(state, value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    local_t2p_l25133_fb9ca4c38b_129 = value_129
                                                    _roots.scopes[-1].append(local_t2p_l25133_fb9ca4c38b_129)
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
                                                    local_t2p_l25134_24a751b3b6_130 = _roots.bind(_Cell(0.0))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_132 = -(1.0)
                                                    local_t2p_l25135_1633ebc1e2_132 = _roots.bind(_Cell(value_132))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_134 = -(1.0)
                                                    local_t2p_l25136_79045ce90d_134 = _roots.bind(_Cell(value_134))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    local_t2p_l25137_e5c520b2c0_135 = _roots.bind(_Cell(""))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_137 = local_t2p_l25132_551678eb55_125
                                                    value_138 = _Cell(value_137)
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = local_t2p_l25133_fb9ca4c38b_129
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = _roots.keep(local_t2p_l25134_24a751b3b6_130)
                                                    value_142 = _Cell(value_141)
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = _roots.keep(local_t2p_l25135_1633ebc1e2_132)
                                                    value_144 = _Cell(value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = _roots.keep(local_t2p_l25136_79045ce90d_134)
                                                    value_146 = _Cell(value_145)
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = _roots.keep(local_t2p_l25137_e5c520b2c0_135)
                                                    value_148 = _Cell(value_147)
                                                    _stmt_stack[-1].append(value_148)
                                                    def value_149(capture0, capture1, capture2, capture3, capture4, capture5):
                                                        def invoke():
                                                            return unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80(state, capture0, capture1, capture2, capture3, capture4, capture5)
                                                        def clone():
                                                            value_150 = capture0.get()
                                                            value_151 = _Cell(value_150)
                                                            value_152 = capture1.get()
                                                            value_153 = value_152.clone() if value_152 is not None else None
                                                            value_154 = _Cell(value_153)
                                                            value_155 = capture2.get()
                                                            value_156 = _Cell(value_155)
                                                            value_157 = capture3.get()
                                                            value_158 = _Cell(value_157)
                                                            value_159 = capture4.get()
                                                            value_160 = _Cell(value_159)
                                                            value_161 = capture5.get()
                                                            value_162 = _Cell(value_161)
                                                            return value_149(value_151, value_154, value_156, value_158, value_160, value_162)
                                                        return _Function(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80, invoke, clone, state._function_code(unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_b9ebb71a80), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                                    value_163 = _roots.keep(value_149(value_138, value_140, value_142, value_144, value_146, value_148))
                                                    local_t2p_l25138_6ef52ea349_163 = value_163
                                                    _roots.scopes[-1].append(local_t2p_l25138_6ef52ea349_163)
                                                with _roots.heap.statement_context:
                                                    value_165 = local_t2p_l25127_25c60d27bc_33
                                                    if value_165:
                                                        value_167 = local_t2p_l25132_551678eb55_125
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        value_169 = local_t2p_l25138_6ef52ea349_163
                                                        value_170 = _Cell(value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        def value_171():
                                                            def invoke(argument0, argument1):
                                                                return unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d(state, _Cell(argument0), _Cell(argument1))
                                                            def clone():
                                                                return value_171()
                                                            return _Function(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d, invoke, clone, state._function_code(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_hostBox_26194___3d23cebc5d), (state, ))
                                                        value_172 = _roots.keep(value_171())
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_1f1349c1fb(state, value_168, value_170, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_166 = value_174
                                                    else:
                                                        value_175 = local_t2p_l25138_6ef52ea349_163
                                                        value_166 = value_175
                                                    local_t2p_l25139_80316eb715_175 = value_166
                                                    _roots.scopes[-1].append(local_t2p_l25139_80316eb715_175)
                                                _stmt_stack.append([])
                                                try:
                                                    value_177 = local_t2p_l25131_0fae0be2ea_118.get()
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = local_t2p_l25129_be5cdcc3df_55.get()
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _Cell(value_179)
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = local_t2p_l25139_80316eb715_175
                                                    value_182 = _Cell(value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_clickHost_8134__831651ca5d(state)
                                                    value_184 = not (value_183)
                                                    value_185 = _Cell(value_184)
                                                    _stmt_stack[-1].append(value_185)
                                                    value_186 = local_t2p_l25126_9109fc6e3f_24
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = fn_t2p_rt_browser_replay_ts_jsBrowserStartu_46de907315(state, value_178, value_180, value_182, value_185, value_187)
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
                                                    value_189 = local_t2p_l25126_9109fc6e3f_24
                                                    if value_189:
                                                        with _roots.heap.statement_context:
                                                            value_190 = local_t2p_l25121_dacf868d7f_5.get()
                                                            _stmt_stack[-1].append(value_190)
                                                            if value_190 is None:
                                                                raise PortableFault(1, None)
                                                            value_191 = value_190.invoke()
                                                        with _roots.heap.statement_context:
                                                            value_192 = local_t2p_l25132_551678eb55_125
                                                            if value_192 is None:
                                                                raise PortableFault(1, None)
                                                            value_193 = value_192.get()
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = (value_193._fields[13].get() if value_193._addressed & (1 << 13) else value_193._fields[13])
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = _Cell(value_194)
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = unit_c5355aa02fa6.fn_t2p_rt_browser_document_tasks_ts_jsBrows_80dd90667d(state, value_195)
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_197 = local_t2p_l25132_551678eb55_125
                                                                    if value_197 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_198 = value_197.get()
                                                                    value_199 = (value_198._fields[13].get() if value_198._addressed & (1 << 13) else value_198._fields[13])
                                                                    if value_199 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_200 = value_199.get()
                                                                    value_201 = (value_200._fields[7].get() if value_200._addressed & (1 << 7) else value_200._fields[7])
                                                                    value_202 = not (value_201)
                                                                    value_203 = value_202
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_203:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_204 = local_t2p_l25135_1633ebc1e2_132.get()
                                                                        value_205 = local_t2p_l25132_551678eb55_125
                                                                        if value_205 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_206 = value_205.get()
                                                                        _stmt_stack[-1].append(value_206)
                                                                        value_207 = (value_206._fields[1].get() if value_206._addressed & (1 << 1) else value_206._fields[1])
                                                                        _stmt_stack[-1].append(value_207)
                                                                        if value_207 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_208 = value_207.get()
                                                                        _stmt_stack[-1].append(value_208)
                                                                        value_209 = (value_208._fields[0].get() if value_208._addressed & (1 << 0) else value_208._fields[0])
                                                                        _stmt_stack[-1].append(value_209)
                                                                        if value_209 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_210 = value_209.get()
                                                                        _stmt_stack[-1].append(value_210)
                                                                        value_211 = (value_210._fields[4].get() if value_210._addressed & (1 << 4) else value_210._fields[4])
                                                                        value_212 = value_204 != value_211
                                                                        value_213 = value_212
                                                                        if not value_212:
                                                                            value_214 = local_t2p_l25136_79045ce90d_134.get()
                                                                            value_215 = local_t2p_l25132_551678eb55_125
                                                                            if value_215 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_216 = value_215.get()
                                                                            _stmt_stack[-1].append(value_216)
                                                                            value_217 = (value_216._fields[10].get() if value_216._addressed & (1 << 10) else value_216._fields[10])
                                                                            _stmt_stack[-1].append(value_217)
                                                                            if value_217 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_218 = value_217.get()
                                                                            _stmt_stack[-1].append(value_218)
                                                                            value_219 = (value_218._fields[2].get() if value_218._addressed & (1 << 2) else value_218._fields[2])
                                                                            if value_219:
                                                                                value_221 = local_t2p_l25132_551678eb55_125
                                                                                if value_221 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_222 = value_221.get()
                                                                                _stmt_stack[-1].append(value_222)
                                                                                value_223 = (value_222._fields[10].get() if value_222._addressed & (1 << 10) else value_222._fields[10])
                                                                                _stmt_stack[-1].append(value_223)
                                                                                if value_223 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_224 = value_223.get()
                                                                                _stmt_stack[-1].append(value_224)
                                                                                value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                                                                                value_220 = value_225
                                                                            else:
                                                                                value_226 = -(1.0)
                                                                                value_220 = value_226
                                                                            value_227 = value_214 != value_220
                                                                            value_213 = value_227
                                                                        value_228 = value_213
                                                                        if not value_213:
                                                                            value_229 = local_t2p_l25137_e5c520b2c0_135.get()
                                                                            value_230 = local_t2p_l25132_551678eb55_125
                                                                            value_231 = _Cell(value_230)
                                                                            _stmt_stack[-1].append(value_231)
                                                                            value_232 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_1bf4c08309(state, value_231)
                                                                            value_233 = value_229 != value_232
                                                                            value_228 = value_233
                                                                        if value_228:
                                                                            with _roots.heap.statement_context:
                                                                                value_234 = local_t2p_l25139_80316eb715_175
                                                                                if value_234 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_235 = value_234.invoke()
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_236 = local_t2p_l25132_551678eb55_125
                                                                        value_237 = _Cell(value_236)
                                                                        _stmt_stack[-1].append(value_237)
                                                                        value_238 = local_t2p_l25134_24a751b3b6_130.get()
                                                                        value_239 = _Cell(value_238)
                                                                        _stmt_stack[-1].append(value_239)
                                                                        value_240 = unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_windowEvent_199_cbba537ceb(state, value_237, value_239)
                                                                        local_t2p_l25140_b18829f1f5_240 = value_240
                                                                    with _roots.heap.statement_context:
                                                                        value_242 = local_t2p_l25140_b18829f1f5_240
                                                                        value_243 = value_242 < 0.0
                                                                        if value_243:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Break()
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        value_244 = local_t2p_l25131_0fae0be2ea_118.get()
                                                                        _stmt_stack[-1].append(value_244)
                                                                        value_245 = _Cell(value_244)
                                                                        _stmt_stack[-1].append(value_245)
                                                                        value_246 = local_t2p_l25121_dacf868d7f_5.get()
                                                                        _stmt_stack[-1].append(value_246)
                                                                        value_247 = _Cell(value_246)
                                                                        _stmt_stack[-1].append(value_247)
                                                                        value_248 = local_t2p_l25140_b18829f1f5_240
                                                                        value_249 = value_248 == 0.0
                                                                        value_250 = _Cell(value_249)
                                                                        _stmt_stack[-1].append(value_250)
                                                                        value_251 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_jsBrowserLiveTu_bb3bdef52c(state, value_245, value_247, value_250)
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
                                                        with _roots.heap.statement_context:
                                                            value_252 = local_t2p_l25121_dacf868d7f_5.get()
                                                            _stmt_stack[-1].append(value_252)
                                                            if value_252 is None:
                                                                raise PortableFault(1, None)
                                                            value_253 = value_252.invoke()
                                                        with _roots.heap.statement_context:
                                                            value_254 = local_t2p_l25131_0fae0be2ea_118.get()
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = _Cell(value_254)
                                                            _stmt_stack[-1].append(value_255)
                                                            value_256 = local_t2p_l25121_dacf868d7f_5.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = local_t2p_l25139_80316eb715_175
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_documentClicks__949aa711df(state, value_255, value_257, value_259)
                                                _stmt_stack.append([])
                                                try:
                                                    value_261 = _roots.keep("t2p-browser-replay: original source initialization completed; native rendering is not qualified")
                                                    sys.stdout.write(" ".join([value_261]) + "\n")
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
                                                    value_262 = _roots.keep("t2p-browser-replay: document nodes")
                                                    value_263 = local_t2p_l25131_0fae0be2ea_118.get()
                                                    _stmt_stack[-1].append(value_263)
                                                    if value_263 is None:
                                                        raise PortableFault(1, None)
                                                    value_264 = value_263.get()
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = (value_264._fields[0].get() if value_264._addressed & (1 << 0) else value_264._fields[0])
                                                    _stmt_stack[-1].append(value_265)
                                                    if value_265 is None:
                                                        raise PortableFault(1, None)
                                                    value_266 = value_265.get()
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = (value_266._fields[1].get() if value_266._addressed & (1 << 1) else value_266._fields[1])
                                                    _stmt_stack[-1].append(value_267)
                                                    if value_267 is None:
                                                        raise PortableFault(1, None)
                                                    value_268 = value_267.get()
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = (value_268._fields[0].get() if value_268._addressed & (1 << 0) else value_268._fields[0])
                                                    _stmt_stack[-1].append(value_269)
                                                    if value_269 is None:
                                                        raise PortableFault(1, None)
                                                    value_270 = value_269.get()
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = (value_270._fields[1].get() if value_270._addressed & (1 << 1) else value_270._fields[1])
                                                    _stmt_stack[-1].append(value_271)
                                                    if value_271 is None:
                                                        raise PortableFault(1, None)
                                                    value_272 = value_271.get()
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = len(value_272.cells)
                                                    value_274 = int(value_273) & ((1 << 64) - 1)
                                                    value_275 = float(value_274)
                                                    value_276 = _roots.keep(_t2p_float_text(value_275, 64, "Decimal"))
                                                    sys.stdout.write(" ".join([value_262, value_276]) + "\n")
                                        value_122()
                                    except _Thrown as value_121:
                                        raise
                                except BaseException as value_121:
                                    value_120 = value_121
                                if not isinstance(value_120, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_120):
                                            def value_277():
                                                nonlocal local_t2p_l25126_9109fc6e3f_24, local_t2p_l25127_25c60d27bc_33, local_t2p_l25128_95421d8dda_44
                                                _stmt_stack.append([])
                                                try:
                                                    value_278 = local_t2p_l25131_0fae0be2ea_118.get()
                                                    _stmt_stack[-1].append(value_278)
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = unit_b534c5afe96c.fn_t2p_rt_browser_program_ts_jsBrowserProgr_a0f84c58be(state, value_279)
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
                                            value_277()
                                    except BaseException as value_121:
                                        value_120 = value_121
                                if value_120 is not None:
                                    raise value_120
                    except _Thrown as value_10:
                        if value_10.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l25141_2d9b3aea3e_280 = _roots.bind(_Cell(value_10.value))
                                _stmt_stack.append([])
                                try:
                                    value_282 = local_t2p_l25141_2d9b3aea3e_280.get()
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _storage._copy_722c8d56560652(value_282, False)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = _Cell(value_283)
                                    _stmt_stack[-1].append(value_284)
                                    value_285 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_284)
                                    value_286 = "t2p: browser source exception: " + value_285
                                    value_287 = _Cell(value_286)
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_287)
                                    _stmt_stack[-1].append(value_288)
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6(state, local_t2p_l25249_aa4e86eaef_0, local_t2p_l25250_84d6bab2ea_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6, unit_1fd1babd2492, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_a953c4e1df41
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6:
        from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3 import types as unit_a953c4e1df41
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_4d05d57ff6 = True
    with state._heap.frame(state, (local_t2p_l25249_aa4e86eaef_0, local_t2p_l25250_84d6bab2ea_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l25250_84d6bab2ea_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_jsBrowser_3ed6c02f79(state, value_5)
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
                value_7 = local_t2p_l25250_84d6bab2ea_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("webPreferences")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l25251_10d85f46e5_11 = value_11
                _roots.scopes[-1].append(local_t2p_l25251_10d85f46e5_11)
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
                value_13 = local_t2p_l25251_10d85f46e5_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("nodeIntegration")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l25252_9c7b949c61_17 = value_17
                _roots.scopes[-1].append(local_t2p_l25252_9c7b949c61_17)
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
                value_19 = local_t2p_l25251_10d85f46e5_11
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("contextIsolation")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l25253_b057780bab_23 = value_23
                _roots.scopes[-1].append(local_t2p_l25253_b057780bab_23)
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
                value_25 = local_t2p_l25251_10d85f46e5_11
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("sandbox")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l25254_02e87076b7_29 = value_29
                _roots.scopes[-1].append(local_t2p_l25254_02e87076b7_29)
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
                value_31 = local_t2p_l25251_10d85f46e5_11
                value_32 = _storage._copy_722c8d56560652(value_31, False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("webSecurity")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l25255_2b2dbc6cd8_35 = value_35
                _roots.scopes[-1].append(local_t2p_l25255_2b2dbc6cd8_35)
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
                value_37 = local_t2p_l25252_9c7b949c61_17
                value_38 = _storage._read_tag_722c8d56560652(value_37, _roots.operands[-1])
                value_39 = value_38 != 2
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l25252_9c7b949c61_17
                    if value_41.tag != 2:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    value_40 = value_42
                value_43 = value_40
                if not value_40:
                    value_44 = local_t2p_l25253_b057780bab_23
                    value_45 = _storage._read_tag_722c8d56560652(value_44, _roots.operands[-1])
                    value_46 = value_45 != 2
                    value_43 = value_46
                value_47 = value_43
                if not value_43:
                    value_48 = local_t2p_l25253_b057780bab_23
                    if value_48.tag != 2:
                        raise PortableFault(1, None)
                    value_49 = value_48._read(0)
                    value_50 = not (value_49)
                    value_47 = value_50
                value_51 = value_47
                if not value_47:
                    value_52 = local_t2p_l25254_02e87076b7_29
                    value_53 = _storage._read_tag_722c8d56560652(value_52, _roots.operands[-1])
                    value_54 = value_53 != 2
                    value_51 = value_54
                value_55 = value_51
                if not value_51:
                    value_56 = local_t2p_l25254_02e87076b7_29
                    if value_56.tag != 2:
                        raise PortableFault(1, None)
                    value_57 = value_56._read(0)
                    value_58 = not (value_57)
                    value_55 = value_58
                value_59 = value_55
                if not value_55:
                    value_60 = local_t2p_l25255_2b2dbc6cd8_35
                    value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                    value_62 = value_61 != 2
                    value_59 = value_62
                value_63 = value_59
                if not value_59:
                    value_64 = local_t2p_l25255_2b2dbc6cd8_35
                    if value_64.tag != 2:
                        raise PortableFault(1, None)
                    value_65 = value_64._read(0)
                    value_66 = not (value_65)
                    value_63 = value_66
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_67 = _Cell("t2p: original main window preferences require their qualified isolation owner")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_67)
                        _stmt_stack[-1].append(value_68)
                        _roots.operands[0].append(value_68)
                        return value_68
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
                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_69)
                local_t2p_l25256_e71b9939a7_69 = value_69
                _roots.scopes[-1].append(local_t2p_l25256_e71b9939a7_69)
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
                value_71 = local_t2p_l25249_aa4e86eaef_0.get()
                _stmt_stack[-1].append(value_71)
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        value_73 = local_t2p_l25256_e71b9939a7_69
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        value_75 = local_t2p_l25250_84d6bab2ea_1.get()
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        value_77 = unit_a953c4e1df41.Type_t2p_rt_browser_replay_ts_ReplayWindow_82_ac81f87d6b(value_74, value_76, False)
                        local_t2p_l25257_996f954097_77 = _roots.bind(_Cell(value_77))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l25257_996f954097_77)
                    value_80 = value_79
                value_81 = value_72.capacity
                try:
                    value_72.cells.append(_Cell(value_80))
                    value_82 = len(value_72.cells)
                    value_72.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                    if value_72.capacity != value_81:
                        value_72.owner = object()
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
                value_83 = local_t2p_l25256_e71b9939a7_69
                value_84 = _storage._copy_722c8d56560652(value_83, False)
                _roots.operands[0].append(value_84)
                return value_84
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
