# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_event_ts_JsElectronEvent_cec179171b(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f6576656e745f7473_s4a73456c656374726f6e4576656e74735f373833"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(0)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(1)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(2)

_linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5 = False
def fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5"
    global _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5:
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_7f63d93b76(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l2_2f5406a576_3 = value_3
                _roots.scopes[-1].append(local_t2p_l2_2f5406a576_3)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l3_4724bf89c3_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l3_4724bf89c3_4
                            value_7 = local_t2p_l2_2f5406a576_3
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l2_2f5406a576_3
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l3_4724bf89c3_4
                                value_17 = value_16
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                                value_22 = local_t2p_l0_f2d30b3280_0.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l2_2f5406a576_3
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = local_t2p_l3_4724bf89c3_4
                                        value_27 = value_26
                                        if math.isnan(value_27):
                                            value_27 = 0
                                        elif math.isinf(value_27):
                                            value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                        else:
                                            value_27 = int(value_27)
                                        value_28 = int(value_27) & ((1 << 64) - 1)
                                        if value_28 < 0 or value_28 >= len(value_25.cells):
                                            raise PortableFault(1, None)
                                        value_29 = value_25.cells[value_28].get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l1_135d58562b_1.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4693c9702b(state, value_30, value_32)
                                        _stmt_stack[-1].append(value_33)
                                        _roots.operands[0].append(value_33)
                                        return value_33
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
                                value_34 = local_t2p_l3_4724bf89c3_4
                                value_35 = value_34 + 1.0
                                local_t2p_l3_4724bf89c3_4 = value_35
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
                value_36 = local_t2p_l0_f2d30b3280_0.get()
                value_37 = "t2p: native theme/Event metadata is absent: " + value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583 = False
def fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1) -> bool:
    "Generated function: fn_t2p_rt_electron_event_ts_state_1217____77a41ff583"
    global _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_event_ts_state_1217____77a41ff583 = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5_b0cb50bf84_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l4_683efe3e44_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l5_b0cb50bf84_1.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = id(value_11) in value_9.entries
                    value_6 = value_12
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_13)
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l5_b0cb50bf84_1.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16.tag != 7:
                            raise PortableFault(1, None)
                        value_17 = value_16._read(0)
                        _stmt_stack[-1].append(value_17)
                        if not isinstance(value_15, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
                        value_18 = _roots.keep(value_15.entries.get(id(value_17)))
                        if value_18 is None:
                            value_19 = False
                        else:
                            value_19 = value_18[1]
                        value_20 = _roots.keep(value_19)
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
                value_21 = _Cell("Illegal invocation: Function must be called on an object of type Event")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                _stmt_stack[-1].append(value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345 = False
def fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, local_t2p_l6_67104717c4_0):
    "Generated function: fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345"
    global _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345, unit_232313f05355, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345 = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6_67104717c4_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l7_cf2c831fd4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l7_cf2c831fd4_10
                value_13 = value_12.tag
                value_14 = value_13 == 7
                if value_14:
                    try:
                        value_15 = None
                        try:
                            value_17 = local_t2p_l7_cf2c831fd4_10
                            if value_17.tag != 7:
                                raise PortableFault(1, None)
                            value_18 = value_17._read(0)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_16 = value_19
                        except PortableFault as value_20:
                            value_15 = value_20
                            value_16 = None
                        if value_15 is not None:
                            raise value_15
                        value_16._cell(9).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l6_67104717c4_0.get()
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l7_cf2c831fd4_10
                        if value_24.tag != 7:
                            raise PortableFault(1, None)
                        value_25 = value_24._read(0)
                        _stmt_stack[-1].append(value_25)
                        if not isinstance(value_23, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_23.check(state._heap, value_25, 1, "t2p: invalid weak-table handle")
                        value_23.set_entry(value_25, False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l7_cf2c831fd4_10
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2 = False
def fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2(state):
    "Generated function: fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2"
    global _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2, unit_3d0c4d3b503e, unit_4c5cef84dd7f, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source import electron_theme_metadata_a357ab6fc9 as unit_4c5cef84dd7f
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_event_ts_jsElectronEvent_ddf06995c2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_1)
                        value_2 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_2)
                        value_3 = _roots.keep(_WeakMap(state._heap))
                        value_4 = _roots.keep(Type_t2p_rt_electron_event_ts_JsElectronEvent_cec179171b(value_1, value_2, value_3))
                        local_t2p_l8_73d7c64049_4 = _roots.bind(_Cell(value_4))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l8_73d7c64049_4)
                    value_7 = value_6
                local_t2p_l9_48b1474cb7_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = None
                try:
                    value_11 = local_t2p_l9_48b1474cb7_7.get()
                    _stmt_stack[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = _Cell("Event")
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9_48b1474cb7_7.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_14, value_21)
                _stmt_stack[-1].append(value_22)
                if value_9 is not None:
                    raise value_9
                value_10._cell(0).value = value_22
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l9_48b1474cb7_7.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("prototype")
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9_48b1474cb7_7.get()
                _stmt_stack[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _stmt_stack[-1].append(value_29)
                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_26, value_27, value_31, value_32, value_33, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = _Cell("Event.prototype.preventDefault")
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9_48b1474cb7_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        return value_39(value_41)
                    return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a), (state, capture0,))
                value_42 = _roots.keep(value_39(value_38))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_36, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l10_bfb1783f2d_44 = _roots.bind(_Cell(value_44))
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = _Cell("Event.prototype.defaultPrevented.get")
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9_48b1474cb7_7.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                def value_49(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        return value_49(value_51)
                    return _Function(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c, invoke, clone, state._function_code(fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c), (state, capture0,))
                value_52 = _roots.keep(value_49(value_48))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = fn_t2p_rt_electron_event_ts_jsThemeCallable_c3ce1d21c5(state, value_46, value_53)
                _stmt_stack[-1].append(value_54)
                local_t2p_l11_3de17e38ad_54 = _roots.bind(_Cell(value_54))
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_4c5cef84dd7f.fn_t2p_rt_electron_theme_metadata_ts_jsThem_239adc1645(state)
                _stmt_stack[-1].append(value_56)
                local_t2p_l12_ce5cecb714_56 = value_56
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_56)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l13_7c5e0b83ce_57 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_59 = local_t2p_l13_7c5e0b83ce_57
                            value_60 = local_t2p_l12_ce5cecb714_56
                            if value_60 is None:
                                raise PortableFault(1, None)
                            value_61 = value_60.get()
                            value_62 = len(value_61.cells)
                            value_63 = int(value_62) & ((1 << 64) - 1)
                            value_64 = float(value_63)
                            value_65 = value_59 < value_64
                            value_66 = value_65
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_66:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_67 = local_t2p_l12_ce5cecb714_56
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    value_69 = local_t2p_l13_7c5e0b83ce_57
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
                                    local_t2p_l14_1e0578a88a_72 = _roots.bind(_Cell(value_72))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_74 = local_t2p_l14_1e0578a88a_72.get()
                                    _stmt_stack[-1].append(value_74)
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                                    value_77 = value_76 == "Event.prototype"
                                    if value_77:
                                        def value_78():
                                            nonlocal local_t2p_l13_7c5e0b83ce_57
                                            with _roots.heap.statement_context:
                                                value_79 = local_t2p_l14_1e0578a88a_72.get()
                                                _stmt_stack[-1].append(value_79)
                                                if value_79 is None:
                                                    raise PortableFault(1, None)
                                                value_80 = value_79.get()
                                                _stmt_stack[-1].append(value_80)
                                                value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                                value_82 = value_81 == "defaultPrevented"
                                                if value_82:
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l9_48b1474cb7_7.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        if value_83 is None:
                                                            raise PortableFault(1, None)
                                                        value_84 = value_83.get()
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_87)
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = (value_88._fields[1].get() if value_88._addressed & (1 << 1) else value_88._fields[1])
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = local_t2p_l11_3de17e38ad_54.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = _Cell(value_93)
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        if value_95 is None:
                                                            raise PortableFault(1, None)
                                                        value_96 = value_95.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = (value_96._fields[2].get() if value_96._addressed & (1 << 2) else value_96._fields[2])
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        if value_99 is None:
                                                            raise PortableFault(1, None)
                                                        value_100 = value_99.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = (value_100._fields[3].get() if value_100._addressed & (1 << 3) else value_100._fields[3])
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_46a31b2e79(state, value_86, value_90, value_92, value_94, value_98, value_102)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_104 = local_t2p_l9_48b1474cb7_7.get()
                                                        _stmt_stack[-1].append(value_104)
                                                        if value_104 is None:
                                                            raise PortableFault(1, None)
                                                        value_105 = value_104.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_108)
                                                        if value_108 is None:
                                                            raise PortableFault(1, None)
                                                        value_109 = value_108.get()
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_112)
                                                        if value_112 is None:
                                                            raise PortableFault(1, None)
                                                        value_113 = value_112.get()
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = (value_113._fields[1].get() if value_113._addressed & (1 << 1) else value_113._fields[1])
                                                        value_115 = value_114 == "constructor"
                                                        if value_115:
                                                            value_117 = local_t2p_l9_48b1474cb7_7.get()
                                                            _stmt_stack[-1].append(value_117)
                                                            if value_117 is None:
                                                                raise PortableFault(1, None)
                                                            value_118 = value_117.get()
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = (value_118._fields[0].get() if value_118._addressed & (1 << 0) else value_118._fields[0])
                                                            _stmt_stack[-1].append(value_119)
                                                            value_116 = value_119
                                                        else:
                                                            value_120 = local_t2p_l10_bfb1783f2d_44.get()
                                                            _stmt_stack[-1].append(value_120)
                                                            value_116 = value_120
                                                        value_121 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        if value_122 is None:
                                                            raise PortableFault(1, None)
                                                        value_123 = value_122.get()
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = (value_123._fields[2].get() if value_123._addressed & (1 << 2) else value_123._fields[2])
                                                        value_125 = _Cell(value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_126)
                                                        if value_126 is None:
                                                            raise PortableFault(1, None)
                                                        value_127 = value_126.get()
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = (value_127._fields[4].get() if value_127._addressed & (1 << 4) else value_127._fields[4])
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = local_t2p_l14_1e0578a88a_72.get()
                                                        _stmt_stack[-1].append(value_130)
                                                        if value_130 is None:
                                                            raise PortableFault(1, None)
                                                        value_131 = value_130.get()
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = (value_131._fields[3].get() if value_131._addressed & (1 << 3) else value_131._fields[3])
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_107, value_111, value_121, value_125, value_129, value_133)
                                        value_78()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_135 = local_t2p_l13_7c5e0b83ce_57
                                value_136 = value_135 + 1.0
                                local_t2p_l13_7c5e0b83ce_57 = value_136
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
                value_137 = local_t2p_l9_48b1474cb7_7.get()
                _roots.operands[0].append(value_137)
                return value_137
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

def fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_1_f6561a9d39"
    with state._heap.frame(state, (local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, local_t2p_l17_abcbcd630c_2, local_t2p_l18_8601e4b9fd_3, local_t2p_l19_4c1a73dcb3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l15_c11a0aeb31_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_electron_event_ts_jsElectronEvent_15b786f345(state, value_7)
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

_linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a = False
def fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, local_t2p_l24_80c640f929_4):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a"
    global _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_bbaabdd94a = True
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3, local_t2p_l24_80c640f929_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l20_414de710bd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l23_70c7383ef8_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l23_70c7383ef8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = value_11.tag
                value_13 = value_12 == 7
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l20_414de710bd_0.get()
                        _stmt_stack[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l23_70c7383ef8_3.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17.tag != 7:
                            raise PortableFault(1, None)
                        value_18 = value_17._read(0)
                        _stmt_stack[-1].append(value_18)
                        if not isinstance(value_16, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_16.check(state._heap, value_18, 1, "t2p: invalid weak-table handle")
                        value_16.set_entry(value_18, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c = False
def fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4):
    "Generated function: fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c"
    global _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_event_ts_t2p_static_fn_2_aa051dd67c = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l28_fa5f01525c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_event_ts_state_1217____77a41ff583(state, value_7, value_9)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_11)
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
