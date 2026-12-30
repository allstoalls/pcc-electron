# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_power_ts_JsPowerHost_543_fe0197f326(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f706f7765725f7473_s4a73506f776572486f73745f353433"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(0)

    @property
    def _slot_query_a8b771920b(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_power_ts_JsElectronPower_dbd1d2814d(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f706f7765725f7473_s4a73456c656374726f6e506f7765725f363535"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(1)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(2)

    @property
    def _slot_emitter_886f7a3925(self):
        return self._cell(3)

    @property
    def _slot_native_bef32d2c31(self):
        return self._cell(4)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(5)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(6)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(7)

_linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c = False
def fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state):
    "Generated function: fn_t2p_rt_electron_power_ts_missing_823____8e0419817c"
    global _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_power_ts_missing_823____8e0419817c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron powerMonitor requires its native platform host")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_1)
                _stmt_stack[-1].append(value_2)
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

def fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state):
    "Generated function: fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        def value_1():
                            def invoke():
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_power_ts_JsPowerHost_543_fe0197f326(value_2, value_4, value_6))
                        local_t2p_l0_f2d30b3280_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l0_f2d30b3280_7)
                    value_10 = value_9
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

_linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f = False
def fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, local_t2p_l1_135d58562b_0) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f"
    global _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1_135d58562b_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Electron powerMonitor owner has retired")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_6)
                        _stmt_stack[-1].append(value_7)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047 = False
def fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047"
    global _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047, unit_232313f05355, unit_9255054cf04b, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[10].get() if value_9._addressed & (1 << 10) else value_9._fields[10])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l2_2f5406a576_0.get()
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                        value_17 = _Cell(value_16)
                        value_18 = _Vector([value_17], 1)
                        local_t2p_l4_683efe3e44_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l4_683efe3e44_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_11, value_13, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_24, value_30)
                value_32 = not (value_31)
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = _Cell("t2p: changed PowerMonitor superclass requires its original constructor protocol")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        _roots.operands[0].append(value_34)
                        return value_34
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _stmt_stack[-1].append(value_38)
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3_4724bf89c3_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = _Vector([], 0)
                        local_t2p_l5_b0cb50bf84_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l5_b0cb50bf84_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_40, value_42, value_47)
                _stmt_stack[-1].append(value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l3_4724bf89c3_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("once")
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l2_2f5406a576_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l3_4724bf89c3_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6(state, capture0, capture1)
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                        value_61 = _Cell(value_60)
                        return value_56(value_58, value_61)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6), (state, capture0, capture1,))
                value_62 = _roots.keep(value_56(value_53, value_55))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("this.once")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_50, value_51, value_63, value_64)
                _stmt_stack[-1].append(value_65)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l3_4724bf89c3_1.get()
                _roots.operands[0].append(value_66)
                return value_66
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

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f(state, local_t2p_l6_67104717c4_0):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f, unit_fb242695fc4b
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_c as unit_fb242695fc4b
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_c4e4b0075f = True
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l6_67104717c4_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_fb242695fc4b.fn_t2p_rt_node24_events_ts_jsNode24Emitter__66e5d05eee(state)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, value_3, value_5)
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

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc, unit_232313f05355, unit_31f10b67858e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_9255054cf04b, unit_978244ecfe9e, unit_a1d34a11e5f0, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d577c6c56bab, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_a as unit_31f10b67858e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_a1d34a11e5f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_power_metadata_a9df6de2f1 as unit_d577c6c56bab
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_b9cfd19ebc = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l9_48b1474cb7_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l9_48b1474cb7_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l8_73d7c64049_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_17)
                        value_18 = fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(Type_t2p_rt_electron_power_ts_JsElectronPower_dbd1d2814d(value_13, value_14, value_15, value_16, value_17, value_18, value_19, True))
                        local_t2p_l10_bfb1783f2d_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l10_bfb1783f2d_20)
                    value_23 = value_22
                local_t2p_l11_3de17e38ad_23 = value_23
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                _stmt_stack[-1].append(value_25)
                local_t2p_l12_ce5cecb714_25 = value_25
                _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_25)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l13_7c5e0b83ce_26 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l14_1e0578a88a_27 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_29 = local_t2p_l14_1e0578a88a_27
                            value_30 = local_t2p_l12_ce5cecb714_25
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = len(value_31.cells)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            value_34 = float(value_33)
                            value_35 = value_29 < value_34
                            value_36 = value_35
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_36:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l12_ce5cecb714_25
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l14_1e0578a88a_27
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
                                _stmt_stack[-1].append(value_42)
                                if value_42 is None:
                                    raise PortableFault(1, None)
                                value_43 = value_42.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                value_45 = value_44 == "PowerMonitor"
                                if value_45:
                                    try:
                                        value_46 = local_t2p_l12_ce5cecb714_25
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_48 = local_t2p_l14_1e0578a88a_27
                                        value_49 = value_48
                                        if math.isnan(value_49):
                                            value_49 = 0
                                        elif math.isinf(value_49):
                                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                                        else:
                                            value_49 = int(value_49)
                                        value_50 = int(value_49) & ((1 << 64) - 1)
                                        if value_50 < 0 or value_50 >= len(value_47.cells):
                                            raise PortableFault(1, None)
                                        value_51 = value_47.cells[value_50].get()
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        value_53 = (value_52._fields[4].get() if value_52._addressed & (1 << 4) else value_52._fields[4])
                                        local_t2p_l13_7c5e0b83ce_26 = value_53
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
                                value_54 = local_t2p_l14_1e0578a88a_27
                                value_55 = value_54 + 1.0
                                local_t2p_l14_1e0578a88a_27 = value_55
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
                value_56 = None
                try:
                    value_58 = local_t2p_l11_3de17e38ad_23
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58.get()
                    _stmt_stack[-1].append(value_59)
                    value_57 = value_59
                except PortableFault as value_60:
                    value_56 = value_60
                    value_57 = None
                value_61 = _Cell("PowerMonitor")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(0.0)
                _stmt_stack[-1].append(value_62)
                def value_63():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_63()
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l11_3de17e38ad_23
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        return value_68(value_70)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58), (state, capture0,))
                value_71 = _roots.keep(value_68(value_67))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l13_7c5e0b83ce_26
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSourceHostFunction_8437_76287ef64f(state, value_61, value_62, value_65, value_72, value_74)
                _stmt_stack[-1].append(value_75)
                if value_56 is not None:
                    raise value_56
                value_57._cell(1).value = value_75
            except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l11_3de17e38ad_23
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _stmt_stack[-1].append(value_77)
                value_78 = (value_77._fields[1].get() if value_77._addressed & (1 << 1) else value_77._fields[1])
                _stmt_stack[-1].append(value_78)
                value_79 = value_78.tag
                value_80 = value_79 == 7
                if value_80:
                    try:
                        value_81 = None
                        try:
                            value_83 = local_t2p_l11_3de17e38ad_23
                            if value_83 is None:
                                raise PortableFault(1, None)
                            value_84 = value_83.get()
                            value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                            if value_85.tag != 7:
                                raise PortableFault(1, None)
                            value_86 = value_85._read(0)
                            if value_86 is None:
                                raise PortableFault(1, None)
                            value_87 = value_86.get()
                            value_82 = value_87
                        except PortableFault as value_88:
                            value_81 = value_88
                            value_82 = None
                        value_89 = local_t2p_l8_73d7c64049_1.get()
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89.get()
                        value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                        if value_81 is not None:
                            raise value_81
                        value_82._cell(0).value = value_91
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l11_3de17e38ad_23
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = (value_93._fields[1].get() if value_93._addressed & (1 << 1) else value_93._fields[1])
                        _stmt_stack[-1].append(value_94)
                        if value_94.tag != 7:
                            raise PortableFault(1, None)
                        value_95 = value_94._read(0)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("prototype")
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l9_48b1474cb7_11.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(False)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(False)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_96, value_97, value_99, value_100, value_101, value_102)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l9_48b1474cb7_11.get()
                _stmt_stack[-1].append(value_104)
                value_105 = value_104.tag
                value_106 = value_105 == 7
                if value_106:
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l9_48b1474cb7_11.get()
                        _stmt_stack[-1].append(value_107)
                        if value_107.tag != 7:
                            raise PortableFault(1, None)
                        value_108 = value_107._read(0)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("constructor")
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l11_3de17e38ad_23
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(False)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(True)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(True)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_109, value_110, value_114, value_115, value_116, value_117)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_119 = [_Cell(item) for item in ("getSystemIdleState", "getCurrentThermalState", "getSystemIdleTime", "isOnBatteryPower",)]
                        value_120 = _Vector(value_119, 4)
                        local_t2p_l15_c11a0aeb31_120 = _roots.bind(_Cell(value_120))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l15_c11a0aeb31_120)
                    value_123 = value_122
                local_t2p_l16_0ee134e0ea_123 = value_123
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_123)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l17_abcbcd630c_124 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_126 = local_t2p_l17_abcbcd630c_124
                            value_127 = local_t2p_l16_0ee134e0ea_123
                            if value_127 is None:
                                raise PortableFault(1, None)
                            value_128 = value_127.get()
                            value_129 = len(value_128.cells)
                            value_130 = int(value_129) & ((1 << 64) - 1)
                            value_131 = float(value_130)
                            value_132 = value_126 < value_131
                            value_133 = value_132
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_133:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_134 = local_t2p_l16_0ee134e0ea_123
                                    if value_134 is None:
                                        raise PortableFault(1, None)
                                    value_135 = value_134.get()
                                    value_136 = local_t2p_l17_abcbcd630c_124
                                    value_137 = value_136
                                    if math.isnan(value_137):
                                        value_137 = 0
                                    elif math.isinf(value_137):
                                        value_137 = ((1 << 64) - 1) if value_137 > 0 else 0
                                    else:
                                        value_137 = int(value_137)
                                    value_138 = int(value_137) & ((1 << 64) - 1)
                                    if value_138 < 0 or value_138 >= len(value_135.cells):
                                        raise PortableFault(1, None)
                                    value_139 = value_135.cells[value_138].get()
                                    local_t2p_l18_8601e4b9fd_139 = value_139
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_141 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = local_t2p_l18_8601e4b9fd_139
                                    value_144 = "PowerMonitor.prototype." + value_143
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = local_t2p_l11_3de17e38ad_23
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = local_t2p_l18_8601e4b9fd_139
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    def value_150(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_151 = capture0.get()
                                            value_152 = _Cell(value_151)
                                            value_153 = capture1.get()
                                            value_154 = _Cell(value_153)
                                            return value_150(value_152, value_154)
                                        return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac), (state, capture0, capture1,))
                                    value_155 = _roots.keep(value_150(value_147, value_149))
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = unit_a1d34a11e5f0.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_443f258845(state, value_142, value_145, value_156)
                                    _stmt_stack[-1].append(value_157)
                                    local_t2p_l19_4c1a73dcb3_157 = _roots.bind(_Cell(value_157))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_159 = local_t2p_l9_48b1474cb7_11.get()
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = value_159.tag
                                    value_161 = value_160 == 7
                                    if value_161:
                                        def value_162():
                                            nonlocal local_t2p_l13_7c5e0b83ce_26, local_t2p_l17_abcbcd630c_124, local_t2p_l18_8601e4b9fd_139
                                            with _roots.heap.statement_context:
                                                value_163 = local_t2p_l9_48b1474cb7_11.get()
                                                _stmt_stack[-1].append(value_163)
                                                if value_163.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_164 = value_163._read(0)
                                                _stmt_stack[-1].append(value_164)
                                                value_165 = _Cell(value_164)
                                                _stmt_stack[-1].append(value_165)
                                                value_166 = local_t2p_l18_8601e4b9fd_139
                                                value_167 = _Cell(value_166)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = local_t2p_l19_4c1a73dcb3_157.get()
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = _Cell(value_168)
                                                _stmt_stack[-1].append(value_169)
                                                value_170 = _Cell(False)
                                                _stmt_stack[-1].append(value_170)
                                                value_171 = _Cell(True)
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = _Cell(True)
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_165, value_167, value_169, value_170, value_171, value_172)
                                        value_162()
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
                                value_174 = local_t2p_l17_abcbcd630c_124
                                value_175 = value_174 + 1.0
                                local_t2p_l17_abcbcd630c_124 = value_175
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
                value_176 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("PowerMonitor.prototype.onBatteryPower.get")
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l11_3de17e38ad_23
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                def value_181(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_182 = capture0.get()
                        value_183 = _Cell(value_182)
                        return value_181(value_183)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0), (state, capture0,))
                value_184 = _roots.keep(value_181(value_180))
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_a1d34a11e5f0.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_443f258845(state, value_177, value_178, value_185)
                _stmt_stack[-1].append(value_186)
                local_t2p_l20_414de710bd_186 = value_186
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_186)
            except (_Return, _Thrown) as _stmt_error:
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
                value_188 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_191, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_195)
                _stmt_stack[-1].append(value_196)
                local_t2p_l21_5df930dc86_196 = value_196
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_196)
            except (_Return, _Thrown) as _stmt_error:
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
                value_198 = local_t2p_l21_5df930dc86_196
                value_199 = value_198.tag
                value_200 = value_199 == 7
                if value_200:
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l21_5df930dc86_196
                        if value_201.tag != 7:
                            raise PortableFault(1, None)
                        value_202 = value_201._read(0)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell("get")
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l20_414de710bd_186
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(True)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(True)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(True)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_203, value_204, value_206, value_207, value_208, value_209)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_211 = local_t2p_l21_5df930dc86_196
                        if value_211.tag != 7:
                            raise PortableFault(1, None)
                        value_212 = value_211._read(0)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("configurable")
                        _stmt_stack[-1].append(value_214)
                        value_215 = True
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(True)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(True)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(True)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineData_32015____f53db493eb(state, value_213, value_214, value_217, value_218, value_219, value_220)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_222 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsObjectGlobal_360435____9292204005(state)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_224)
                value_225 = local_t2p_l9_48b1474cb7_11.get()
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = local_t2p_l21_5df930dc86_196
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                def value_229(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a(state, capture0, capture1)
                    def clone():
                        value_230 = capture0.get()
                        value_231 = _storage._copy_e18b50ad06c684(value_230, True)
                        value_232 = _Cell(value_231)
                        value_233 = capture1.get()
                        value_234 = _storage._copy_e18b50ad06c684(value_233, True)
                        value_235 = _Cell(value_234)
                        return value_229(value_232, value_235)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a), (state, capture0, capture1,))
                value_236 = _roots.keep(value_229(value_226, value_228))
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("Object.defineProperty")
                _stmt_stack[-1].append(value_238)
                value_239 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_223, value_224, value_237, value_238)
                _stmt_stack[-1].append(value_239)
            except (_Return, _Thrown) as _stmt_error:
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
                value_240 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = local_t2p_l11_3de17e38ad_23
                if value_242 is None:
                    raise PortableFault(1, None)
                value_243 = value_242.get()
                _stmt_stack[-1].append(value_243)
                value_244 = (value_243._fields[1].get() if value_243._addressed & (1 << 1) else value_243._fields[1])
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("PowerMonitor")
                _stmt_stack[-1].append(value_246)
                def value_247():
                    def invoke():
                        return unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state)
                    def clone():
                        return value_247()
                    return _Function(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, invoke, clone, state._function_code(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565), (state, ))
                value_248 = _roots.keep(value_247())
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_31f10b67858e.fn_t2p_rt_node24_events_ts_jsEmitterComplet_47258956ca(state, value_241, value_245, value_246, value_249)
            except (_Return, _Thrown) as _stmt_error:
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
                value_251 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = local_t2p_l9_48b1474cb7_11.get()
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell("PowerMonitor.prototype")
                _stmt_stack[-1].append(value_255)
                def value_256():
                    def invoke():
                        return unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565(state)
                    def clone():
                        return value_256()
                    return _Function(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565, invoke, clone, state._function_code(unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_1543843565), (state, ))
                value_257 = _roots.keep(value_256())
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_31f10b67858e.fn_t2p_rt_node24_events_ts_jsEmitterComplet_47258956ca(state, value_252, value_254, value_255, value_258)
            except (_Return, _Thrown) as _stmt_error:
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
                value_260 = None
                try:
                    value_262 = local_t2p_l11_3de17e38ad_23
                    if value_262 is None:
                        raise PortableFault(1, None)
                    value_263 = value_262.get()
                    _stmt_stack[-1].append(value_263)
                    value_261 = value_263
                except PortableFault as value_264:
                    value_260 = value_264
                    value_261 = None
                value_265 = local_t2p_l11_3de17e38ad_23
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = local_t2p_l9_48b1474cb7_11.get()
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_268, value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, value_266, value_274)
                _stmt_stack[-1].append(value_275)
                if value_260 is not None:
                    raise value_260
                value_261._cell(0).value = value_275
            except (_Return, _Thrown) as _stmt_error:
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
                value_276 = local_t2p_l11_3de17e38ad_23
                _roots.operands[0].append(value_276)
                return value_276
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

