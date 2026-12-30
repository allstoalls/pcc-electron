# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_context_bridge_ts_JsBridgeWorld_5_f3a6f2f899(_RecordFields):
    "Source record: t2p_u7432705f72745f636f6e746578745f6272696467655f7473_s4a73427269646765576f726c645f353237"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(0)

class Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(_RecordFields):
    "Source record: t2p_u7432705f72745f636f6e746578745f6272696467655f7473_s427269646765436f70795f353932"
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

def fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_state_685____bf40623515"
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l0_f2d30b3280_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = local_t2p_l1_135d58562b_1.get()
                        _stmt_stack[-1].append(value_4)
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l2_2f5406a576_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_7 = _roots.keep(local_t2p_l2_2f5406a576_5)
                            value_8 = value_7
                        with _roots.heap.scope_context:
                            try:
                                value_9 = _Vector([], 0)
                                local_t2p_l3_4724bf89c3_9 = _roots.bind(_Cell(value_9))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_11 = _roots.keep(local_t2p_l3_4724bf89c3_9)
                            value_12 = value_11
                        value_13 = _roots.keep(Type_t2p_rt_context_bridge_ts_BridgeCopy_592__9602d6efa9(value_3, value_4, value_8, value_12))
                        local_t2p_l4_683efe3e44_13 = _roots.bind(_Cell(value_13))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l4_683efe3e44_13)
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
def fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840"
    global _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840 = True
    with state._heap.frame(state, (local_t2p_l5_b0cb50bf84_0, local_t2p_l6_67104717c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l5_b0cb50bf84_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 7:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _stmt_stack[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._read_tag_1ace6f09ebc9cd(value_10, _roots.operands[-1])
                    value_12 = value_11 != 12
                    value_6 = value_12
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: contextBridge non-Error throws need original conversion evidence")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_13)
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
                value_15 = local_t2p_l5_b0cb50bf84_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("message")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_19)
                local_t2p_l7_cf2c831fd4_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l6_67104717c4_1.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7_cf2c831fd4_20
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, capture0)
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        return value_27(value_29)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26), (state, capture0,))
                value_30 = _roots.keep(value_27(value_26))
                if value_24 is None:
                    raise PortableFault(1, None)
                value_31 = value_24.invoke(value_30)
                _stmt_stack[-1].append(value_31)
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
def fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19"
    global _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19, unit_1939b7e81368, unit_276a81d31fb4, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19 = True
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9_48b1474cb7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 6
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: contextBridge Symbol transport needs original conversion evidence")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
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
                value_8 = local_t2p_l9_48b1474cb7_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 != 7
                if value_10:
                    try:
                        value_11 = local_t2p_l9_48b1474cb7_1.get()
                        _roots.operands[0].append(value_11)
                        return value_11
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
                    local_t2p_l10_bfb1783f2d_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_13 = local_t2p_l10_bfb1783f2d_11
                            value_14 = local_t2p_l8_73d7c64049_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_13 < value_20
                            value_22 = value_21
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_22:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l8_73d7c64049_0.get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l10_bfb1783f2d_11
                                value_28 = value_27
                                if math.isnan(value_28):
                                    value_28 = 0
                                elif math.isinf(value_28):
                                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                                else:
                                    value_28 = int(value_28)
                                value_29 = int(value_28) & ((1 << 64) - 1)
                                if value_29 < 0 or value_29 >= len(value_26.cells):
                                    raise PortableFault(1, None)
                                value_30 = value_26.cells[value_29].get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l9_48b1474cb7_1.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_31, value_33)
                                if value_34:
                                    try:
                                        value_35 = local_t2p_l8_73d7c64049_0.get()
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        value_39 = local_t2p_l10_bfb1783f2d_11
                                        value_40 = value_39
                                        if math.isnan(value_40):
                                            value_40 = 0
                                        elif math.isinf(value_40):
                                            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                        else:
                                            value_40 = int(value_40)
                                        value_41 = int(value_40) & ((1 << 64) - 1)
                                        if value_41 < 0 or value_41 >= len(value_38.cells):
                                            raise PortableFault(1, None)
                                        value_42 = value_38.cells[value_41].get()
                                        _roots.operands[0].append(value_42)
                                        return value_42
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
                                value_43 = local_t2p_l10_bfb1783f2d_11
                                value_44 = value_43 + 1.0
                                local_t2p_l10_bfb1783f2d_11 = value_44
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
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_45)
                local_t2p_l11_3de17e38ad_45 = _roots.bind(_Cell(value_45))
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l9_48b1474cb7_1.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_48)
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l8_73d7c64049_0.get()
                        _stmt_stack[-1].append(value_50)
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                        _stmt_stack[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l8_73d7c64049_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l9_48b1474cb7_1.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0, capture1):
                            def invoke():
                                return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, capture0, capture1)
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _Cell(value_60)
                                value_62 = capture1.get()
                                value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                                value_64 = _Cell(value_63)
                                return value_59(value_61, value_64)
                            return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26), (state, capture0, capture1,))
                        value_65 = _roots.keep(value_59(value_56, value_58))
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_66 = value_54.invoke(value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l11_3de17e38ad_45.value = value_66
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_67 = local_t2p_l9_48b1474cb7_1.get()
                        _stmt_stack[-1].append(value_67)
                        if value_67.tag != 7:
                            raise PortableFault(1, None)
                        value_68 = value_67._read(0)
                        _stmt_stack[-1].append(value_68)
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = (value_69._fields[5].get() if value_69._addressed & (1 << 5) else value_69._fields[5])
                        _stmt_stack[-1].append(value_70)
                        value_71 = _storage._read_tag_1ace6f09ebc9cd(value_70, _roots.operands[-1])
                        value_72 = value_71 == 23
                        if value_72:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_73 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                                    _stmt_stack[-1].append(value_73)
                                    local_t2p_l12_ce5cecb714_73 = value_73
                                    _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_73)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_75 = local_t2p_l12_ce5cecb714_73
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                    local_t2p_l11_3de17e38ad_45.value = value_77
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l9_48b1474cb7_1.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell("")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l8_73d7c64049_0.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l12_ce5cecb714_73
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    def value_86(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_87 = capture0.get()
                                            value_88 = _Cell(value_87)
                                            value_89 = capture1.get()
                                            value_90 = _Cell(value_89)
                                            return value_86(value_88, value_90)
                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb), (state, capture0, capture1,))
                                    value_91 = _roots.keep(value_86(value_83, value_85))
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_80, value_81, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell("")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l8_73d7c64049_0.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l12_ce5cecb714_73
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    def value_101(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_102 = capture0.get()
                                            value_103 = _Cell(value_102)
                                            value_104 = capture1.get()
                                            value_105 = _Cell(value_104)
                                            return value_101(value_103, value_105)
                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34), (state, capture0, capture1,))
                                    value_106 = _roots.keep(value_101(value_98, value_100))
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_95, value_96, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseObserve_11989_83c46909b9(state, value_79, value_94, value_109)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_111 = local_t2p_l9_48b1474cb7_1.get()
                                _stmt_stack[-1].append(value_111)
                                if value_111.tag != 7:
                                    raise PortableFault(1, None)
                                value_112 = value_111._read(0)
                                _stmt_stack[-1].append(value_112)
                                if value_112 is None:
                                    raise PortableFault(1, None)
                                value_113 = value_112.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = (value_113._fields[5].get() if value_113._addressed & (1 << 5) else value_113._fields[5])
                                _stmt_stack[-1].append(value_114)
                                value_115 = _storage._read_tag_1ace6f09ebc9cd(value_114, _roots.operands[-1])
                                value_116 = value_115 == 12
                                if value_116:
                                    _stmt_stack.append([])
                                    try:
                                        value_117 = local_t2p_l9_48b1474cb7_1.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = local_t2p_l8_73d7c64049_0.get()
                                        _stmt_stack[-1].append(value_119)
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_119.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = (value_120._fields[1].get() if value_120._addressed & (1 << 1) else value_120._fields[1])
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell(value_121)
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_118, value_122)
                                        _stmt_stack[-1].append(value_123)
                                        local_t2p_l11_3de17e38ad_45.value = value_123
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_124 = local_t2p_l9_48b1474cb7_1.get()
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_125)
                                        if value_126:
                                            def value_127():
                                                with _roots.heap.statement_context:
                                                    value_128 = local_t2p_l8_73d7c64049_0.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    if value_128 is None:
                                                        raise PortableFault(1, None)
                                                    value_129 = value_128.get()
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = (value_129._fields[1].get() if value_129._addressed & (1 << 1) else value_129._fields[1])
                                                    _stmt_stack[-1].append(value_130)
                                                    if value_130 is None:
                                                        raise PortableFault(1, None)
                                                    value_131 = value_130.get()
                                                    _stmt_stack[-1].append(value_131)
                                                    value_132 = (value_131._fields[0].get() if value_131._addressed & (1 << 0) else value_131._fields[0])
                                                    _stmt_stack[-1].append(value_132)
                                                    def value_133():
                                                        def invoke():
                                                            return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134(state)
                                                        def clone():
                                                            return value_133()
                                                        return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134), (state, ))
                                                    value_134 = _roots.keep(value_133())
                                                    if value_132 is None:
                                                        raise PortableFault(1, None)
                                                    value_135 = value_132.invoke(value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    local_t2p_l11_3de17e38ad_45.value = value_135
                                            value_127()
                                        else:
                                            def value_136():
                                                with _roots.heap.statement_context:
                                                    value_137 = local_t2p_l9_48b1474cb7_1.get()
                                                    _stmt_stack[-1].append(value_137)
                                                    if value_137.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_138 = value_137._read(0)
                                                    _stmt_stack[-1].append(value_138)
                                                    if value_138 is None:
                                                        raise PortableFault(1, None)
                                                    value_139 = value_138.get()
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = (value_139._fields[5].get() if value_139._addressed & (1 << 5) else value_139._fields[5])
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = _storage._read_tag_1ace6f09ebc9cd(value_140, _roots.operands[-1])
                                                    value_142 = value_141 == 0
                                                    if value_142:
                                                        with _roots.heap.statement_context:
                                                            value_143 = local_t2p_l8_73d7c64049_0.get()
                                                            _stmt_stack[-1].append(value_143)
                                                            if value_143 is None:
                                                                raise PortableFault(1, None)
                                                            value_144 = value_143.get()
                                                            _stmt_stack[-1].append(value_144)
                                                            value_145 = (value_144._fields[1].get() if value_144._addressed & (1 << 1) else value_144._fields[1])
                                                            _stmt_stack[-1].append(value_145)
                                                            if value_145 is None:
                                                                raise PortableFault(1, None)
                                                            value_146 = value_145.get()
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = (value_146._fields[0].get() if value_146._addressed & (1 << 0) else value_146._fields[0])
                                                            _stmt_stack[-1].append(value_147)
                                                            def value_148():
                                                                def invoke():
                                                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70(state)
                                                                def clone():
                                                                    return value_148()
                                                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70), (state, ))
                                                            value_149 = _roots.keep(value_148())
                                                            if value_147 is None:
                                                                raise PortableFault(1, None)
                                                            value_150 = value_147.invoke(value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            local_t2p_l11_3de17e38ad_45.value = value_150
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_151 = _Cell("t2p: contextBridge native object transport is not qualified")
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_151)
                                                            _stmt_stack[-1].append(value_152)
                                                            raise _Return(value_152)
                                            value_136()
            _stmt_stack.append([])
            try:
                value_153 = local_t2p_l8_73d7c64049_0.get()
                _stmt_stack[-1].append(value_153)
                if value_153 is None:
                    raise PortableFault(1, None)
                value_154 = value_153.get()
                _stmt_stack[-1].append(value_154)
                value_155 = (value_154._fields[2].get() if value_154._addressed & (1 << 2) else value_154._fields[2])
                _stmt_stack[-1].append(value_155)
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l9_48b1474cb7_1.get()
                _stmt_stack[-1].append(value_157)
                value_158 = value_156.capacity
                try:
                    value_156.cells.append(_Cell(value_157))
                    value_159 = len(value_156.cells)
                    value_156.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                    if value_156.capacity != value_158:
                        value_156.owner = object()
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
                value_160 = local_t2p_l8_73d7c64049_0.get()
                _stmt_stack[-1].append(value_160)
                if value_160 is None:
                    raise PortableFault(1, None)
                value_161 = value_160.get()
                _stmt_stack[-1].append(value_161)
                value_162 = (value_161._fields[3].get() if value_161._addressed & (1 << 3) else value_161._fields[3])
                _stmt_stack[-1].append(value_162)
                if value_162 is None:
                    raise PortableFault(1, None)
                value_163 = value_162.get()
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l11_3de17e38ad_45.get()
                _stmt_stack[-1].append(value_164)
                value_165 = value_163.capacity
                try:
                    value_163.cells.append(_Cell(value_164))
                    value_166 = len(value_163.cells)
                    value_163.capacity = value_165 if value_166 <= value_165 else max(value_166, max(1, value_165 * 2))
                    if value_163.capacity != value_165:
                        value_163.owner = object()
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
                value_167 = local_t2p_l9_48b1474cb7_1.get()
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsArray_65896____b400271095(state, value_168)
                if value_169:
                    _stmt_stack.append([])
                    try:
                        value_170 = local_t2p_l9_48b1474cb7_1.get()
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_171)
                        local_t2p_l13_7c5e0b83ce_172 = value_172
                    except (_Return, _Thrown) as _stmt_error:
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
                            local_t2p_l14_1e0578a88a_173 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_175 = local_t2p_l14_1e0578a88a_173
                                    value_176 = local_t2p_l13_7c5e0b83ce_172
                                    value_177 = value_175 < value_176
                                    value_178 = value_177
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_178:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_179 = local_t2p_l11_3de17e38ad_45.get()
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        def value_181():
                                            nonlocal local_t2p_l13_7c5e0b83ce_172, local_t2p_l14_1e0578a88a_173
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_182 = local_t2p_l14_1e0578a88a_173
                                                    local_t2p_l15_c11a0aeb31_182 = value_182
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_184 = local_t2p_l15_c11a0aeb31_182
                                                value_185 = value_184 == 0.0
                                                if value_185:
                                                    value_186 = "0"
                                                else:
                                                    value_187 = local_t2p_l15_c11a0aeb31_182
                                                    value_188 = _roots.keep(_t2p_float_text(value_187, 64, "Decimal"))
                                                    value_186 = value_188
                                                value_189 = _roots.keep(value_186)
                                            return value_189
                                        value_190 = _roots.keep(value_181())
                                        value_191 = "" + value_190
                                        value_192 = _Cell(value_191)
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = local_t2p_l8_73d7c64049_0.get()
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = local_t2p_l9_48b1474cb7_1.get()
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        def value_197():
                                            nonlocal local_t2p_l13_7c5e0b83ce_172, local_t2p_l14_1e0578a88a_173
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_198 = local_t2p_l14_1e0578a88a_173
                                                    local_t2p_l16_0ee134e0ea_198 = value_198
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_200 = local_t2p_l16_0ee134e0ea_198
                                                value_201 = value_200 == 0.0
                                                if value_201:
                                                    value_202 = "0"
                                                else:
                                                    value_203 = local_t2p_l16_0ee134e0ea_198
                                                    value_204 = _roots.keep(_t2p_float_text(value_203, 64, "Decimal"))
                                                    value_202 = value_204
                                                value_205 = _roots.keep(value_202)
                                            return value_205
                                        value_206 = _roots.keep(value_197())
                                        value_207 = "" + value_206
                                        value_208 = _Cell(value_207)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_196, value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell(value_209)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_194, value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell(value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_180, value_192, value_212)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_214 = local_t2p_l14_1e0578a88a_173
                                        value_215 = value_214 + 1.0
                                        local_t2p_l14_1e0578a88a_173 = value_215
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
                        value_216 = local_t2p_l9_48b1474cb7_1.get()
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_217)
                        value_219 = not (value_218)
                        value_220 = value_219
                        if value_219:
                            value_221 = local_t2p_l9_48b1474cb7_1.get()
                            _stmt_stack[-1].append(value_221)
                            if value_221.tag != 7:
                                raise PortableFault(1, None)
                            value_222 = value_221._read(0)
                            _stmt_stack[-1].append(value_222)
                            if value_222 is None:
                                raise PortableFault(1, None)
                            value_223 = value_222.get()
                            _stmt_stack[-1].append(value_223)
                            value_224 = (value_223._fields[5].get() if value_223._addressed & (1 << 5) else value_223._fields[5])
                            _stmt_stack[-1].append(value_224)
                            value_225 = _storage._read_tag_1ace6f09ebc9cd(value_224, _roots.operands[-1])
                            value_226 = value_225 == 0
                            value_220 = value_226
                        if value_220:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_227 = local_t2p_l9_48b1474cb7_1.get()
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_de618a50001c.fn_t2p_rt_core_ts_ownKeys_316728____8feb3ef123(state, value_228)
                                    _stmt_stack[-1].append(value_229)
                                    local_t2p_l17_abcbcd630c_229 = _roots.bind(_Cell(value_229))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l18_8601e4b9fd_230 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_232 = local_t2p_l18_8601e4b9fd_230
                                                value_233 = local_t2p_l17_abcbcd630c_229.get()
                                                if value_233 is None:
                                                    raise PortableFault(1, None)
                                                value_234 = value_233.get()
                                                value_235 = len(value_234.cells)
                                                value_236 = int(value_235) & ((1 << 64) - 1)
                                                value_237 = float(value_236)
                                                value_238 = value_232 < value_237
                                                value_239 = value_238
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_239:
                                                break
                                            try:
                                                def value_240():
                                                    nonlocal local_t2p_l18_8601e4b9fd_230
                                                    with _roots.heap.statement_context:
                                                        value_241 = local_t2p_l11_3de17e38ad_45.get()
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = _Cell(value_241)
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = local_t2p_l17_abcbcd630c_229.get()
                                                        _stmt_stack[-1].append(value_243)
                                                        if value_243 is None:
                                                            raise PortableFault(1, None)
                                                        value_244 = value_243.get()
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = local_t2p_l18_8601e4b9fd_230
                                                        value_246 = value_245
                                                        if math.isnan(value_246):
                                                            value_246 = 0
                                                        elif math.isinf(value_246):
                                                            value_246 = ((1 << 64) - 1) if value_246 > 0 else 0
                                                        else:
                                                            value_246 = int(value_246)
                                                        value_247 = int(value_246) & ((1 << 64) - 1)
                                                        if value_247 < 0 or value_247 >= len(value_244.cells):
                                                            raise PortableFault(1, None)
                                                        value_248 = value_244.cells[value_247].get()
                                                        value_249 = _Cell(value_248)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = local_t2p_l8_73d7c64049_0.get()
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = _Cell(value_250)
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = local_t2p_l9_48b1474cb7_1.get()
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = _Cell(value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = local_t2p_l17_abcbcd630c_229.get()
                                                        _stmt_stack[-1].append(value_254)
                                                        if value_254 is None:
                                                            raise PortableFault(1, None)
                                                        value_255 = value_254.get()
                                                        _stmt_stack[-1].append(value_255)
                                                        value_256 = local_t2p_l18_8601e4b9fd_230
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
                                                        value_260 = _Cell(value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        value_261 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_253, value_260)
                                                        _stmt_stack[-1].append(value_261)
                                                        value_262 = _Cell(value_261)
                                                        _stmt_stack[-1].append(value_262)
                                                        value_263 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_251, value_262)
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = _Cell(value_263)
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_242, value_249, value_264)
                                                value_240()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_266():
                                                    nonlocal local_t2p_l18_8601e4b9fd_230
                                                    try:
                                                        value_267 = local_t2p_l18_8601e4b9fd_230
                                                        value_268 = value_267 + 1.0
                                                        local_t2p_l18_8601e4b9fd_230 = value_268
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_266()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        else:
                            pass
            try:
                value_269 = local_t2p_l11_3de17e38ad_45.get()
                _roots.operands[0].append(value_269)
                return value_269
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

def fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2):
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeCopy_33_ff5e537561"
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l20_414de710bd_1.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l19_4c1a73dcb3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l20_414de710bd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l21_5df930dc86_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, capture0, capture1, capture2)
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_13(value_16, value_18, value_20)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_13(value_8, value_10, value_12))
                if value_6 is None:
                    raise PortableFault(1, None)
                value_22 = value_6.invoke(value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4) -> None:
    "Generated function: fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3"
    global _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_de618a50001c
    if not _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_context_bridge_ts_jsBridgeExpose__f99e6078c3 = True
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, local_t2p_l24_80c640f929_2, local_t2p_l25_e68f9c066f_3, local_t2p_l26_3953cfda15_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 != 7
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: contextBridge needs its selected main-world object")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_9)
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
                value_11 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l23_70c7383ef8_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsHasProperty_115286____e5542d3470(state, value_12, value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("Cannot bind an API on top of an existing property on the window object")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        raise _Thrown("_exception_e18b50ad06c684", value_19, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l25_e68f9c066f_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l26_3953cfda15_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l27_bbe1d21ecf_24 = value_24
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l25_e68f9c066f_3.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l24_80c640f929_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l27_bbe1d21ecf_24
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, capture0, capture1)
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        return value_33(value_36, value_38)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e), (state, capture0, capture1,))
                value_39 = _roots.keep(value_33(value_30, value_32))
                if value_28 is None:
                    raise PortableFault(1, None)
                value_40 = value_28.invoke(value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l28_fa5f01525c_40 = value_40
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_40)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_42 = local_t2p_l27_bbe1d21ecf_24
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    value_46 = len(value_45.cells)
                    value_47 = int(value_46) & ((1 << 64) - 1)
                    value_48 = float(value_47)
                    value_49 = value_48 - 1.0
                    local_t2p_l29_4c5d1997b2_49 = value_49
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_51 = local_t2p_l29_4c5d1997b2_49
                            value_52 = value_51 >= 0.0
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
                                value_54 = local_t2p_l27_bbe1d21ecf_24
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _stmt_stack[-1].append(value_55)
                                value_56 = (value_55._fields[3].get() if value_55._addressed & (1 << 3) else value_55._fields[3])
                                _stmt_stack[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.get()
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l29_4c5d1997b2_49
                                value_59 = value_58
                                if math.isnan(value_59):
                                    value_59 = 0
                                elif math.isinf(value_59):
                                    value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                else:
                                    value_59 = int(value_59)
                                value_60 = int(value_59) & ((1 << 64) - 1)
                                if value_60 < 0 or value_60 >= len(value_57.cells):
                                    raise PortableFault(1, None)
                                value_61 = value_57.cells[value_60].get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsFreezeIntrinsic_347094__e6f391d4d1(state, value_62)
                                _stmt_stack[-1].append(value_63)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_64 = local_t2p_l29_4c5d1997b2_49
                                value_65 = value_64 - 1.0
                                local_t2p_l29_4c5d1997b2_49 = value_65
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
                value_66 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_66)
                if value_66.tag != 7:
                    raise PortableFault(1, None)
                value_67 = value_66._read(0)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l23_70c7383ef8_1.get()
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l28_fa5f01525c_40
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(True)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(False)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(False)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_68, value_70, value_72, value_73, value_74, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26(state, local_t2p_l30_f4b3324412_0):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_a8fce06f26 = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l30_f4b3324412_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_3, value_5)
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
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765 = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32_adacdc6612_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_4, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377"
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l33_2273933e52_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l33_2273933e52_0.get()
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
                value_13 = local_t2p_l34_ff37ecc8ca_1.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l35_b2aa569bbd_0.get()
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
                local_t2p_l39_f5e4bdac94_13 = value_13
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_13)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l40_8779ef86a9_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l40_8779ef86a9_15)
                    value_18 = value_17
                local_t2p_l41_2e65edf862_18 = value_18
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_18)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l42_cf6373f4d7_19 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_21 = local_t2p_l42_cf6373f4d7_19
                            value_22 = local_t2p_l38_1ba6fabe56_3.get()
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
                                value_29 = local_t2p_l41_2e65edf862_18
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l39_f5e4bdac94_13
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l38_1ba6fabe56_3.get()
                                _stmt_stack[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l42_cf6373f4d7_19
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
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_32, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = value_30.capacity
                                try:
                                    value_30.cells.append(_Cell(value_40))
                                    value_42 = len(value_30.cells)
                                    value_30.capacity = value_41 if value_42 <= value_41 else max(value_42, max(1, value_41 * 2))
                                    if value_30.capacity != value_41:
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
                                value_43 = local_t2p_l42_cf6373f4d7_19
                                value_44 = value_43 + 1.0
                                local_t2p_l42_cf6373f4d7_19 = value_44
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
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_45)
                local_t2p_l43_afdf41e8b9_45 = _roots.bind(_Cell(value_45))
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l35_b2aa569bbd_0.get()
                            _stmt_stack[-1].append(value_49)
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                            _stmt_stack[-1].append(value_51)
                            if value_51 is None:
                                raise PortableFault(1, None)
                            value_52 = value_51.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l36_817f2a98e4_1.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l41_2e65edf862_18
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            def value_58(capture0, capture1):
                                def invoke():
                                    return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765(state, capture0, capture1)
                                def clone():
                                    value_59 = capture0.get()
                                    value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                    value_61 = _Cell(value_60)
                                    value_62 = capture1.get()
                                    value_63 = _Cell(value_62)
                                    return value_58(value_61, value_63)
                                return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6002ea0765), (state, capture0, capture1,))
                            value_64 = _roots.keep(value_58(value_55, value_57))
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_65 = value_53.invoke(value_64)
                            _stmt_stack[-1].append(value_65)
                            local_t2p_l43_afdf41e8b9_45.value = value_65
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_48:
                        if value_48.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l44_98e87f3811_65 = _roots.bind(_Cell(value_48.value))
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l44_98e87f3811_65.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l35_b2aa569bbd_0.get()
                                    _stmt_stack[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_68, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    raise _Thrown("_exception_e18b50ad06c684", value_73, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_48:
                    value_47 = value_48
                if not isinstance(value_47, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_47):
                            pass
                    except BaseException as value_48:
                        value_47 = value_48
                if value_47 is not None:
                    raise value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_74)
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                _stmt_stack[-1].append(value_75)
                value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                _stmt_stack[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _roots.keep(local_t2p_l43_afdf41e8b9_45)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                def value_83(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377(state, capture0, capture1)
                    def clone():
                        value_84 = capture0.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        return value_83(value_85, value_87)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_6c02e43377), (state, capture0, capture1,))
                value_88 = _roots.keep(value_83(value_80, value_82))
                if value_78 is None:
                    raise PortableFault(1, None)
                value_89 = value_78.invoke(value_88)
                _stmt_stack[-1].append(value_89)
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
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_408b965f26 = True
    with state._heap.frame(state, (local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l45_43479e4ff3_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l46_1d7e83e9bb_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                def value_9(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        value_12 = capture1.get()
                        value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                        value_14 = _Cell(value_13)
                        return value_9(value_11, value_14)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_1_8046c19a48), (state, capture0, capture1,))
                value_15 = _roots.keep(value_9(value_6, value_8))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_3, value_4, value_16)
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_14aa26f433"
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l47_e24738c294_0.get()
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
                value_13 = local_t2p_l48_6e13c3f6c3_1.get()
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
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_12, value_18)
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l49_dfa465f779_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l50_a93244f920_1.get()
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l51_495981ac44_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l51_495981ac44_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_6, value_8, value_16)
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

_linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = False
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_e574cfe6bb = True
    with state._heap.frame(state, (local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_5)
                local_t2p_l56_3eec12e389_5 = _roots.bind(_Cell(value_5))
            except (_Return, _Thrown) as _stmt_error:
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
                            value_9 = local_t2p_l52_4223434bf1_0.get()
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
                            value_14 = local_t2p_l52_4223434bf1_0.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l55_88de113ff7_3.get()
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
                            local_t2p_l56_3eec12e389_5.value = value_24
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_8.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l57_b6d032597d_24 = _roots.bind(_Cell(value_8.value))
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l53_5fc9cb59f5_1.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = (value_27._fields[2].get() if value_27._addressed & (1 << 2) else value_27._fields[2])
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_32 = local_t2p_l57_b6d032597d_24.get()
                                            value_33 = _Cell(value_32)
                                            value_34 = _Vector([value_33], 1)
                                            local_t2p_l58_6c79e4146d_34 = _roots.bind(_Cell(value_34))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_36 = _roots.keep(local_t2p_l58_6c79e4146d_34)
                                        value_37 = value_36
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_29, value_31, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    raise _Return(value_39)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l52_4223434bf1_0.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                _stmt_stack[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _stmt_stack[-1].append(value_43)
                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l53_5fc9cb59f5_1.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _roots.keep(local_t2p_l56_3eec12e389_5)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532(state, capture0, capture1)
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        return value_49(value_51, value_53)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_0f084d6532), (state, capture0, capture1,))
                value_54 = _roots.keep(value_49(value_46, value_48))
                if value_44 is None:
                    raise PortableFault(1, None)
                value_55 = value_44.invoke(value_54)
                _stmt_stack[-1].append(value_55)
                raise _Return(value_55)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72"
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72 = True
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l60_9f8a8b22eb_1.get()
                        value_10 = _Cell(value_9)
                        value_11 = _Vector([value_10], 1)
                        local_t2p_l61_2f58a2b6a6_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l61_2f58a2b6a6_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_6, value_8, value_15)
                _stmt_stack[-1].append(value_16)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34(state, local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_506a0bbc34"
    with state._heap.frame(state, (local_t2p_l62_b3013a9588_0, local_t2p_l63_db453540ac_1, local_t2p_l64_adcd6ff785_2, local_t2p_l65_f9c133897b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l65_f9c133897b_3.get()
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
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l62_b3013a9588_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_context_bridge_ts_errorCopy_787___91a2752840(state, value_10, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l66_5e235f308e_15 = value_15
                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l62_b3013a9588_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l63_db453540ac_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l66_5e235f308e_15
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72(state, capture0, capture1)
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        return value_26(value_28, value_31)
                    return _Function(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72, invoke, clone, state._function_code(fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_035c336c72), (state, capture0, capture1,))
                value_32 = _roots.keep(value_26(value_23, value_25))
                if value_21 is None:
                    raise PortableFault(1, None)
                value_33 = value_21.invoke(value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134, unit_73e301235121
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_8359f7d134:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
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
                        local_t2p_l67_c324e1f797_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l67_c324e1f797_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_5)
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
    global _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70, unit_3d0c4d3b503e
    if not _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        _linked_fn_t2p_rt_context_bridge_ts_t2p_static_fn_2_c40f07ad70 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_306bc3b512"
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l69_b7c6e616fa_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l70_df915044d4_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_context_bridge_ts_state_685____bf40623515(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1):
    "Generated function: fn_t2p_rt_context_bridge_ts_t2p_static_fn_3_9b911d068e"
    with state._heap.frame(state, (local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l72_8a8b358134_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l71_410ee583b3_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_context_bridge_ts_copy_1117____0e90bbcc19(state, value_4, value_6)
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
            return None
        except _Return as returned:
            return returned.value
