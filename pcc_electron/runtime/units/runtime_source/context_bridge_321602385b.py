# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363336663665373436353738373435663632373236393634363736353566373437335f7334613733343237323639363436373635353736663732366336343566333533323337"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(0)

class Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363336663665373436353738373435663632373236393634363736353566373437335f7334323732363936343637363534333666373037393566333533393332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_from_75857a4589(self):
        return self._cell(0)

    @property
    def _slot_to_663ea1bfff(self):
        return self._cell(1)

    @property
    def _slot_sources_878a52fc5f(self):
        return self._cell(2)

    @property
    def _slot_copies_c62d184346(self):
        return self._cell(3)

def fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, local_t2p_l21527_3470ab5e41_0, local_t2p_l21528_42759f846a_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_state_685____bf40623515"
    with state._heap.frame(state, (local_t2p_l21527_3470ab5e41_0, local_t2p_l21528_42759f846a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l21527_3470ab5e41_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l21528_42759f846a_1.get()
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l21529_ed253529b0_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l21529_ed253529b0_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l21530_a71ef55d78_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l21530_a71ef55d78_9)
                            value_12 = value_11
                        value_13 = _roots.keep(Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(value_3, value_4, value_8, value_12))
                        local_t2p_l21531_a70462397d_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l21531_a70462397d_13)
                    value_16 = value_15
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840 = False
def fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, local_t2p_l21532_538904c042_0, local_t2p_l21533_945127dc27_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840"
    global _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840 = True
    with state._heap.frame(state, (local_t2p_l21532_538904c042_0, local_t2p_l21533_945127dc27_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21532_538904c042_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l21532_538904c042_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_bd2038ed2e069f(value_10, _roots.operands[-1])
                    value_12 = value_11 != 12
                    value_6 = value_12
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: contextBridge non-Error throws need original conversion evidence")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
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
                value_15 = local_t2p_l21532_538904c042_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("message")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_20)
                local_t2p_l21534_ba1fc76554_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l21533_945127dc27_1.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l21534_ba1fc76554_21
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, capture0)
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        return value_28(value_30)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26), (state, capture0,))
                value_31 = _roots.keep(value_28(value_27))
                if value_25 is None:
                    raise PortableFault(1, None)
                value_32 = value_25.invoke(value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19 = False
def fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, local_t2p_l21535_a698922b13_0, local_t2p_l21536_17c4e5f348_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19"
    global _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19 = True
    with state._heap.frame(state, (local_t2p_l21535_a698922b13_0, local_t2p_l21536_17c4e5f348_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21536_17c4e5f348_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: contextBridge Symbol transport needs original conversion evidence")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                    except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l21536_17c4e5f348_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 != 7
                if value_10:
                    try:
                        value_11 = local_t2p_l21536_17c4e5f348_1.get()
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _roots.operands[0].append(value_12)
                        return value_12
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
                try:
                    local_t2p_l21537_1ab9b1dd10_12 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_14 = local_t2p_l21537_1ab9b1dd10_12
                            value_15 = local_t2p_l21535_a698922b13_0.get()
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = len(value_18.cells)
                            value_20 = int(value_19) & ((1 << 64) - 1)
                            value_21 = float(value_20)
                            value_22 = value_14 < value_21
                            value_23 = value_22
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_23:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l21535_a698922b13_0.get()
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[2].get() if value_25._addressed & (1 << 2) else value_25._fields[2])
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l21537_1ab9b1dd10_12
                                value_29 = value_28
                                if math.isnan(value_29):
                                    value_29 = 0
                                elif math.isinf(value_29):
                                    value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                else:
                                    value_29 = int(value_29)
                                value_30 = int(value_29) & ((1 << 64) - 1)
                                if value_30 < 0 or value_30 >= len(value_27.cells):
                                    raise PortableFault(1, None)
                                value_31 = value_27.cells[value_30].get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _storage._copy_722c8d56560652(value_31, False)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l21536_17c4e5f348_1.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _storage._copy_722c8d56560652(value_34, False)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_33, value_36)
                                if value_37:
                                    try:
                                        value_38 = local_t2p_l21535_a698922b13_0.get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = local_t2p_l21537_1ab9b1dd10_12
                                        value_43 = value_42
                                        if math.isnan(value_43):
                                            value_43 = 0
                                        elif math.isinf(value_43):
                                            value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                        else:
                                            value_43 = int(value_43)
                                        value_44 = int(value_43) & ((1 << 64) - 1)
                                        if value_44 < 0 or value_44 >= len(value_41.cells):
                                            raise PortableFault(1, None)
                                        value_45 = value_41.cells[value_44].get()
                                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                                        _roots.operands[0].append(value_46)
                                        return value_46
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_47 = local_t2p_l21537_1ab9b1dd10_12
                                value_48 = value_47 + 1.0
                                local_t2p_l21537_1ab9b1dd10_12 = value_48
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
                value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_49)
                local_t2p_l21538_cb7ee3fddc_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l21536_17c4e5f348_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_53)
                if value_54:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l21535_a698922b13_0.get()
                        _stmt_stack[-1].append(value_55)
                        if value_55 is None:
                            raise PortableFault(1, None)
                        value_56 = value_55.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                        _stmt_stack[-1].append(value_57)
                        if value_57 is None:
                            raise PortableFault(1, None)
                        value_58 = value_57.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l21535_a698922b13_0.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l21536_17c4e5f348_1.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        def value_65(capture0, capture1):
                            def invoke():
                                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, capture0, capture1)
                            def clone():
                                value_66 = capture0.get()
                                value_67 = _Cell(value_66)
                                value_68 = capture1.get()
                                value_69 = _storage._copy_722c8d56560652(value_68, True)
                                value_70 = _Cell(value_69)
                                return value_65(value_67, value_70)
                            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26), (state, capture0, capture1,))
                        value_71 = _roots.keep(value_65(value_61, value_64))
                        if value_59 is None:
                            raise PortableFault(1, None)
                        value_72 = value_59.invoke(value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l21538_cb7ee3fddc_49.value = _storage._store_722c8d56560652(local_t2p_l21538_cb7ee3fddc_49.value, value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_73 = local_t2p_l21536_17c4e5f348_1.get()
                        _stmt_stack[-1].append(value_73)
                        if value_73.tag != 7:
                            raise PortableFault(1, None)
                        value_74 = value_73._read(0)
                        _stmt_stack[-1].append(value_74)
                        if value_74 is None:
                            raise PortableFault(1, None)
                        value_75 = value_74.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                        _stmt_stack[-1].append(value_76)
                        value_77 = _storage._read_tag_bd2038ed2e069f(value_76, _roots.operands[-1])
                        value_78 = value_77 == 23
                        if value_78:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_79 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l21539_6ba16e6302_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l21539_6ba16e6302_79)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_81 = local_t2p_l21539_6ba16e6302_79
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    value_83 = (value_82._fields[0].get() if value_82._addressed & (1 << 0) else value_82._fields[0])
                                    value_84 = _storage._copy_722c8d56560652(value_83, False)
                                    local_t2p_l21538_cb7ee3fddc_49.value = _storage._store_722c8d56560652(local_t2p_l21538_cb7ee3fddc_49.value, value_84)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l21536_17c4e5f348_1.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _storage._copy_722c8d56560652(value_85, False)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l21535_a698922b13_0.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l21539_6ba16e6302_79
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    def value_94(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_95 = capture0.get()
                                            value_96 = _Cell(value_95)
                                            value_97 = capture1.get()
                                            value_98 = _Cell(value_97)
                                            return value_94(value_96, value_98)
                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb), (state, capture0, capture1,))
                                    value_99 = _roots.keep(value_94(value_91, value_93))
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_88, value_89, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell("")
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l21535_a698922b13_0.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = local_t2p_l21539_6ba16e6302_79
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    def value_109(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_110 = capture0.get()
                                            value_111 = _Cell(value_110)
                                            value_112 = capture1.get()
                                            value_113 = _Cell(value_112)
                                            return value_109(value_111, value_113)
                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34), (state, capture0, capture1,))
                                    value_114 = _roots.keep(value_109(value_106, value_108))
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_103, value_104, value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_87, value_102, value_117)
                                except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_119 = local_t2p_l21536_17c4e5f348_1.get()
                                _stmt_stack[-1].append(value_119)
                                if value_119.tag != 7:
                                    raise PortableFault(1, None)
                                value_120 = value_119._read(0)
                                _stmt_stack[-1].append(value_120)
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = (value_121._fields[6].get() if value_121._addressed & (1 << 6) else value_121._fields[6])
                                _stmt_stack[-1].append(value_122)
                                value_123 = _storage._read_tag_bd2038ed2e069f(value_122, _roots.operands[-1])
                                value_124 = value_123 == 12
                                if value_124:
                                    _stmt_stack.append([])
                                    try:
                                        value_125 = local_t2p_l21536_17c4e5f348_1.get()
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = _storage._copy_722c8d56560652(value_125, False)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = local_t2p_l21535_a698922b13_0.get()
                                        _stmt_stack[-1].append(value_128)
                                        if value_128 is None:
                                            raise PortableFault(1, None)
                                        value_129 = value_128.get()
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_127, value_131)
                                        _stmt_stack[-1].append(value_132)
                                        local_t2p_l21538_cb7ee3fddc_49.value = _storage._store_722c8d56560652(local_t2p_l21538_cb7ee3fddc_49.value, value_132)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.statement_context:
                                        value_133 = local_t2p_l21536_17c4e5f348_1.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _storage._copy_722c8d56560652(value_133, False)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_135)
                                        if value_136:
                                            def value_137():
                                                with _roots.heap.statement_context:
                                                    value_138 = local_t2p_l21535_a698922b13_0.get()
                                                    _stmt_stack[-1].append(value_138)
                                                    if value_138 is None:
                                                        raise PortableFault(1, None)
                                                    value_139 = value_138.get()
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = (value_139._fields[1].get() if value_139._addressed & (1 << 1) else value_139._fields[1])
                                                    _stmt_stack[-1].append(value_140)
                                                    if value_140 is None:
                                                        raise PortableFault(1, None)
                                                    value_141 = value_140.get()
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = (value_141._fields[0].get() if value_141._addressed & (1 << 0) else value_141._fields[0])
                                                    _stmt_stack[-1].append(value_142)
                                                    def value_143():
                                                        def invoke():
                                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134(state)
                                                        def clone():
                                                            return value_143()
                                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134), (state, ))
                                                    value_144 = _roots.keep(value_143())
                                                    if value_142 is None:
                                                        raise PortableFault(1, None)
                                                    value_145 = value_142.invoke(value_144)
                                                    _stmt_stack[-1].append(value_145)
                                                    local_t2p_l21538_cb7ee3fddc_49.value = _storage._store_722c8d56560652(local_t2p_l21538_cb7ee3fddc_49.value, value_145)
                                            value_137()
                                        else:
                                            def value_146():
                                                with _roots.heap.statement_context:
                                                    value_147 = local_t2p_l21536_17c4e5f348_1.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    if value_147.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147._read(0)
                                                    _stmt_stack[-1].append(value_148)
                                                    if value_148 is None:
                                                        raise PortableFault(1, None)
                                                    value_149 = value_148.get()
                                                    _stmt_stack[-1].append(value_149)
                                                    value_150 = (value_149._fields[6].get() if value_149._addressed & (1 << 6) else value_149._fields[6])
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = _storage._read_tag_bd2038ed2e069f(value_150, _roots.operands[-1])
                                                    value_152 = value_151 == 0
                                                    if value_152:
                                                        with _roots.heap.statement_context:
                                                            value_153 = local_t2p_l21535_a698922b13_0.get()
                                                            _stmt_stack[-1].append(value_153)
                                                            if value_153 is None:
                                                                raise PortableFault(1, None)
                                                            value_154 = value_153.get()
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = (value_154._fields[1].get() if value_154._addressed & (1 << 1) else value_154._fields[1])
                                                            _stmt_stack[-1].append(value_155)
                                                            if value_155 is None:
                                                                raise PortableFault(1, None)
                                                            value_156 = value_155.get()
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                                                            _stmt_stack[-1].append(value_157)
                                                            def value_158():
                                                                def invoke():
                                                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70(state)
                                                                def clone():
                                                                    return value_158()
                                                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70), (state, ))
                                                            value_159 = _roots.keep(value_158())
                                                            if value_157 is None:
                                                                raise PortableFault(1, None)
                                                            value_160 = value_157.invoke(value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            local_t2p_l21538_cb7ee3fddc_49.value = _storage._store_722c8d56560652(local_t2p_l21538_cb7ee3fddc_49.value, value_160)
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_161 = _Cell("t2p: contextBridge native object transport is not qualified")
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            raise _Return(value_162)
                                            value_146()
            _stmt_stack.append([])
            try:
                value_163 = local_t2p_l21535_a698922b13_0.get()
                _stmt_stack[-1].append(value_163)
                if value_163 is None:
                    raise PortableFault(1, None)
                value_164 = value_163.get()
                _stmt_stack[-1].append(value_164)
                value_165 = (value_164._fields[2].get() if value_164._addressed & (1 << 2) else value_164._fields[2])
                _stmt_stack[-1].append(value_165)
                if value_165 is None:
                    raise PortableFault(1, None)
                value_166 = value_165.get()
                _stmt_stack[-1].append(value_166)
                value_167 = local_t2p_l21536_17c4e5f348_1.get()
                _stmt_stack[-1].append(value_167)
                value_168 = _storage._copy_722c8d56560652(value_167, False)
                _stmt_stack[-1].append(value_168)
                value_169 = value_166.capacity
                try:
                    value_166.cells.append(_Cell(value_168))
                    value_170 = len(value_166.cells)
                    value_166.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                    if value_166.capacity != value_169:
                        value_166.owner = object()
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
                value_171 = local_t2p_l21535_a698922b13_0.get()
                _stmt_stack[-1].append(value_171)
                if value_171 is None:
                    raise PortableFault(1, None)
                value_172 = value_171.get()
                _stmt_stack[-1].append(value_172)
                value_173 = (value_172._fields[3].get() if value_172._addressed & (1 << 3) else value_172._fields[3])
                _stmt_stack[-1].append(value_173)
                if value_173 is None:
                    raise PortableFault(1, None)
                value_174 = value_173.get()
                _stmt_stack[-1].append(value_174)
                value_175 = local_t2p_l21538_cb7ee3fddc_49.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _storage._copy_722c8d56560652(value_175, False)
                _stmt_stack[-1].append(value_176)
                value_177 = value_174.capacity
                try:
                    value_174.cells.append(_Cell(value_176))
                    value_178 = len(value_174.cells)
                    value_174.capacity = value_177 if value_178 <= value_177 else max(value_178, max(1, value_177 * 2))
                    if value_174.capacity != value_177:
                        value_174.owner = object()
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
            with _roots.heap.statement_context:
                value_179 = local_t2p_l21536_17c4e5f348_1.get()
                _stmt_stack[-1].append(value_179)
                value_180 = _storage._copy_722c8d56560652(value_179, False)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsIsArray_66108____3e92194c43(state, value_181)
                if value_182:
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l21536_17c4e5f348_1.get()
                        _stmt_stack[-1].append(value_183)
                        value_184 = _storage._copy_722c8d56560652(value_183, False)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_185)
                        local_t2p_l21540_39047a0371_186 = value_186
                    except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l21541_2e4983bca2_187 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_189 = local_t2p_l21541_2e4983bca2_187
                                    value_190 = local_t2p_l21540_39047a0371_186
                                    value_191 = value_189 < value_190
                                    value_192 = value_191
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_192:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_193 = local_t2p_l21538_cb7ee3fddc_49.get()
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = _storage._copy_722c8d56560652(value_193, False)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = _Cell(value_194)
                                        _stmt_stack[-1].append(value_195)
                                        def value_196():
                                            nonlocal local_t2p_l21540_39047a0371_186, local_t2p_l21541_2e4983bca2_187
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_197 = local_t2p_l21541_2e4983bca2_187
                                                    local_t2p_l21542_4b823fd8a4_197 = value_197
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_199 = local_t2p_l21542_4b823fd8a4_197
                                                value_200 = value_199 == 0.0
                                                if value_200:
                                                    value_201 = "0"
                                                else:
                                                    value_202 = local_t2p_l21542_4b823fd8a4_197
                                                    value_203 = _roots.keep(_t2p_float_text(value_202, 64, "Decimal"))
                                                    value_201 = value_203
                                                value_204 = _roots.keep(value_201)
                                            return value_204
                                        value_205 = _roots.keep(value_196())
                                        value_206 = "" + value_205
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = local_t2p_l21535_a698922b13_0.get()
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = local_t2p_l21536_17c4e5f348_1.get()
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = _storage._copy_722c8d56560652(value_210, False)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell(value_211)
                                        _stmt_stack[-1].append(value_212)
                                        def value_213():
                                            nonlocal local_t2p_l21540_39047a0371_186, local_t2p_l21541_2e4983bca2_187
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_214 = local_t2p_l21541_2e4983bca2_187
                                                    local_t2p_l21543_e9567e158e_214 = value_214
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_216 = local_t2p_l21543_e9567e158e_214
                                                value_217 = value_216 == 0.0
                                                if value_217:
                                                    value_218 = "0"
                                                else:
                                                    value_219 = local_t2p_l21543_e9567e158e_214
                                                    value_220 = _roots.keep(_t2p_float_text(value_219, 64, "Decimal"))
                                                    value_218 = value_220
                                                value_221 = _roots.keep(value_218)
                                            return value_221
                                        value_222 = _roots.keep(value_213())
                                        value_223 = "" + value_222
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_209, value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_195, value_207, value_228)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_230 = local_t2p_l21541_2e4983bca2_187
                                        value_231 = value_230 + 1.0
                                        local_t2p_l21541_2e4983bca2_187 = value_231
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
                else:
                    with _roots.heap.statement_context:
                        value_232 = local_t2p_l21536_17c4e5f348_1.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _storage._copy_722c8d56560652(value_232, False)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_234)
                        value_236 = not (value_235)
                        value_237 = value_236
                        if value_236:
                            value_238 = local_t2p_l21536_17c4e5f348_1.get()
                            _stmt_stack[-1].append(value_238)
                            if value_238.tag != 7:
                                raise PortableFault(1, None)
                            value_239 = value_238._read(0)
                            _stmt_stack[-1].append(value_239)
                            if value_239 is None:
                                raise PortableFault(1, None)
                            value_240 = value_239.get()
                            _stmt_stack[-1].append(value_240)
                            value_241 = (value_240._fields[6].get() if value_240._addressed & (1 << 6) else value_240._fields[6])
                            _stmt_stack[-1].append(value_241)
                            value_242 = _storage._read_tag_bd2038ed2e069f(value_241, _roots.operands[-1])
                            value_243 = value_242 == 0
                            value_237 = value_243
                        if value_237:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l21536_17c4e5f348_1.get()
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _storage._copy_722c8d56560652(value_244, False)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = unit_8bbb157562b1.fn_t2p_rt_core_ts_ownKeys_320396____fcba113154(state, value_246)
                                    _stmt_stack[-1].append(value_247)
                                    local_t2p_l21544_66be258f5f_247 = _roots.bind(_Cell(value_247))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l21545_66bb34ea98_248 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_250 = local_t2p_l21545_66bb34ea98_248
                                                value_251 = local_t2p_l21544_66be258f5f_247.get()
                                                if value_251 is None:
                                                    raise PortableFault(1, None)
                                                value_252 = value_251.get()
                                                value_253 = len(value_252.cells)
                                                value_254 = int(value_253) & ((1 << 64) - 1)
                                                value_255 = float(value_254)
                                                value_256 = value_250 < value_255
                                                value_257 = value_256
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_257:
                                                break
                                            try:
                                                def value_258():
                                                    nonlocal local_t2p_l21545_66bb34ea98_248
                                                    with _roots.heap.statement_context:
                                                        value_259 = local_t2p_l21538_cb7ee3fddc_49.get()
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = _storage._copy_722c8d56560652(value_259, False)
                                                        _stmt_stack[-1].append(value_260)
                                                        value_261 = _Cell(value_260)
                                                        _stmt_stack[-1].append(value_261)
                                                        value_262 = local_t2p_l21544_66be258f5f_247.get()
                                                        _stmt_stack[-1].append(value_262)
                                                        if value_262 is None:
                                                            raise PortableFault(1, None)
                                                        value_263 = value_262.get()
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = local_t2p_l21545_66bb34ea98_248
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
                                                        value_268 = _Cell(value_267)
                                                        _stmt_stack[-1].append(value_268)
                                                        value_269 = local_t2p_l21535_a698922b13_0.get()
                                                        _stmt_stack[-1].append(value_269)
                                                        value_270 = _Cell(value_269)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = local_t2p_l21536_17c4e5f348_1.get()
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = _storage._copy_722c8d56560652(value_271, False)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = _Cell(value_272)
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = local_t2p_l21544_66be258f5f_247.get()
                                                        _stmt_stack[-1].append(value_274)
                                                        if value_274 is None:
                                                            raise PortableFault(1, None)
                                                        value_275 = value_274.get()
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = local_t2p_l21545_66bb34ea98_248
                                                        value_277 = value_276
                                                        if math.isnan(value_277):
                                                            value_277 = 0
                                                        elif math.isinf(value_277):
                                                            value_277 = ((1 << 64) - 1) if value_277 > 0 else 0
                                                        else:
                                                            value_277 = int(value_277)
                                                        value_278 = int(value_277) & ((1 << 64) - 1)
                                                        if value_278 < 0 or value_278 >= len(value_275.cells):
                                                            raise PortableFault(1, None)
                                                        value_279 = value_275.cells[value_278].get()
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_273, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_270, value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_261, value_268, value_284)
                                                value_258()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_286():
                                                    nonlocal local_t2p_l21545_66bb34ea98_248
                                                    try:
                                                        value_287 = local_t2p_l21545_66bb34ea98_248
                                                        value_288 = value_287 + 1.0
                                                        local_t2p_l21545_66bb34ea98_248 = value_288
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_286()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        else:
                            pass
            try:
                value_289 = local_t2p_l21538_cb7ee3fddc_49.get()
                value_290 = _storage._copy_722c8d56560652(value_289, False)
                _roots.operands[0].append(value_290)
                return value_290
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

def fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561(state, local_t2p_l21546_0b98170067_0, local_t2p_l21547_cee464f97d_1, local_t2p_l21548_9230e651ce_2):
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561"
    with state._heap.frame(state, (local_t2p_l21546_0b98170067_0, local_t2p_l21547_cee464f97d_1, local_t2p_l21548_9230e651ce_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21547_cee464f97d_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21546_0b98170067_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21547_cee464f97d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l21548_9230e651ce_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, capture0, capture1, capture2)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_722c8d56560652(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture2.get()
                        value_21 = _Cell(value_20)
                        return value_14(value_17, value_19, value_21)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512), (state, capture0, capture1, capture2,))
                value_22 = _roots.keep(value_14(value_9, value_11, value_13))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_23 = value_6.invoke(value_22)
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

_linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3 = False
def fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3(state, local_t2p_l21549_5c0a40f754_0, local_t2p_l21550_5cbbd0729f_1, local_t2p_l21551_b2d9389abd_2, local_t2p_l21552_a3dfe79b20_3, local_t2p_l21553_c786ed62d3_4) -> None:
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3"
    global _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3 = True
    with state._heap.frame(state, (local_t2p_l21549_5c0a40f754_0, local_t2p_l21550_5cbbd0729f_1, local_t2p_l21551_b2d9389abd_2, local_t2p_l21552_a3dfe79b20_3, local_t2p_l21553_c786ed62d3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l21549_5c0a40f754_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: contextBridge needs its selected main-world object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_9)
                        _stmt_stack[-1].append(value_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l21549_5c0a40f754_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l21550_5cbbd0729f_1.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_13, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("Cannot bind an API on top of an existing property on the window object")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        raise _Thrown("_exception_722c8d56560652", value_20, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l21552_a3dfe79b20_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l21553_c786ed62d3_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_22, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l21554_8c22a64bd6_25 = value_25
                _roots.scopes[-1].append(local_t2p_l21554_8c22a64bd6_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l21552_a3dfe79b20_3.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l21551_b2d9389abd_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l21554_8c22a64bd6_25
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, capture0, capture1)
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _storage._copy_722c8d56560652(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture1.get()
                        value_40 = _Cell(value_39)
                        return value_35(value_38, value_40)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e), (state, capture0, capture1,))
                value_41 = _roots.keep(value_35(value_32, value_34))
                if value_29 is None:
                    raise PortableFault(1, None)
                value_42 = value_29.invoke(value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l21555_aab2924ae2_42 = value_42
                _roots.scopes[-1].append(local_t2p_l21555_aab2924ae2_42)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_44 = local_t2p_l21554_8c22a64bd6_25
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_46 = (value_45._fields[3].get() if value_45._addressed & (1 << 3) else value_45._fields[3])
                    if value_46 is None:
                        raise PortableFault(1, None)
                    value_47 = value_46.get()
                    value_48 = len(value_47.cells)
                    value_49 = int(value_48) & ((1 << 64) - 1)
                    value_50 = float(value_49)
                    value_51 = value_50 - 1.0
                    local_t2p_l21556_3f96a09070_51 = value_51
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_53 = local_t2p_l21556_3f96a09070_51
                            value_54 = value_53 >= 0.0
                            value_55 = value_54
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_55:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l21554_8c22a64bd6_25
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                _stmt_stack[-1].append(value_58)
                                if value_58 is None:
                                    raise PortableFault(1, None)
                                value_59 = value_58.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l21556_3f96a09070_51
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
                                value_64 = _storage._copy_722c8d56560652(value_63, False)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFreezeIntrinsic_350762__5cf7fa46d8(state, value_65)
                                _stmt_stack[-1].append(value_66)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_67 = local_t2p_l21556_3f96a09070_51
                                value_68 = value_67 - 1.0
                                local_t2p_l21556_3f96a09070_51 = value_68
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
                value_69 = local_t2p_l21549_5c0a40f754_0.get()
                _stmt_stack[-1].append(value_69)
                if value_69.tag != 7:
                    raise PortableFault(1, None)
                value_70 = value_69._read(0)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l21550_5cbbd0729f_1.get()
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l21555_aab2924ae2_42
                value_75 = _storage._copy_722c8d56560652(value_74, False)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(True)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(False)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(False)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_71, value_73, value_76, value_77, value_78, value_79)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, local_t2p_l21557_572804d849_0):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26 = True
    with state._heap.frame(state, (local_t2p_l21557_572804d849_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l21557_572804d849_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, local_t2p_l21558_808e9364e0_0, local_t2p_l21559_9565e6337d_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765 = True
    with state._heap.frame(state, (local_t2p_l21558_808e9364e0_0, local_t2p_l21559_9565e6337d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21558_808e9364e0_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l21559_9565e6337d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_5, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, local_t2p_l21560_73e5b4ecd6_0, local_t2p_l21561_f0c77628ec_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377"
    with state._heap.frame(state, (local_t2p_l21560_73e5b4ecd6_0, local_t2p_l21561_f0c77628ec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21560_73e5b4ecd6_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21560_73e5b4ecd6_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_6, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l21561_f0c77628ec_1.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_12, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, local_t2p_l21562_8a6fcb1fac_0, local_t2p_l21563_f457707e96_1, local_t2p_l21564_eb5ab49585_2, local_t2p_l21565_8ea781f05b_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = True
    with state._heap.frame(state, (local_t2p_l21562_8a6fcb1fac_0, local_t2p_l21563_f457707e96_1, local_t2p_l21564_eb5ab49585_2, local_t2p_l21565_8ea781f05b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21562_8a6fcb1fac_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l21562_8a6fcb1fac_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_8, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l21566_4e8ce14f89_13 = value_13
                _roots.scopes[-1].append(local_t2p_l21566_4e8ce14f89_13)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = _Vector([], 0)
                        local_t2p_l21567_9af6fed8cd_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l21567_9af6fed8cd_15)
                    value_18 = value_17
                local_t2p_l21568_058f4c2f19_18 = value_18
                _roots.scopes[-1].append(local_t2p_l21568_058f4c2f19_18)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l21569_0ea5d65e2e_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l21569_0ea5d65e2e_19
                            value_22 = local_t2p_l21565_8ea781f05b_3.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_21 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l21568_058f4c2f19_18
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l21566_4e8ce14f89_13
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l21565_8ea781f05b_3.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l21569_0ea5d65e2e_19
                                value_36 = value_35
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_34.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_34.cells[value_37].get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = _storage._copy_722c8d56560652(value_38, False)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_32, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = value_30.capacity
                                try:
                                    value_30.cells.append(_Cell(value_41))
                                    value_43 = len(value_30.cells)
                                    value_30.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                                    if value_30.capacity != value_42:
                                        value_30.owner = object()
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
                                value_44 = local_t2p_l21569_0ea5d65e2e_19
                                value_45 = value_44 + 1.0
                                local_t2p_l21569_0ea5d65e2e_19 = value_45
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
                value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_46)
                local_t2p_l21570_04e100b4cc_46 = _roots.bind(_Cell(value_46))
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l21562_8a6fcb1fac_0.get()
                            _stmt_stack[-1].append(value_50)
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                            _stmt_stack[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l21563_f457707e96_1.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _storage._copy_722c8d56560652(value_55, False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l21568_058f4c2f19_18
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            def value_60(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, capture0, capture1)
                                def clone():
                                    value_61 = capture0.get()
                                    value_62 = _storage._copy_722c8d56560652(value_61, True)
                                    value_63 = _Cell(value_62)
                                    value_64 = capture1.get()
                                    value_65 = _Cell(value_64)
                                    return value_60(value_63, value_65)
                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765), (state, capture0, capture1,))
                            value_66 = _roots.keep(value_60(value_57, value_59))
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_67 = value_54.invoke(value_66)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l21570_04e100b4cc_46.value = _storage._store_722c8d56560652(local_t2p_l21570_04e100b4cc_46.value, value_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_49:
                        if value_49.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l21571_b44f1509c3_67 = _roots.bind(_Cell(value_49.value))
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l21571_b44f1509c3_67.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l21562_8a6fcb1fac_0.get()
                                    _stmt_stack[-1].append(value_72)
                                    if value_72 is None:
                                        raise PortableFault(1, None)
                                    value_73 = value_72.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_71, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    raise _Thrown("_exception_722c8d56560652", value_76, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_49:
                    value_48 = value_49
                if not isinstance(value_48, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_48):
                            pass
                    except BaseException as value_49:
                        value_48 = value_49
                if value_48 is not None:
                    raise value_48
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l21562_8a6fcb1fac_0.get()
                _stmt_stack[-1].append(value_77)
                if value_77 is None:
                    raise PortableFault(1, None)
                value_78 = value_77.get()
                _stmt_stack[-1].append(value_78)
                value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                _stmt_stack[-1].append(value_79)
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                _stmt_stack[-1].append(value_80)
                value_81 = (value_80._fields[0].get() if value_80._addressed & (1 << 0) else value_80._fields[0])
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l21562_8a6fcb1fac_0.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _roots.keep(local_t2p_l21570_04e100b4cc_46)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                def value_86(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, capture0, capture1)
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture1.get()
                        value_90 = _Cell(value_89)
                        return value_86(value_88, value_90)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377), (state, capture0, capture1,))
                value_91 = _roots.keep(value_86(value_83, value_85))
                if value_81 is None:
                    raise PortableFault(1, None)
                value_92 = value_81.invoke(value_91)
                _stmt_stack[-1].append(value_92)
                raise _Return(value_92)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, local_t2p_l21572_5dfe99143b_0, local_t2p_l21573_2159da2481_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, unit_232313f05355
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26 = True
    with state._heap.frame(state, (local_t2p_l21572_5dfe99143b_0, local_t2p_l21573_2159da2481_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21572_5dfe99143b_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21573_2159da2481_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _storage._copy_722c8d56560652(value_13, True)
                        value_15 = _Cell(value_14)
                        return value_10(value_12, value_15)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48), (state, capture0, capture1,))
                value_16 = _roots.keep(value_10(value_6, value_9))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_3, value_4, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433(state, local_t2p_l21574_a6f087d729_0, local_t2p_l21575_6267925ddd_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433"
    with state._heap.frame(state, (local_t2p_l21574_a6f087d729_0, local_t2p_l21575_6267925ddd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21574_a6f087d729_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l21574_a6f087d729_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_6, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l21575_6267925ddd_1.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = 0.0
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                if value_16 < 0 or value_16 >= len(value_14.cells):
                    raise PortableFault(1, None)
                value_17 = value_14.cells[value_16].get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_12, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, local_t2p_l21576_94f569ee8a_0, local_t2p_l21577_44f331e7e5_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = True
    with state._heap.frame(state, (local_t2p_l21576_94f569ee8a_0, local_t2p_l21577_44f331e7e5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21576_94f569ee8a_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l21577_44f331e7e5_1.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l21578_1abc4ebe36_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l21578_1abc4ebe36_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_9, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, local_t2p_l21579_84060e022f_0, local_t2p_l21580_f649f6f9c6_1, local_t2p_l21581_413eb2a12f_2, local_t2p_l21582_e0ad0cb479_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = True
    with state._heap.frame(state, (local_t2p_l21579_84060e022f_0, local_t2p_l21580_f649f6f9c6_1, local_t2p_l21581_413eb2a12f_2, local_t2p_l21582_e0ad0cb479_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_5)
                local_t2p_l21583_84ce806058_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_9 = local_t2p_l21579_84060e022f_0.get()
                            _stmt_stack[-1].append(value_9)
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                            _stmt_stack[-1].append(value_11)
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            _stmt_stack[-1].append(value_12)
                            value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l21579_84060e022f_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l21582_e0ad0cb479_3.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            def value_18(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433(state, capture0, capture1)
                                def clone():
                                    value_19 = capture0.get()
                                    value_20 = _Cell(value_19)
                                    value_21 = capture1.get()
                                    value_22 = _Cell(value_21)
                                    return value_18(value_20, value_22)
                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433), (state, capture0, capture1,))
                            value_23 = _roots.keep(value_18(value_15, value_17))
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_24 = value_13.invoke(value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l21583_84ce806058_5.value = _storage._store_722c8d56560652(local_t2p_l21583_84ce806058_5.value, value_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_8:
                        if value_8.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l21584_f1a8395110_24 = _roots.bind(_Cell(value_8.value))
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l21580_f649f6f9c6_1.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_33 = local_t2p_l21584_f1a8395110_24.get()
                                            value_34 = _storage._copy_722c8d56560652(value_33, False)
                                            value_35 = _Cell(value_34)
                                            value_36 = _Vector([value_35], 1)
                                            local_t2p_l21585_49192137bc_36 = _roots.bind(_Cell(value_36))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_38 = _roots.keep(local_t2p_l21585_49192137bc_36)
                                        value_39 = value_38
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_30, value_32, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    raise _Return(value_41)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_8:
                    value_7 = value_8
                if not isinstance(value_7, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_7):
                            pass
                    except BaseException as value_8:
                        value_7 = value_8
                if value_7 is not None:
                    raise value_7
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l21579_84060e022f_0.get()
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l21580_f649f6f9c6_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _roots.keep(local_t2p_l21583_84ce806058_5)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, capture0, capture1)
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        return value_51(value_53, value_55)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532), (state, capture0, capture1,))
                value_56 = _roots.keep(value_51(value_48, value_50))
                if value_46 is None:
                    raise PortableFault(1, None)
                value_57 = value_46.invoke(value_56)
                _stmt_stack[-1].append(value_57)
                raise _Return(value_57)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, local_t2p_l21586_5fb2c4e335_0, local_t2p_l21587_ec3293f771_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72 = True
    with state._heap.frame(state, (local_t2p_l21586_5fb2c4e335_0, local_t2p_l21587_ec3293f771_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21586_5fb2c4e335_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l21587_ec3293f771_1.get()
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l21588_4bcc26edaf_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l21588_4bcc26edaf_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_9, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, local_t2p_l21589_d9ca45b4ac_0, local_t2p_l21590_6e36c449bb_1, local_t2p_l21591_4ff7a2969e_2, local_t2p_l21592_64d4a33797_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34"
    with state._heap.frame(state, (local_t2p_l21589_d9ca45b4ac_0, local_t2p_l21590_6e36c449bb_1, local_t2p_l21591_4ff7a2969e_2, local_t2p_l21592_64d4a33797_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l21592_64d4a33797_3.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = 0.0
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_6.cells):
                    raise PortableFault(1, None)
                value_9 = value_6.cells[value_8].get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l21589_d9ca45b4ac_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_11, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l21593_26909afcd7_16 = value_16
                _roots.scopes[-1].append(local_t2p_l21593_26909afcd7_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l21589_d9ca45b4ac_0.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l21590_6e36c449bb_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l21593_26909afcd7_16
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, capture0, capture1)
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        return value_28(value_30, value_33)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72), (state, capture0, capture1,))
                value_34 = _roots.keep(value_28(value_24, value_27))
                if value_22 is None:
                    raise PortableFault(1, None)
                value_35 = value_22.invoke(value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134(state):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, unit_51fda80c043a
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l21594_29935967d0_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l21594_29935967d0_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70(state):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, unit_232313f05355
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, local_t2p_l21595_694f566467_0, local_t2p_l21596_6332e6008e_1, local_t2p_l21597_5710981553_2):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512"
    with state._heap.frame(state, (local_t2p_l21595_694f566467_0, local_t2p_l21596_6332e6008e_1, local_t2p_l21597_5710981553_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l21596_6332e6008e_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l21597_5710981553_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l21595_694f566467_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_9, value_12)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, local_t2p_l21598_f76740beed_0, local_t2p_l21599_c16070db58_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e"
    with state._heap.frame(state, (local_t2p_l21598_f76740beed_0, local_t2p_l21599_c16070db58_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l21599_c16070db58_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l21598_f76740beed_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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