def fn_t2p_rt_electron_power_ts_jsElectronPower_4c829044a3(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_4c829044a3"
    with state._heap.frame(state, (local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22_ac72df1520_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = None
                try:
                    value_8 = local_t2p_l22_ac72df1520_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l23_70c7383ef8_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(5).value = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335 = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_bdf325a335 = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24_80c640f929_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[7].get() if value_5._addressed & (1 << 7) else value_5._fields[7])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
                value_9 = local_t2p_l24_80c640f929_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l25_e68f9c066f_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l26_3953cfda15_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2(state, capture0, capture1)
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                if value_13 is None:
                    raise PortableFault(1, None)
                value_25 = value_13.invoke(value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b = False
def fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, local_t2p_l27_bbe1d21ecf_0):
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b"
    global _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b = True
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l27_bbe1d21ecf_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[7].get() if value_3._addressed & (1 << 7) else value_3._fields[7])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26), (state, ))
                        value_7 = _roots.keep(value_6())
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
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l27_bbe1d21ecf_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(7).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l27_bbe1d21ecf_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                local_t2p_l28_fa5f01525c_15 = value_15
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l27_bbe1d21ecf_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = fn_t2p_rt_electron_power_ts_absent_930____72f0b4972c(state)
                _stmt_stack[-1].append(value_22)
                if value_17 is not None:
                    raise value_17
                value_18._cell(5).value = value_22
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = None
                try:
                    value_25 = local_t2p_l27_bbe1d21ecf_0.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_28)
                if value_23 is not None:
                    raise value_23
                value_24._cell(4).value = value_28
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l28_fa5f01525c_15
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                def value_31(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc(state, capture0)
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc), (state, capture0,))
                value_34 = _roots.keep(value_31(value_30))
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_power_ts_jsElectronPower_73259afd4d(state, local_t2p_l29_4c5d1997b2_0) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_jsElectronPower_73259afd4d"
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l29_4c5d1997b2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_power_ts_jsElectronPower_a8ba5bcf6b(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l30_f4b3324412_4 = value_4
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l30_f4b3324412_4
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4(state):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_9_59d89c4dc4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state)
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

def fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_9_d16310424b"
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = fn_t2p_rt_electron_power_ts_missing_823____8e0419817c(state)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_dddde5384c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811(state, local_t2p_l33_2273933e52_0):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811"
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l33_2273933e52_0.get()
                        value_3 = _Cell(value_2)
                        value_4 = _Vector([value_3], 1)
                        local_t2p_l34_ff37ecc8ca_4 = _roots.bind(_Cell(value_4))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_6 = _roots.keep(local_t2p_l34_ff37ecc8ca_4)
                    value_7 = value_6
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

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99, unit_4d89f1d7a209, unit_9255054cf04b, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99 = True
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = None
                try:
                    value_10 = local_t2p_l35_b2aa569bbd_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                value_13 = local_t2p_l35_b2aa569bbd_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[5].get() if value_14._addressed & (1 << 5) else value_14._fields[5])
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.invoke()
                _stmt_stack[-1].append(value_18)
                if value_8 is not None:
                    raise value_8
                value_9._cell(4).value = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l35_b2aa569bbd_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[4].get() if value_20._addressed & (1 << 4) else value_20._fields[4])
                local_t2p_l39_f5e4bdac94_21 = value_21
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_21)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l36_817f2a98e4_1.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("emit")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l40_8779ef86a9_26 = value_26
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l40_8779ef86a9_26
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("bind")
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l36_817f2a98e4_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811(state, capture0)
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        return value_33(value_36)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_d9e984d811), (state, capture0,))
                value_37 = _roots.keep(value_33(value_32))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("this.emit.bind")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_29, value_30, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l41_2e65edf862_40 = value_40
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l39_f5e4bdac94_21
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("emit")
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l41_2e65edf862_40
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSet_44537____5341e71e6f(state, value_43, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6, unit_51fda80c043a, unit_a1d34a11e5f0, unit_d577c6c56bab
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_8 as unit_a1d34a11e5f0
        from pcc_electron.runtime.units.runtime_source import electron_power_metadata_a9df6de2f1 as unit_d577c6c56bab
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_1_1a7d04b4c6 = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("newListener")
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_d577c6c56bab.fn_t2p_rt_electron_power_metadata_ts_jsPowe_a3622ed0e5(state)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("powerBootstrap")
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l42_cf6373f4d7_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l43_afdf41e8b9_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_14 = capture0.get()
                                value_15 = _Cell(value_14)
                                value_16 = capture1.get()
                                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                                value_18 = _Cell(value_17)
                                return value_13(value_15, value_18)
                            return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_1_cc269d1d99), (state, capture0, capture1,))
                        value_19 = _roots.keep(value_13(value_10, value_12))
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a1d34a11e5f0.fn_t2p_rt_node24_events_ts_jsEmitterCallabl_443f258845(state, value_7, value_8, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _roots.keep(_Vector([value_5, value_22], 2))
                        local_t2p_l44_98e87f3811_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l44_98e87f3811_23)
                    value_26 = value_25
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_2_ad499974f2 = True
    with state._heap.frame(state, (local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Class constructor PowerMonitor cannot be invoked without 'new'")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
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

def fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58(state, local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_2_1f5ec21b58"
    with state._heap.frame(state, (local_t2p_l47_e24738c294_0, local_t2p_l48_6e13c3f6c3_1, local_t2p_l49_dfa465f779_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l47_e24738c294_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l48_6e13c3f6c3_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_electron_power_ts_construct_1191__94d5d3c047(state, value_5, value_7)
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

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac(state, local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_63332338ac = True
    with state._heap.frame(state, (local_t2p_l50_a93244f920_0, local_t2p_l51_495981ac44_1, local_t2p_l52_4223434bf1_2, local_t2p_l53_5fc9cb59f5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l50_a93244f920_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = _Vector([], 0)
                        local_t2p_l54_0591951947_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l54_0591951947_8)
                    value_11 = value_10
                local_t2p_l55_88de113ff7_11 = value_11
                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l51_495981ac44_1.get()
                value_14 = value_13 == "getSystemIdleState"
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l55_88de113ff7_11
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l53_5fc9cb59f5_3.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = len(value_18.cells)
                        value_20 = int(value_19) & ((1 << 64) - 1)
                        value_21 = float(value_20)
                        value_22 = value_21 > 0.0
                        if value_22:
                            value_24 = local_t2p_l53_5fc9cb59f5_3.get()
                            _stmt_stack[-1].append(value_24)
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
                            _stmt_stack[-1].append(value_28)
                            value_23 = value_28
                        else:
                            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_29)
                            value_23 = value_29
                        value_30 = value_16.capacity
                        try:
                            value_16.cells.append(_Cell(value_23))
                            value_31 = len(value_16.cells)
                            value_16.capacity = value_30 if value_31 <= value_30 else max(value_31, max(1, value_30 * 2))
                            if value_16.capacity != value_30:
                                value_16.owner = object()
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
                value_32 = local_t2p_l50_a93244f920_0.get()
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[5].get() if value_33._addressed & (1 << 5) else value_33._fields[5])
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[1].get() if value_35._addressed & (1 << 1) else value_35._fields[1])
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l51_495981ac44_1.get()
                value_38 = local_t2p_l55_88de113ff7_11
                if value_36 is None:
                    raise PortableFault(1, None)
                value_39 = value_36.invoke(value_37, value_38)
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

def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4(state):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l56_3eec12e389_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l56_3eec12e389_1)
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

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_3_b3df1925d0 = True
    with state._heap.frame(state, (local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l57_b6d032597d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = fn_t2p_rt_electron_power_ts_ensure_1074____df0bca841f(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l58_6c79e4146d_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("isOnBatteryPower")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4(state)
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_3_10f2af8fd4), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("this.isOnBatteryPower")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_8, value_9, value_12, value_13)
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

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a, unit_51fda80c043a
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_800b0f694a = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l60_9f8a8b22eb_0.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("onBatteryPower")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l61_2f58a2b6a6_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _roots.keep(_Vector([value_4, value_7, value_9], 3))
                        local_t2p_l62_b3013a9588_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l62_b3013a9588_10)
                    value_13 = value_12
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

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb(state, local_t2p_l63_db453540ac_0):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l63_db453540ac_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l63_db453540ac_0, _leaf_result))

_linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2 = False
def fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1):
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2"
    global _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_power_ts_t2p_static_fn_4_c08e883ca2 = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("emit")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l65_f9c133897b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb(state, capture0)
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _Cell(value_9)
                        return value_8(value_10)
                    return _Function(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb, invoke, clone, state._function_code(fn_t2p_rt_electron_power_ts_t2p_static_fn_5_08085cf5fb), (state, capture0,))
                value_11 = _roots.keep(value_8(value_7))
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("native.emit")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_4, value_5, value_12, value_13)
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26(state) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_e4e5da8a26"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc(state, local_t2p_l66_5e235f308e_0) -> None:
    "Generated function: fn_t2p_rt_electron_power_ts_t2p_static_fn_5_47402c8cdc"
    with state._heap.frame(state, (local_t2p_l66_5e235f308e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l66_5e235f308e_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
