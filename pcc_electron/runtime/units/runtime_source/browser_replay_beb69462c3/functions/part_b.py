# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164 = False
def fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, local_t2p_l24909_c23e21e6fe_0, local_t2p_l24910_b865f50288_1):
    "Generated function: fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164"
    global _linked_fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164, unit_767dd32693a4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164:
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164 = True
    with state._heap.frame(state, (local_t2p_l24909_c23e21e6fe_0, local_t2p_l24910_b865f50288_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l24911_5079b87d2f_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l24911_5079b87d2f_3)
                    value_6 = value_5
                local_t2p_l24912_77e3b46add_6 = _roots.bind(_Cell(value_6))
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
                        value_8 = local_t2p_l24912_77e3b46add_6.get()
                        if value_8 is None:
                            raise PortableFault(1, None)
                        value_9 = value_8.get()
                        value_10 = len(value_9.cells)
                        value_11 = int(value_10) & ((1 << 64) - 1)
                        value_12 = float(value_11)
                        value_13 = local_t2p_l24910_b865f50288_1.get()
                        value_14 = value_12 < value_13
                        value_15 = value_14
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_15:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = local_t2p_l24910_b865f50288_1.get()
                                value_17 = local_t2p_l24912_77e3b46add_6.get()
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_19 = len(value_18.cells)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                value_21 = float(value_20)
                                value_22 = value_16 - value_21
                                local_t2p_l24913_9bdc62d664_22 = value_22
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l24909_c23e21e6fe_0.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l24913_9bdc62d664_22
                                value_27 = value_26 > 65536.0
                                if value_27:
                                    value_28 = 65536.0
                                else:
                                    value_29 = local_t2p_l24913_9bdc62d664_22
                                    value_28 = value_29
                                value_30 = _Cell(value_28)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_f75aac13a1(state, value_25, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l24914_1291e8ed1a_31 = _roots.bind(_Cell(value_31))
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
                                value_33 = local_t2p_l24914_1291e8ed1a_31.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                value_36 = value_35 != ""
                                if value_36:
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = _Cell("t2p: native document input failed")
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_37)
                                        _stmt_stack[-1].append(value_38)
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
                                        def value_39():
                                            nonlocal local_t2p_l24913_9bdc62d664_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_40 = _Vector([], 0)
                                                    local_t2p_l24915_d4724fec72_40 = _roots.bind(_Cell(value_40))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_42 = _roots.keep(local_t2p_l24915_d4724fec72_40)
                                                value_43 = value_42
                                            return value_43
                                        value_44 = _roots.keep(value_39())
                                        _roots.operands[0].append(value_44)
                                        return value_44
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
                                value_45 = local_t2p_l24914_1291e8ed1a_31.get()
                                _stmt_stack[-1].append(value_45)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_46 = value_45.get()
                                _stmt_stack[-1].append(value_46)
                                value_47 = (value_46._fields[9].get() if value_46._addressed & (1 << 9) else value_46._fields[9])
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = len(value_48.cells)
                                value_50 = int(value_49) & ((1 << 64) - 1)
                                value_51 = float(value_50)
                                value_52 = value_51 == 0.0
                                if value_52:
                                    _stmt_stack.append([])
                                    try:
                                        value_53 = local_t2p_l24912_77e3b46add_6.get()
                                        _stmt_stack[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = len(value_54.cells)
                                        value_56 = int(value_55) & ((1 << 64) - 1)
                                        value_57 = float(value_56)
                                        value_58 = value_57 != 0.0
                                        if value_58:
                                            def value_59():
                                                nonlocal local_t2p_l24913_9bdc62d664_22
                                                _stmt_stack.append([])
                                                try:
                                                    value_60 = _Cell("t2p: truncated native document input")
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_60)
                                                    _stmt_stack[-1].append(value_61)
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
                                            value_59()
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
                                        def value_62():
                                            nonlocal local_t2p_l24913_9bdc62d664_22
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_63 = _Vector([], 0)
                                                    local_t2p_l24916_b1ddf2eaaa_63 = _roots.bind(_Cell(value_63))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_65 = _roots.keep(local_t2p_l24916_b1ddf2eaaa_63)
                                                value_66 = value_65
                                            return value_66
                                        value_67 = _roots.keep(value_62())
                                        _roots.operands[0].append(value_67)
                                        return value_67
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
                                    local_t2p_l24917_2614839933_67 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_69 = local_t2p_l24917_2614839933_67
                                            value_70 = local_t2p_l24914_1291e8ed1a_31.get()
                                            if value_70 is None:
                                                raise PortableFault(1, None)
                                            value_71 = value_70.get()
                                            value_72 = (value_71._fields[9].get() if value_71._addressed & (1 << 9) else value_71._fields[9])
                                            if value_72 is None:
                                                raise PortableFault(1, None)
                                            value_73 = value_72.get()
                                            value_74 = len(value_73.cells)
                                            value_75 = int(value_74) & ((1 << 64) - 1)
                                            value_76 = float(value_75)
                                            value_77 = value_69 < value_76
                                            value_78 = value_77
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_78:
                                            break
                                        try:
                                            def value_79():
                                                nonlocal local_t2p_l24913_9bdc62d664_22, local_t2p_l24917_2614839933_67
                                                with _roots.heap.statement_context:
                                                    value_80 = local_t2p_l24912_77e3b46add_6.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    if value_80 is None:
                                                        raise PortableFault(1, None)
                                                    value_81 = value_80.get()
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = local_t2p_l24914_1291e8ed1a_31.get()
                                                    _stmt_stack[-1].append(value_82)
                                                    if value_82 is None:
                                                        raise PortableFault(1, None)
                                                    value_83 = value_82.get()
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = (value_83._fields[9].get() if value_83._addressed & (1 << 9) else value_83._fields[9])
                                                    _stmt_stack[-1].append(value_84)
                                                    if value_84 is None:
                                                        raise PortableFault(1, None)
                                                    value_85 = value_84.get()
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = local_t2p_l24917_2614839933_67
                                                    value_87 = value_86
                                                    if math.isnan(value_87):
                                                        value_87 = 0
                                                    elif math.isinf(value_87):
                                                        value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                                    else:
                                                        value_87 = int(value_87)
                                                    value_88 = int(value_87) & ((1 << 64) - 1)
                                                    if value_88 < 0 or value_88 >= len(value_85.cells):
                                                        raise PortableFault(1, None)
                                                    value_89 = value_85.cells[value_88].get()
                                                    value_90 = value_81.capacity
                                                    try:
                                                        value_81.cells.append(_Cell(value_89))
                                                        value_91 = len(value_81.cells)
                                                        value_81.capacity = value_90 if value_91 <= value_90 else max(value_91, max(1, value_90 * 2))
                                                        if value_81.capacity != value_90:
                                                            value_81.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_79()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_92():
                                                nonlocal local_t2p_l24913_9bdc62d664_22, local_t2p_l24917_2614839933_67
                                                try:
                                                    value_93 = local_t2p_l24917_2614839933_67
                                                    value_94 = value_93 + 1.0
                                                    local_t2p_l24917_2614839933_67 = value_94
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_92()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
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
            try:
                value_95 = local_t2p_l24912_77e3b46add_6.get()
                _roots.operands[0].append(value_95)
                return value_95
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

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bfb8e3e1de = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bfb8e3e1de(state, local_t2p_l24964_2efafdc984_0, local_t2p_l24965_2ab33ef0a8_1, local_t2p_l24966_a62e6e2cea_2, local_t2p_l24967_53bf35e5f6_3) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bfb8e3e1de"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bfb8e3e1de, unit_26d83b3b3348, unit_502dee50c8d5
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bfb8e3e1de:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_f as unit_26d83b3b3348
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_1 as unit_502dee50c8d5
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_bfb8e3e1de = True
    with state._heap.frame(state, (local_t2p_l24964_2efafdc984_0, local_t2p_l24965_2ab33ef0a8_1, local_t2p_l24966_a62e6e2cea_2, local_t2p_l24967_53bf35e5f6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24964_2efafdc984_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l24965_2ab33ef0a8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24966_a62e6e2cea_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24967_53bf35e5f6_3.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0):
                        return unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_45b98ae8d8(state, _Cell(argument0))
                    def clone():
                        return value_14()
                    return _Function(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_45b98ae8d8, invoke, clone, state._function_code(unit_26d83b3b3348.fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_45b98ae8d8), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e7821ae59b(state)
                    def clone():
                        return value_17()
                    return _Function(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e7821ae59b, invoke, clone, state._function_code(fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e7821ae59b), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l24968_78173e8dde_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l24968_78173e8dde_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_502dee50c8d5.fn_t2p_rt_browser_replay_ts_replay_21984____9428750c18(state, value_7, value_9, value_11, value_13, value_16, value_19, value_24, value_25)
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

_linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_798fd55797 = False
def fn_t2p_rt_browser_replay_ts_hasInitialConte_798fd55797(state, local_t2p_l25060_f2a8422aea_0) -> bool:
    "Generated function: fn_t2p_rt_browser_replay_ts_hasInitialConte_798fd55797"
    global _linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_798fd55797, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_798fd55797:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_replay_ts_hasInitialConte_798fd55797 = True
    with state._heap.frame(state, (local_t2p_l25060_f2a8422aea_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l25060_f2a8422aea_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                local_t2p_l25061_021dbfc28f_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l25061_021dbfc28f_6.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[4].get() if value_9._addressed & (1 << 4) else value_9._fields[4])
                value_11 = value_10 == 0.0
                if value_11:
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
                value_12 = local_t2p_l25061_021dbfc28f_6.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("html")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_13, value_14, value_15)
                local_t2p_l25062_b5306261dc_16 = value_16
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
                value_18 = local_t2p_l25062_b5306261dc_16
                value_19 = value_18 < 0.0
                if value_19:
                    value_21 = -(1.0)
                    value_20 = value_21
                else:
                    value_22 = local_t2p_l25061_021dbfc28f_6.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l25062_b5306261dc_16
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell("body")
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__2c64bedaa2(state, value_23, value_25, value_26)
                    value_20 = value_27
                local_t2p_l25063_265f1796b0_27 = value_20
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
                value_29 = local_t2p_l25063_265f1796b0_27
                value_30 = value_29 < 0.0
                if value_30:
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l25064_d3f1112589_30 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = local_t2p_l25064_d3f1112589_30
                            value_33 = local_t2p_l25061_021dbfc28f_6.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_32 < value_39
                            value_41 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_41:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l25061_021dbfc28f_6.get()
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_46 = local_t2p_l25064_d3f1112589_30
                                    value_47 = value_46
                                    if math.isnan(value_47):
                                        value_47 = 0
                                    elif math.isinf(value_47):
                                        value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                    else:
                                        value_47 = int(value_47)
                                    value_48 = int(value_47) & ((1 << 64) - 1)
                                    if value_48 < 0 or value_48 >= len(value_45.cells):
                                        raise PortableFault(1, None)
                                    value_49 = value_45.cells[value_48].get()
                                    local_t2p_l25065_4dc45b9089_49 = _roots.bind(_Cell(value_49))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l25065_4dc45b9089_49.get()
                                    _stmt_stack[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                                    value_54 = value_53 != "#text"
                                    value_55 = value_54
                                    if value_54:
                                        value_56 = local_t2p_l25065_4dc45b9089_49.get()
                                        _stmt_stack[-1].append(value_56)
                                        if value_56 is None:
                                            raise PortableFault(1, None)
                                        value_57 = value_56.get()
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                                        value_59 = value_58 != "img"
                                        value_55 = value_59
                                    value_60 = value_55
                                    if value_55:
                                        value_61 = local_t2p_l25065_4dc45b9089_49.get()
                                        _stmt_stack[-1].append(value_61)
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                                        value_64 = value_63 != "svg"
                                        value_60 = value_64
                                    if value_60:
                                        def value_65():
                                            nonlocal local_t2p_l25062_b5306261dc_16, local_t2p_l25063_265f1796b0_27, local_t2p_l25064_d3f1112589_30
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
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
                                        value_65()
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
                                    value_66 = local_t2p_l25065_4dc45b9089_49.get()
                                    _stmt_stack[-1].append(value_66)
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                                    value_69 = value_68 == "#text"
                                    value_70 = value_69
                                    if value_69:
                                        value_71 = local_t2p_l25065_4dc45b9089_49.get()
                                        _stmt_stack[-1].append(value_71)
                                        if value_71 is None:
                                            raise PortableFault(1, None)
                                        value_72 = value_71.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = (value_72._fields[4].get() if value_72._addressed & (1 << 4) else value_72._fields[4])
                                        value_74 = value_73 == ""
                                        value_70 = value_74
                                    if value_70:
                                        def value_75():
                                            nonlocal local_t2p_l25062_b5306261dc_16, local_t2p_l25063_265f1796b0_27, local_t2p_l25064_d3f1112589_30
                                            _stmt_stack.append([])
                                            try:
                                                raise _Continue()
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
                                        value_75()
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
                                    value_76 = local_t2p_l25065_4dc45b9089_49.get()
                                    if value_76 is None:
                                        raise PortableFault(1, None)
                                    value_77 = value_76.get()
                                    value_78 = (value_77._fields[5].get() if value_77._addressed & (1 << 5) else value_77._fields[5])
                                    local_t2p_l25066_631ad8e275_78 = value_78
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_80 = local_t2p_l25066_631ad8e275_78
                                            value_81 = value_80 > 0.0
                                            value_82 = value_81
                                            if value_81:
                                                value_83 = local_t2p_l25066_631ad8e275_78
                                                value_84 = local_t2p_l25063_265f1796b0_27
                                                value_85 = value_83 != value_84
                                                value_82 = value_85
                                            value_86 = value_82
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_86:
                                            break
                                        try:
                                            def value_87():
                                                nonlocal local_t2p_l25062_b5306261dc_16, local_t2p_l25063_265f1796b0_27, local_t2p_l25064_d3f1112589_30, local_t2p_l25066_631ad8e275_78
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_88 = local_t2p_l25061_021dbfc28f_6.get()
                                                        if value_88 is None:
                                                            raise PortableFault(1, None)
                                                        value_89 = value_88.get()
                                                        value_90 = (value_89._fields[1].get() if value_89._addressed & (1 << 1) else value_89._fields[1])
                                                        if value_90 is None:
                                                            raise PortableFault(1, None)
                                                        value_91 = value_90.get()
                                                        value_92 = local_t2p_l25066_631ad8e275_78
                                                        value_93 = value_92
                                                        if math.isnan(value_93):
                                                            value_93 = 0
                                                        elif math.isinf(value_93):
                                                            value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                        else:
                                                            value_93 = int(value_93)
                                                        value_94 = int(value_93) & ((1 << 64) - 1)
                                                        if value_94 < 0 or value_94 >= len(value_91.cells):
                                                            raise PortableFault(1, None)
                                                        value_95 = value_91.cells[value_94].get()
                                                        local_t2p_l25067_c7403d26f3_95 = value_95
                                                        _roots.scopes[-1].append(local_t2p_l25067_c7403d26f3_95)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_97 = local_t2p_l25067_c7403d26f3_95
                                                        if value_97 is None:
                                                            raise PortableFault(1, None)
                                                        value_98 = value_97.get()
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = (value_98._fields[2].get() if value_98._addressed & (1 << 2) else value_98._fields[2])
                                                        value_100 = value_99 == "script"
                                                        value_101 = value_100
                                                        if not value_100:
                                                            value_102 = local_t2p_l25067_c7403d26f3_95
                                                            if value_102 is None:
                                                                raise PortableFault(1, None)
                                                            value_103 = value_102.get()
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
                                                            value_105 = value_104 == "style"
                                                            value_101 = value_105
                                                        value_106 = value_101
                                                        if not value_101:
                                                            value_107 = local_t2p_l25067_c7403d26f3_95
                                                            if value_107 is None:
                                                                raise PortableFault(1, None)
                                                            value_108 = value_107.get()
                                                            _stmt_stack[-1].append(value_108)
                                                            value_109 = (value_108._fields[2].get() if value_108._addressed & (1 << 2) else value_108._fields[2])
                                                            value_110 = value_109 == "template"
                                                            value_106 = value_110
                                                        value_111 = value_106
                                                        if not value_106:
                                                            value_112 = local_t2p_l25061_021dbfc28f_6.get()
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = _Cell(value_112)
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = local_t2p_l25066_631ad8e275_78
                                                            value_115 = _Cell(value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = _Cell("hidden")
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_113, value_115, value_116)
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = value_117.tag
                                                            value_119 = value_118 != 1
                                                            value_111 = value_119
                                                        if value_111:
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                    try:
                                                        value_120 = local_t2p_l25067_c7403d26f3_95
                                                        if value_120 is None:
                                                            raise PortableFault(1, None)
                                                        value_121 = value_120.get()
                                                        value_122 = (value_121._fields[5].get() if value_121._addressed & (1 << 5) else value_121._fields[5])
                                                        local_t2p_l25066_631ad8e275_78 = value_122
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            value_87()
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
                                    value_123 = local_t2p_l25066_631ad8e275_78
                                    value_124 = local_t2p_l25063_265f1796b0_27
                                    value_125 = value_123 == value_124
                                    if value_125:
                                        def value_126():
                                            nonlocal local_t2p_l25062_b5306261dc_16, local_t2p_l25063_265f1796b0_27, local_t2p_l25064_d3f1112589_30, local_t2p_l25066_631ad8e275_78
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_127 = local_t2p_l25065_4dc45b9089_49.get()
                                                    _stmt_stack[-1].append(value_127)
                                                    if value_127 is None:
                                                        raise PortableFault(1, None)
                                                    value_128 = value_127.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                                    value_130 = value_129 != "#text"
                                                    if value_130:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(True)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_131 = local_t2p_l25065_4dc45b9089_49.get()
                                                            if value_131 is None:
                                                                raise PortableFault(1, None)
                                                            value_132 = value_131.get()
                                                            value_133 = (value_132._fields[4].get() if value_132._addressed & (1 << 4) else value_132._fields[4])
                                                            value_134 = value_133.encode('utf-16-le')
                                                            def value_135(raw):
                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                            value_136 = value_135(value_134)
                                                            local_t2p_l25068_5cf0396332_136 = _roots.bind(_Cell(value_136))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_138 = _roots.keep(local_t2p_l25068_5cf0396332_136)
                                                        value_139 = value_138
                                                    local_t2p_l25069_230faa1613_139 = value_139
                                                    _roots.scopes[-1].append(local_t2p_l25069_230faa1613_139)
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l25070_6dcdb4fc91_140 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_142 = local_t2p_l25070_6dcdb4fc91_140
                                                                value_143 = local_t2p_l25069_230faa1613_139
                                                                if value_143 is None:
                                                                    raise PortableFault(1, None)
                                                                value_144 = value_143.get()
                                                                value_145 = len(value_144.cells)
                                                                value_146 = int(value_145) & ((1 << 64) - 1)
                                                                value_147 = float(value_146)
                                                                value_148 = value_142 < value_147
                                                                value_149 = value_148
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_149:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_150 = local_t2p_l25069_230faa1613_139
                                                                    if value_150 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_151 = value_150.get()
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = local_t2p_l25070_6dcdb4fc91_140
                                                                    value_153 = value_152
                                                                    if math.isnan(value_153):
                                                                        value_153 = 0
                                                                    elif math.isinf(value_153):
                                                                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                                                    else:
                                                                        value_153 = int(value_153)
                                                                    value_154 = int(value_153) & ((1 << 64) - 1)
                                                                    if value_154 < 0 or value_154 >= len(value_151.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_155 = value_151.cells[value_154].get()
                                                                    value_156 = value_155 != 9.0
                                                                    value_157 = value_156
                                                                    if value_156:
                                                                        value_158 = local_t2p_l25069_230faa1613_139
                                                                        if value_158 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_159 = value_158.get()
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = local_t2p_l25070_6dcdb4fc91_140
                                                                        value_161 = value_160
                                                                        if math.isnan(value_161):
                                                                            value_161 = 0
                                                                        elif math.isinf(value_161):
                                                                            value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                                                                        else:
                                                                            value_161 = int(value_161)
                                                                        value_162 = int(value_161) & ((1 << 64) - 1)
                                                                        if value_162 < 0 or value_162 >= len(value_159.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_163 = value_159.cells[value_162].get()
                                                                        value_164 = value_163 != 10.0
                                                                        value_157 = value_164
                                                                    value_165 = value_157
                                                                    if value_157:
                                                                        value_166 = local_t2p_l25069_230faa1613_139
                                                                        if value_166 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_167 = value_166.get()
                                                                        _stmt_stack[-1].append(value_167)
                                                                        value_168 = local_t2p_l25070_6dcdb4fc91_140
                                                                        value_169 = value_168
                                                                        if math.isnan(value_169):
                                                                            value_169 = 0
                                                                        elif math.isinf(value_169):
                                                                            value_169 = ((1 << 64) - 1) if value_169 > 0 else 0
                                                                        else:
                                                                            value_169 = int(value_169)
                                                                        value_170 = int(value_169) & ((1 << 64) - 1)
                                                                        if value_170 < 0 or value_170 >= len(value_167.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_171 = value_167.cells[value_170].get()
                                                                        value_172 = value_171 != 12.0
                                                                        value_165 = value_172
                                                                    value_173 = value_165
                                                                    if value_165:
                                                                        value_174 = local_t2p_l25069_230faa1613_139
                                                                        if value_174 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_175 = value_174.get()
                                                                        _stmt_stack[-1].append(value_175)
                                                                        value_176 = local_t2p_l25070_6dcdb4fc91_140
                                                                        value_177 = value_176
                                                                        if math.isnan(value_177):
                                                                            value_177 = 0
                                                                        elif math.isinf(value_177):
                                                                            value_177 = ((1 << 64) - 1) if value_177 > 0 else 0
                                                                        else:
                                                                            value_177 = int(value_177)
                                                                        value_178 = int(value_177) & ((1 << 64) - 1)
                                                                        if value_178 < 0 or value_178 >= len(value_175.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_179 = value_175.cells[value_178].get()
                                                                        value_180 = value_179 != 13.0
                                                                        value_173 = value_180
                                                                    value_181 = value_173
                                                                    if value_173:
                                                                        value_182 = local_t2p_l25069_230faa1613_139
                                                                        if value_182 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_183 = value_182.get()
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = local_t2p_l25070_6dcdb4fc91_140
                                                                        value_185 = value_184
                                                                        if math.isnan(value_185):
                                                                            value_185 = 0
                                                                        elif math.isinf(value_185):
                                                                            value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                                                                        else:
                                                                            value_185 = int(value_185)
                                                                        value_186 = int(value_185) & ((1 << 64) - 1)
                                                                        if value_186 < 0 or value_186 >= len(value_183.cells):
                                                                            raise PortableFault(1, None)
                                                                        value_187 = value_183.cells[value_186].get()
                                                                        value_188 = value_187 != 32.0
                                                                        value_181 = value_188
                                                                    if value_181:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Return(True)
                                                                    else:
                                                                        pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_189 = local_t2p_l25070_6dcdb4fc91_140
                                                                    value_190 = value_189 + 1.0
                                                                    local_t2p_l25070_6dcdb4fc91_140 = value_190
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                        value_126()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_191 = local_t2p_l25064_d3f1112589_30
                                value_192 = value_191 + 1.0
                                local_t2p_l25064_d3f1112589_30 = value_192
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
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

_linked_fn_t2p_rt_browser_replay_ts_windowEvent_199_cbba537ceb = False
def fn_t2p_rt_browser_replay_ts_windowEvent_199_cbba537ceb(state, local_t2p_l25096_630b6e9a10_0, local_t2p_l25097_849363281d_1) -> float:
    "Generated function: fn_t2p_rt_browser_replay_ts_windowEvent_199_cbba537ceb"
    global _linked_fn_t2p_rt_browser_replay_ts_windowEvent_199_cbba537ceb, unit_0090fdfaaad8, unit_64879266731e, unit_767dd32693a4, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_replay_ts_windowEvent_199_cbba537ceb:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_d as unit_0090fdfaaad8
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_7 as unit_64879266731e
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_replay_ts_windowEvent_199_cbba537ceb = True
    with state._heap.frame(state, (local_t2p_l25096_630b6e9a10_0, local_t2p_l25097_849363281d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("/dev/stdin")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("r")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_2c1baa2765(state, value_3, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l25098_30d701f197_6 = value_6
                _roots.scopes[-1].append(local_t2p_l25098_30d701f197_6)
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
                value_8 = local_t2p_l25098_30d701f197_6
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                value_11 = value_10 != ""
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: document event channel unavailable")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                        _stmt_stack[-1].append(value_13)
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
                        value_14 = -(1.0)
                        raise _Return(value_14)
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
                        value_15 = local_t2p_l25098_30d701f197_6
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = (value_16._fields[9].get() if value_16._addressed & (1 << 9) else value_16._fields[9])
                        value_18 = local_t2p_l25098_30d701f197_6
                        if value_18 is None:
                            raise PortableFault(1, None)
                        value_19 = value_18.get()
                        value_20 = (value_19._fields[10].get() if value_19._addressed & (1 << 10) else value_19._fields[10])
                        value_21 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_17, value_20)
                        local_t2p_l25099_ba366187ab_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l25099_ba366187ab_21)
                    value_24 = value_23
                local_t2p_l25100_5827e146b7_24 = value_24
                _roots.scopes[-1].append(local_t2p_l25100_5827e146b7_24)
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
                value_26 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_28 = local_t2p_l25097_849363281d_1.get()
                                        local_t2p_l25101_4ad3b87276_28 = value_28
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_30 = local_t2p_l25101_4ad3b87276_28
                                    value_31 = value_30 == 0.0
                                    if value_31:
                                        value_32 = "0"
                                    else:
                                        value_33 = local_t2p_l25101_4ad3b87276_28
                                        value_34 = _roots.keep(_t2p_float_text(value_33, 64, "Decimal"))
                                        value_32 = value_34
                                    value_35 = _roots.keep(value_32)
                                value_36 = "T2_BROWSER_READY " + value_35
                                value_37 = value_36 + " "
                                with _roots.heap.scope_context:
                                    try:
                                        value_38 = local_t2p_l25096_630b6e9a10_0.get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[10].get() if value_39._addressed & (1 << 10) else value_39._fields[10])
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                                        local_t2p_l25102_26f784a0f8_42 = value_42
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_44 = local_t2p_l25102_26f784a0f8_42
                                    value_45 = value_44 == 0.0
                                    if value_45:
                                        value_46 = "0"
                                    else:
                                        value_47 = local_t2p_l25102_26f784a0f8_42
                                        value_48 = _roots.keep(_t2p_float_text(value_47, 64, "Decimal"))
                                        value_46 = value_48
                                    value_49 = _roots.keep(value_46)
                                value_50 = value_37 + value_49
                                value_51 = _roots.keep(value_50)
                                sys.stdout.write(" ".join([value_51]) + "\n")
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
                                value_52 = local_t2p_l25100_5827e146b7_24
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(16.0)
                                _stmt_stack[-1].append(value_54)
                                value_55 = fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_53, value_54)
                                _stmt_stack[-1].append(value_55)
                                local_t2p_l25103_ea394bf7a0_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l25103_ea394bf7a0_55)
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
                                value_57 = local_t2p_l25103_ea394bf7a0_55
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = len(value_58.cells)
                                value_60 = int(value_59) & ((1 << 64) - 1)
                                value_61 = float(value_60)
                                value_62 = value_61 == 0.0
                                if value_62:
                                    _stmt_stack.append([])
                                    try:
                                        value_63 = -(1.0)
                                        raise _Return(value_63)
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
                                value_64 = local_t2p_l25103_ea394bf7a0_55
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(12.0)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_65, value_66)
                                local_t2p_l25104_98e73b1803_67 = value_67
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
                                value_69 = local_t2p_l25104_98e73b1803_67
                                value_70 = value_69 > 8192.0
                                if value_70:
                                    _stmt_stack.append([])
                                    try:
                                        value_71 = _Cell("t2p: oversized native event")
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_71)
                                        _stmt_stack[-1].append(value_72)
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
                                        value_73 = -(1.0)
                                        raise _Return(value_73)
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
                                value_74 = local_t2p_l25100_5827e146b7_24
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = local_t2p_l25104_98e73b1803_67
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = fn_t2p_rt_browser_replay_ts_inputBytes_3013_159fb88164(state, value_75, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l25105_c6c27d1fdc_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l25105_c6c27d1fdc_78)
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
                                value_80 = local_t2p_l25096_630b6e9a10_0.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l25097_849363281d_1.get()
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = local_t2p_l25103_ea394bf7a0_55
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = local_t2p_l25105_c6c27d1fdc_78
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_64879266731e.fn_t2p_rt_browser_replay_ts_jsBrowserWindow_4e02469e7d(state, value_81, value_83, value_85, value_87)
                                if value_88:
                                    value_90 = local_t2p_l25103_ea394bf7a0_55
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_0090fdfaaad8.fn_t2p_rt_browser_replay_ts_word_3539____dabcb794dc(state, value_91, value_92)
                                    value_89 = value_93
                                else:
                                    value_94 = -(1.0)
                                    value_89 = value_94
                                raise _Return(value_89)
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
                    except _Thrown as value_27:
                        raise
                except BaseException as value_27:
                    value_26 = value_27
                if not isinstance(value_26, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_26):
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l25100_5827e146b7_24
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_a11f909cdc(state, value_96)
                                _stmt_stack[-1].append(value_97)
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
                    except BaseException as value_27:
                        value_26 = value_27
                if value_26 is not None:
                    raise value_26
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e7821ae59b(state) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_8_e7821ae59b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95(state, local_t2p_l25272_1d135a831d_0, local_t2p_l25273_2b3a4ca7c1_1, local_t2p_l25274_0f6c180218_2):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95 = True
    with state._heap.frame(state, (local_t2p_l25272_1d135a831d_0, local_t2p_l25273_2b3a4ca7c1_1, local_t2p_l25274_0f6c180218_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l25272_1d135a831d_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l25274_0f6c180218_2.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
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
                value_10 = value_7.cells[value_9].get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = value_5.capacity
                try:
                    value_5.cells.append(_Cell(value_11))
                    value_13 = len(value_5.cells)
                    value_5.capacity = value_12 if value_13 <= value_12 else max(value_13, max(1, value_12 * 2))
                    if value_5.capacity != value_12:
                        value_5.owner = object()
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
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652(state, local_t2p_l25291_526d71ef37_0, local_t2p_l25292_83b61c1b2b_1, local_t2p_l25293_67bebe9ab8_2, local_t2p_l25294_872031fe20_3, local_t2p_l25295_cf14502578_4, local_t2p_l25296_2f4839bc51_5, local_t2p_l25297_fd12d4c5aa_6, local_t2p_l25298_b0d497bc17_7, local_t2p_l25299_fe500d3407_8, local_t2p_l25300_1ee2e9b727_9, local_t2p_l25301_fa72662f5f_10, local_t2p_l25302_198cc80a37_11, local_t2p_l25303_8eb68953c7_12) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652, unit_211ccd2b3946, unit_41a0f735a912, unit_59bd8e19b0fc, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_e5f333c942a7, unit_eb829ee37b31, unit_edcfcb5b6843, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_5 as unit_211ccd2b3946
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_electron.runtime.units.runtime_source import context_bridge_321602385b as unit_59bd8e19b0fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_3 as unit_e5f333c942a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a2a94ee652 = True
    with state._heap.frame(state, (local_t2p_l25291_526d71ef37_0, local_t2p_l25292_83b61c1b2b_1, local_t2p_l25293_67bebe9ab8_2, local_t2p_l25294_872031fe20_3, local_t2p_l25295_cf14502578_4, local_t2p_l25296_2f4839bc51_5, local_t2p_l25297_fd12d4c5aa_6, local_t2p_l25298_b0d497bc17_7, local_t2p_l25299_fe500d3407_8, local_t2p_l25300_1ee2e9b727_9, local_t2p_l25301_fa72662f5f_10, local_t2p_l25302_198cc80a37_11, local_t2p_l25303_8eb68953c7_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l25302_198cc80a37_11.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMain_9_db9327b444(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l25304_3be8444761_16 = value_16
                _roots.scopes[-1].append(local_t2p_l25304_3be8444761_16)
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
                        value_18 = _Vector([], 0)
                        local_t2p_l25305_f2a50c45a1_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l25305_f2a50c45a1_18)
                    value_21 = value_20
                local_t2p_l25306_3e0f161450_21 = value_21
                _roots.scopes[-1].append(local_t2p_l25306_3e0f161450_21)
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
                value_23 = local_t2p_l25297_fd12d4c5aa_6.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l25304_3be8444761_16
                value_26 = value_24.capacity
                try:
                    value_24.cells.append(_Cell(value_25))
                    value_27 = len(value_24.cells)
                    value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                    if value_24.capacity != value_26:
                        value_24.owner = object()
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
                value_28 = local_t2p_l25304_3be8444761_16
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l25292_83b61c1b2b_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, value_29, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l25307_6fe5053b22_32 = value_32
                _roots.scopes[-1].append(local_t2p_l25307_6fe5053b22_32)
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
                value_34 = local_t2p_l25304_3be8444761_16
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l25293_67bebe9ab8_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainSt_1b25fb540d(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l25308_992f58d9e2_38 = value_38
                _roots.scopes[-1].append(local_t2p_l25308_992f58d9e2_38)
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
                value_40 = local_t2p_l25304_3be8444761_16
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[5].get() if value_41._addressed & (1 << 5) else value_41._fields[5])
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l25294_872031fe20_3.get()
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l25295_cf14502578_4.get()
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l25296_2f4839bc51_5.get()
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l25301_fa72662f5f_10.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l25306_3e0f161450_21
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l25307_6fe5053b22_32
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l25308_992f58d9e2_38
                value_59 = _storage._copy_722c8d56560652(value_58, False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                    def invoke():
                        return unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6)
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _storage._copy_722c8d56560652(value_72, True)
                        value_74 = _Cell(value_73)
                        value_75 = capture6.get()
                        value_76 = _storage._copy_722c8d56560652(value_75, True)
                        value_77 = _Cell(value_76)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_74, value_77)
                    return _Function(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc, invoke, clone, state._function_code(unit_e5f333c942a7.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                value_78 = _roots.keep(value_61(value_46, value_48, value_50, value_52, value_54, value_57, value_60))
                if value_44 is None:
                    raise PortableFault(1, None)
                value_79 = value_44.invoke(value_78)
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
            _stmt_stack.append([])
            try:
                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDrainJobs_407234____79babeff4a(state)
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
                value_81 = local_t2p_l25301_fa72662f5f_10.get()
                _stmt_stack[-1].append(value_81)
                if value_81 is None:
                    raise PortableFault(1, None)
                value_82 = value_81.get()
                _stmt_stack[-1].append(value_82)
                value_83 = len(value_82.cells)
                value_84 = int(value_83) & ((1 << 64) - 1)
                value_85 = float(value_84)
                value_86 = value_85 > 0.0
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l25301_fa72662f5f_10.get()
                        _stmt_stack[-1].append(value_87)
                        if value_87 is None:
                            raise PortableFault(1, None)
                        value_88 = value_87.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = 0.0
                        if math.isnan(value_89):
                            value_89 = 0
                        elif math.isinf(value_89):
                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                        else:
                            value_89 = int(value_89)
                        value_90 = int(value_89) & ((1 << 64) - 1)
                        if value_90 < 0 or value_90 >= len(value_88.cells):
                            raise PortableFault(1, None)
                        value_91 = value_88.cells[value_90].get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _storage._copy_722c8d56560652(value_91, False)
                        _stmt_stack[-1].append(value_92)
                        raise _Thrown("_exception_722c8d56560652", value_92, True)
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
                value_93 = local_t2p_l25304_3be8444761_16
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                _stmt_stack[-1].append(value_94)
                value_95 = (value_94._fields[8].get() if value_94._addressed & (1 << 8) else value_94._fields[8])
                _stmt_stack[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _stmt_stack[-1].append(value_96)
                value_97 = len(value_96.cells)
                value_98 = int(value_97) & ((1 << 64) - 1)
                value_99 = float(value_98)
                value_100 = value_99 != 1.0
                value_101 = value_100
                if not value_100:
                    value_102 = local_t2p_l25299_fe500d3407_8.get()
                    _stmt_stack[-1].append(value_102)
                    if value_102 is None:
                        raise PortableFault(1, None)
                    value_103 = value_102.get()
                    _stmt_stack[-1].append(value_103)
                    value_104 = len(value_103.cells)
                    value_105 = int(value_104) & ((1 << 64) - 1)
                    value_106 = float(value_105)
                    value_107 = value_106 != 1.0
                    value_101 = value_107
                value_108 = value_101
                if not value_101:
                    value_109 = local_t2p_l25300_1ee2e9b727_9.get()
                    _stmt_stack[-1].append(value_109)
                    if value_109 is None:
                        raise PortableFault(1, None)
                    value_110 = value_109.get()
                    _stmt_stack[-1].append(value_110)
                    value_111 = len(value_110.cells)
                    value_112 = int(value_111) & ((1 << 64) - 1)
                    value_113 = float(value_112)
                    value_114 = value_113 != 1.0
                    value_108 = value_114
                value_115 = value_108
                if not value_108:
                    value_116 = local_t2p_l25304_3be8444761_16
                    if value_116 is None:
                        raise PortableFault(1, None)
                    value_117 = value_116.get()
                    _stmt_stack[-1].append(value_117)
                    value_118 = (value_117._fields[6].get() if value_117._addressed & (1 << 6) else value_117._fields[6])
                    _stmt_stack[-1].append(value_118)
                    if value_118 is None:
                        raise PortableFault(1, None)
                    value_119 = value_118.get()
                    _stmt_stack[-1].append(value_119)
                    value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                    _stmt_stack[-1].append(value_120)
                    if value_120 is None:
                        raise PortableFault(1, None)
                    value_121 = value_120.get()
                    _stmt_stack[-1].append(value_121)
                    value_122 = len(value_121.cells)
                    value_123 = int(value_122) & ((1 << 64) - 1)
                    value_124 = float(value_123)
                    value_125 = value_124 == 0.0
                    value_115 = value_125
                if value_115:
                    _stmt_stack.append([])
                    try:
                        value_126 = _Cell("t2p: original main did not register its window and IPC handlers")
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_126)
                        _stmt_stack[-1].append(value_127)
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
                try:
                    local_t2p_l25309_55b84b226f_127 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_129 = local_t2p_l25309_55b84b226f_127
                            value_130 = local_t2p_l25306_3e0f161450_21
                            if value_130 is None:
                                raise PortableFault(1, None)
                            value_131 = value_130.get()
                            value_132 = len(value_131.cells)
                            value_133 = int(value_132) & ((1 << 64) - 1)
                            value_134 = float(value_133)
                            value_135 = value_129 < value_134
                            value_136 = value_135
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_136:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_137 = local_t2p_l25304_3be8444761_16
                                if value_137 is None:
                                    raise PortableFault(1, None)
                                value_138 = value_137.get()
                                _stmt_stack[-1].append(value_138)
                                value_139 = (value_138._fields[6].get() if value_138._addressed & (1 << 6) else value_138._fields[6])
                                _stmt_stack[-1].append(value_139)
                                if value_139 is None:
                                    raise PortableFault(1, None)
                                value_140 = value_139.get()
                                _stmt_stack[-1].append(value_140)
                                value_141 = (value_140._fields[0].get() if value_140._addressed & (1 << 0) else value_140._fields[0])
                                _stmt_stack[-1].append(value_141)
                                value_142 = _storage._copy_722c8d56560652(value_141, False)
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("removeHandler")
                                _stmt_stack[-1].append(value_144)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_145 = local_t2p_l25306_3e0f161450_21
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = local_t2p_l25309_55b84b226f_127
                                        value_148 = value_147
                                        if math.isnan(value_148):
                                            value_148 = 0
                                        elif math.isinf(value_148):
                                            value_148 = ((1 << 64) - 1) if value_148 > 0 else 0
                                        else:
                                            value_148 = int(value_148)
                                        value_149 = int(value_148) & ((1 << 64) - 1)
                                        if value_149 < 0 or value_149 >= len(value_146.cells):
                                            raise PortableFault(1, None)
                                        value_150 = value_146.cells[value_149].get()
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _Cell(value_152)
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _roots.keep(_Vector([value_153], 1))
                                        local_t2p_l25310_7e691439fb_154 = _roots.bind(_Cell(value_154))
                                    value_156 = _roots.keep(local_t2p_l25310_7e691439fb_154)
                                    value_157 = value_156
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_143, value_144, value_158)
                                _stmt_stack[-1].append(value_159)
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
                                value_160 = local_t2p_l25309_55b84b226f_127
                                value_161 = value_160 + 1.0
                                local_t2p_l25309_55b84b226f_127 = value_161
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
            try:
                value_162 = local_t2p_l25304_3be8444761_16
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                value_164 = (value_163._fields[8].get() if value_163._addressed & (1 << 8) else value_163._fields[8])
                if value_164 is None:
                    raise PortableFault(1, None)
                value_165 = value_164.get()
                value_166 = 0.0
                if math.isnan(value_166):
                    value_166 = 0
                elif math.isinf(value_166):
                    value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                else:
                    value_166 = int(value_166)
                value_167 = int(value_166) & ((1 << 64) - 1)
                if value_167 < 0 or value_167 >= len(value_165.cells):
                    raise PortableFault(1, None)
                value_168 = value_165.cells[value_167].get()
                local_t2p_l25311_1c309fde3c_168 = value_168
                _roots.scopes[-1].append(local_t2p_l25311_1c309fde3c_168)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l25299_fe500d3407_8.get()
                _stmt_stack[-1].append(value_170)
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                value_172 = 0.0
                if math.isnan(value_172):
                    value_172 = 0
                elif math.isinf(value_172):
                    value_172 = ((1 << 64) - 1) if value_172 > 0 else 0
                else:
                    value_172 = int(value_172)
                value_173 = int(value_172) & ((1 << 64) - 1)
                if value_173 < 0 or value_173 >= len(value_171.cells):
                    raise PortableFault(1, None)
                value_174 = value_171.cells[value_173].get()
                _stmt_stack[-1].append(value_174)
                if value_174 is None:
                    raise PortableFault(1, None)
                value_175 = value_174.get()
                _stmt_stack[-1].append(value_175)
                value_176 = (value_175._fields[1].get() if value_175._addressed & (1 << 1) else value_175._fields[1])
                _stmt_stack[-1].append(value_176)
                value_177 = _storage._copy_722c8d56560652(value_176, False)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("webPreferences")
                _stmt_stack[-1].append(value_179)
                value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("additionalArguments")
                _stmt_stack[-1].append(value_182)
                value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_181, value_182)
                _stmt_stack[-1].append(value_183)
                local_t2p_l25312_ad56e13930_183 = value_183
                _roots.scopes[-1].append(local_t2p_l25312_ad56e13930_183)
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
                        value_185 = _Vector([], 0)
                        local_t2p_l25313_5c5ebc4494_185 = _roots.bind(_Cell(value_185))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_187 = _roots.keep(local_t2p_l25313_5c5ebc4494_185)
                    value_188 = value_187
                local_t2p_l25314_22b1c209ff_188 = value_188
                _roots.scopes[-1].append(local_t2p_l25314_22b1c209ff_188)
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
                    local_t2p_l25315_59d5ae7df7_189 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        _stmt_stack.append([])
                        try:
                            value_191 = local_t2p_l25315_59d5ae7df7_189
                            value_192 = local_t2p_l25312_ad56e13930_183
                            value_193 = _storage._copy_722c8d56560652(value_192, False)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_194)
                            value_196 = value_191 < value_195
                            value_197 = value_196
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
                        if not value_197:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_198 = local_t2p_l25312_ad56e13930_183
                                    value_199 = _storage._copy_722c8d56560652(value_198, False)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = local_t2p_l25315_59d5ae7df7_189
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_200, value_202)
                                    _stmt_stack[-1].append(value_203)
                                    local_t2p_l25316_13e8c66d1e_203 = value_203
                                    _roots.scopes[-1].append(local_t2p_l25316_13e8c66d1e_203)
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
                                    value_205 = local_t2p_l25316_13e8c66d1e_203
                                    value_206 = _storage._read_tag_722c8d56560652(value_205, _roots.operands[-1])
                                    value_207 = value_206 != 4
                                    if value_207:
                                        def value_208():
                                            nonlocal local_t2p_l25315_59d5ae7df7_189
                                            with _roots.heap.statement_context:
                                                value_209 = _Cell("t2p: original preload argument is not a string")
                                                _stmt_stack[-1].append(value_209)
                                                value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_209)
                                                _stmt_stack[-1].append(value_210)
                                            with _roots.heap.statement_context:
                                                raise _Return(None)
                                        value_208()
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
                                    value_211 = local_t2p_l25314_22b1c209ff_188
                                    if value_211 is None:
                                        raise PortableFault(1, None)
                                    value_212 = value_211.get()
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = local_t2p_l25316_13e8c66d1e_203
                                    if value_213.tag != 4:
                                        raise PortableFault(1, None)
                                    value_214 = value_213._read(0)
                                    value_215 = value_212.capacity
                                    try:
                                        value_212.cells.append(_Cell(value_214))
                                        value_216 = len(value_212.cells)
                                        value_212.capacity = value_215 if value_216 <= value_215 else max(value_216, max(1, value_215 * 2))
                                        if value_212.capacity != value_215:
                                            value_212.owner = object()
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
                                value_217 = local_t2p_l25315_59d5ae7df7_189
                                value_218 = value_217 + 1.0
                                local_t2p_l25315_59d5ae7df7_189 = value_218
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
                value_219 = local_t2p_l25303_8eb68953c7_12.get()
                _stmt_stack[-1].append(value_219)
                if value_219 is None:
                    raise PortableFault(1, None)
                value_220 = value_219.get()
                _stmt_stack[-1].append(value_220)
                value_221 = (value_220._fields[0].get() if value_220._addressed & (1 << 0) else value_220._fields[0])
                _stmt_stack[-1].append(value_221)
                if value_221 is None:
                    raise PortableFault(1, None)
                value_222 = value_221.get()
                _stmt_stack[-1].append(value_222)
                value_223 = (value_222._fields[0].get() if value_222._addressed & (1 << 0) else value_222._fields[0])
                _stmt_stack[-1].append(value_223)
                value_224 = _storage._copy_722c8d56560652(value_223, False)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = local_t2p_l25314_22b1c209ff_188
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                with _roots.heap.scope_context:
                    try:
                        value_228 = local_t2p_l25303_8eb68953c7_12.get()
                        if value_228 is None:
                            raise PortableFault(1, None)
                        value_229 = value_228.get()
                        value_230 = (value_229._fields[3].get() if value_229._addressed & (1 << 3) else value_229._fields[3])
                        if value_230 is None:
                            raise PortableFault(1, None)
                        value_231 = value_230.get()
                        value_232 = (value_231._fields[6].get() if value_231._addressed & (1 << 6) else value_231._fields[6])
                        value_233 = unit_59bd8e19b0fc.Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(value_232)
                        local_t2p_l25317_74dc743128_233 = _roots.bind(_Cell(value_233))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_235 = _roots.keep(local_t2p_l25317_74dc743128_233)
                    value_236 = value_235
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = local_t2p_l25298_b0d497bc17_7.get()
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l25304_3be8444761_16
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = local_t2p_l25311_1c309fde3c_168
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                def value_244(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_245 = capture0.get()
                        value_246 = _Cell(value_245)
                        value_247 = capture1.get()
                        value_248 = _Cell(value_247)
                        value_249 = capture2.get()
                        value_250 = _Cell(value_249)
                        return value_244(value_246, value_248, value_250)
                    return _Function(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260, invoke, clone, state._function_code(unit_211ccd2b3946.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a71b959260), (state, capture0, capture1, capture2,))
                value_251 = _roots.keep(value_244(value_239, value_241, value_243))
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadOwne_2e8826e0a7(state, value_225, value_227, value_237, value_252)
                _stmt_stack[-1].append(value_253)
                local_t2p_l25318_dc6997835a_253 = value_253
                _roots.scopes[-1].append(local_t2p_l25318_dc6997835a_253)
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
                value_255 = local_t2p_l25298_b0d497bc17_7.get()
                _stmt_stack[-1].append(value_255)
                if value_255 is None:
                    raise PortableFault(1, None)
                value_256 = value_255.get()
                _stmt_stack[-1].append(value_256)
                value_257 = local_t2p_l25318_dc6997835a_253
                value_258 = value_256.capacity
                try:
                    value_256.cells.append(_Cell(value_257))
                    value_259 = len(value_256.cells)
                    value_256.capacity = value_258 if value_259 <= value_258 else max(value_259, max(1, value_258 * 2))
                    if value_256.capacity != value_258:
                        value_256.owner = object()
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
                value_260 = local_t2p_l25304_3be8444761_16
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = local_t2p_l25311_1c309fde3c_168
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = local_t2p_l25318_dc6997835a_253
                if value_264 is None:
                    raise PortableFault(1, None)
                value_265 = value_264.get()
                _stmt_stack[-1].append(value_265)
                value_266 = (value_265._fields[3].get() if value_265._addressed & (1 << 3) else value_265._fields[3])
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainAt_cbc7641560(state, value_261, value_263, value_267)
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
                value_269 = local_t2p_l25318_dc6997835a_253
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l25291_526d71ef37_0.get()
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadStar_3b77a23330(state, value_270, value_272)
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
                value_274 = _roots.keep("t2p-browser-replay: original main IPC handlers installed")
                value_275 = local_t2p_l25304_3be8444761_16
                if value_275 is None:
                    raise PortableFault(1, None)
                value_276 = value_275.get()
                _stmt_stack[-1].append(value_276)
                value_277 = (value_276._fields[6].get() if value_276._addressed & (1 << 6) else value_276._fields[6])
                _stmt_stack[-1].append(value_277)
                if value_277 is None:
                    raise PortableFault(1, None)
                value_278 = value_277.get()
                _stmt_stack[-1].append(value_278)
                value_279 = (value_278._fields[2].get() if value_278._addressed & (1 << 2) else value_278._fields[2])
                _stmt_stack[-1].append(value_279)
                if value_279 is None:
                    raise PortableFault(1, None)
                value_280 = value_279.get()
                _stmt_stack[-1].append(value_280)
                value_281 = len(value_280.cells)
                value_282 = int(value_281) & ((1 << 64) - 1)
                value_283 = float(value_282)
                value_284 = _roots.keep(_t2p_float_text(value_283, 64, "Decimal"))
                sys.stdout.write(" ".join([value_274, value_284]) + "\n")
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
                value_285 = _roots.keep("t2p-browser-replay: original preload initialization completed")
                sys.stdout.write(" ".join([value_285]) + "\n")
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
