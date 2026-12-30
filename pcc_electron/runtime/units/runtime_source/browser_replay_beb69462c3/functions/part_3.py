# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
_linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8af4886ad8 = False
def fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8af4886ad8(state, local_t2p_l25142_3fbe4f4d4f_0):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8af4886ad8"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8af4886ad8, unit_83262983a516
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8af4886ad8:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8af4886ad8 = True
    with state._heap.frame(state, (local_t2p_l25142_3fbe4f4d4f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = state.global_t2p_rt_browser_replay_ts_bindHostService_8a9abd22d2.get()
                local_t2p_l25143_fd7d5dd080_2 = value_2
                _roots.scopes[-1].append(local_t2p_l25143_fd7d5dd080_2)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_4 = local_t2p_l25142_3fbe4f4d4f_0.get()
                state.global_t2p_rt_browser_replay_ts_bindHostService_8a9abd22d2.value = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l25143_fd7d5dd080_2
                _roots.operands[0].append(value_5)
                return value_5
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

_linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_1f1349c1fb = False
def fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_1f1349c1fb(state, local_t2p_l25181_02c21ff271_0, local_t2p_l25182_5f40a2967d_1, local_t2p_l25183_297688be09_2):
    "Generated function: fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_1f1349c1fb"
    global _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_1f1349c1fb, unit_8971d3305883, unit_a5245738e9c6
    if not _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_1f1349c1fb:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_6 as unit_8971d3305883
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_0 as unit_a5245738e9c6
        _linked_fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_1f1349c1fb = True
    with state._heap.frame(state, (local_t2p_l25181_02c21ff271_0, local_t2p_l25182_5f40a2967d_1, local_t2p_l25183_297688be09_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l25181_02c21ff271_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l25182_5f40a2967d_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l25183_297688be09_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_10()
                    return _Function(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b, invoke, clone, state._function_code(unit_a5245738e9c6.fn_t2p_rt_browser_replay_ts_hostTextBox_272_13660dcf3b), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_8971d3305883.fn_t2p_rt_browser_replay_ts_jsBrowserMeasur_5ebee499e0(state, value_5, value_7, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc(state, local_t2p_l25275_ac78773c4c_0, local_t2p_l25276_3fe5158e7b_1, local_t2p_l25277_c757f25a08_2, local_t2p_l25278_300c6c19a4_3, local_t2p_l25279_30a5eb9fa1_4, local_t2p_l25280_dbae1f6c0e_5, local_t2p_l25281_a9f7b936b0_6):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc, unit_1939b7e81368, unit_232313f05355, unit_83262983a516, unit_8be6cf453c95, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_caa59d59ce3c, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_b as unit_8be6cf453c95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_c as unit_caa59d59ce3c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_a22ec35afc = True
    with state._heap.frame(state, (local_t2p_l25275_ac78773c4c_0, local_t2p_l25276_3fe5158e7b_1, local_t2p_l25277_c757f25a08_2, local_t2p_l25278_300c6c19a4_3, local_t2p_l25279_30a5eb9fa1_4, local_t2p_l25280_dbae1f6c0e_5, local_t2p_l25281_a9f7b936b0_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l25281_a9f7b936b0_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l25276_3fe5158e7b_1.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l25277_c757f25a08_2.get()
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _roots.keep(_Vector([value_16], 1))
                        local_t2p_l25282_72ade02031_17 = _roots.bind(_Cell(value_17))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l25282_72ade02031_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_10, value_12, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l25283_47d180bf3d_22 = value_22
                _roots.scopes[-1].append(local_t2p_l25283_47d180bf3d_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("original application operations not linked")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_t2p_rt_browser_replay_ts_operationKeys_7_92a46811e3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHostObject_21786____a2bb7f5640(state, value_27, value_28, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l25284_024633ed95_32 = value_32
                _roots.scopes[-1].append(local_t2p_l25284_024633ed95_32)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = state.global_t2p_rt_browser_replay_ts_installOperatio_c494bbc3c2.get()
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l25284_024633ed95_32
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                _stmt_stack[-1].append(value_36)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_37 = value_34.invoke(value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = state.global_t2p_rt_browser_replay_ts_bindHostService_8a9abd22d2.get()
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l25284_024633ed95_32
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_41 = value_38.invoke(value_40)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l25285_4c99e244a9_41 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_43 = local_t2p_l25285_4c99e244a9_41
                            value_44 = state.global_t2p_rt_browser_replay_ts_serviceChannels_b3e55c0494.get()
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_46 = len(value_45.cells)
                            value_47 = int(value_46) & ((1 << 64) - 1)
                            value_48 = float(value_47)
                            value_49 = value_43 < value_48
                            value_50 = value_49
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_50:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l25284_024633ed95_32
                                value_52 = _storage._copy_722c8d56560652(value_51, False)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = state.global_t2p_rt_browser_replay_ts_serviceChannels_b3e55c0494.get()
                                _stmt_stack[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l25285_4c99e244a9_41
                                value_57 = value_56
                                if math.isnan(value_57):
                                    value_57 = 0
                                elif math.isinf(value_57):
                                    value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                else:
                                    value_57 = int(value_57)
                                value_58 = int(value_57) & ((1 << 64) - 1)
                                if value_58 < 0 or value_58 >= len(value_55.cells):
                                    raise PortableFault(1, None)
                                value_59 = value_55.cells[value_58].get()
                                _stmt_stack[-1].append(value_59)
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_60 = value_59.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = (value_60._fields[0].get() if value_60._addressed & (1 << 0) else value_60._fields[0])
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsHasOwnProperty_325691___863c425c38(state, value_53, value_62)
                                value_64 = not (value_63)
                                if value_64:
                                    with _roots.heap.statement_context:
                                        value_65 = local_t2p_l25279_30a5eb9fa1_4.get()
                                        _stmt_stack[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = state.global_t2p_rt_browser_replay_ts_serviceChannels_b3e55c0494.get()
                                        _stmt_stack[-1].append(value_67)
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l25285_4c99e244a9_41
                                        value_70 = value_69
                                        if math.isnan(value_70):
                                            value_70 = 0
                                        elif math.isinf(value_70):
                                            value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                        else:
                                            value_70 = int(value_70)
                                        value_71 = int(value_70) & ((1 << 64) - 1)
                                        if value_71 < 0 or value_71 >= len(value_68.cells):
                                            raise PortableFault(1, None)
                                        value_72 = value_68.cells[value_71].get()
                                        _stmt_stack[-1].append(value_72)
                                        if value_72 is None:
                                            raise PortableFault(1, None)
                                        value_73 = value_72.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                        value_75 = value_66.capacity
                                        try:
                                            value_66.cells.append(_Cell(value_74))
                                            value_76 = len(value_66.cells)
                                            value_66.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                                            if value_66.capacity != value_75:
                                                value_66.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_77 = local_t2p_l25285_4c99e244a9_41
                                value_78 = value_77 + 1.0
                                local_t2p_l25285_4c99e244a9_41 = value_78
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
                value_79 = local_t2p_l25280_dbae1f6c0e_5.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _storage._copy_722c8d56560652(value_79, False)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l25275_ac78773c4c_0.get()
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                with _roots.heap.scope_context:
                    try:
                        value_84 = local_t2p_l25283_47d180bf3d_22
                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                        value_86 = _Cell(value_85)
                        value_87 = local_t2p_l25284_024633ed95_32
                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_86, value_89], 2)
                        local_t2p_l25286_8216f56c37_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l25286_8216f56c37_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallMethod_91349____06715da0ce(state, value_81, value_83, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("")
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(1.0)
                _stmt_stack[-1].append(value_98)
                def value_99():
                    def invoke(argument0, argument1):
                        return unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_99()
                    return _Function(unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b, invoke, clone, state._function_code(unit_caa59d59ce3c.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_1222d7c31b), (state, ))
                value_100 = _roots.keep(value_99())
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_97, value_98, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(1.0)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l25278_300c6c19a4_3.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                def value_108(capture0):
                    def invoke(argument1, argument2):
                        return unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_109 = capture0.get()
                        value_110 = _Cell(value_109)
                        return value_108(value_110)
                    return _Function(unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95, invoke, clone, state._function_code(unit_8be6cf453c95.fn_t2p_rt_browser_replay_ts_t2p_static_fn_1_ef1915dc95), (state, capture0,))
                value_111 = _roots.keep(value_108(value_107))
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_104, value_105, value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_96, value_103, value_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_116)
                _roots.operands[0].append(value_116)
                return value_116
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788 = False
def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788(state, local_t2p_l25326_296f012a6e_0, local_t2p_l25327_812fef54a7_1, local_t2p_l25328_024de650ad_2, local_t2p_l25329_5eecb033e2_3, local_t2p_l25330_19197eb020_4, local_t2p_l25331_c400795db8_5):
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788"
    global _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788, unit_8f845ae2e93b
    if not _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788:
        from pcc_electron.runtime.units.runtime_source.browser_replay_beb69462c3.functions import part_8 as unit_8f845ae2e93b
        _linked_fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_ff2fa38788 = True
    with state._heap.frame(state, (local_t2p_l25326_296f012a6e_0, local_t2p_l25327_812fef54a7_1, local_t2p_l25328_024de650ad_2, local_t2p_l25329_5eecb033e2_3, local_t2p_l25330_19197eb020_4, local_t2p_l25331_c400795db8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l25326_296f012a6e_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l25327_812fef54a7_1.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l25328_024de650ad_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l25329_5eecb033e2_3.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l25330_19197eb020_4.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l25331_c400795db8_5.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8f845ae2e93b.fn_t2p_rt_browser_replay_ts_jsBrowserPipeEx_497865c57e(state, value_10, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_90d0f35122(state, local_t2p_l25357_7d4bb94698_0, local_t2p_l25358_ae25d0c0e6_1, local_t2p_l25359_2c55afe654_2, local_t2p_l25360_d41d99c3ea_3, local_t2p_l25361_32da5e8a04_4, local_t2p_l25362_481c5f5552_5) -> None:
    "Generated function: fn_t2p_rt_browser_replay_ts_t2p_static_fn_2_90d0f35122"
    with state._heap.frame(state, (local_t2p_l25357_7d4bb94698_0, local_t2p_l25358_ae25d0c0e6_1, local_t2p_l25359_2c55afe654_2, local_t2p_l25360_d41d99c3ea_3, local_t2p_l25361_32da5e8a04_4, local_t2p_l25362_481c5f5552_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l25357_7d4bb94698_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l25359_2c55afe654_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l25359_2c55afe654_2.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = value_11 + 1.0
                if value_9 is None:
                    raise PortableFault(1, None)
                value_9.value = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l25360_d41d99c3ea_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l25358_ae25d0c0e6_1.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[4].get() if value_15._addressed & (1 << 4) else value_15._fields[4])
                if value_13 is None:
                    raise PortableFault(1, None)
                value_13.value = value_16
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l25361_32da5e8a04_4.get()
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l25363_ce6acf588c_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l25363_ce6acf588c_18)
                    value_21 = value_20
                if value_17 is None:
                    raise PortableFault(1, None)
                value_17.value = value_21
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l25362_481c5f5552_5.get()
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = _Vector([], 0)
                        local_t2p_l25364_cfe2009f78_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l25364_cfe2009f78_23)
                    value_26 = value_25
                if value_22 is None:
                    raise PortableFault(1, None)
                value_22.value = value_26
            except (_Return, _Thrown) as _stmt_error:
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
