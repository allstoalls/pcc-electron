# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_session_ts_JsSessionInst_5a9a6969a2(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f73657373696f6e5f7473_s4a7353657373696f6e496e7374616e63655f31313134"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_partition_2df962d37e(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_protocol_2ea88c7a30(self):
        return self._cell(2)

    @property
    def _slot_cookies_2f0030c535(self):
        return self._cell(3)

    @property
    def _slot_webRequest_6f84cb652b(self):
        return self._cell(4)

    @property
    def _slot_permissions_4fe3cdd404(self):
        return self._cell(5)

    @property
    def _slot_persistent_75b07bb3ff(self):
        return self._cell(6)

class Type_t2p_rt_electron_session_ts_JsSessionHost_9b72147fc5(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f73657373696f6e5f7473_s4a7353657373696f6e486f73745f31333233"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_open_2348f99874(self):
        return self._cell(0)

    @property
    def _slot_created_406effb1e9(self):
        return self._cell(1)

    @property
    def _slot_storagePath_9140766420(self):
        return self._cell(2)

class Type_t2p_rt_electron_session_ts_JsElectronSes_48cdbf5ea5(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f73657373696f6e5f7473_s4a73456c656374726f6e53657373696f6e5f31353139"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(1)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(2)

    @property
    def _slot_protocol_2ea88c7a30(self):
        return self._cell(3)

    @property
    def _slot_cookies_2f0030c535(self):
        return self._cell(4)

    @property
    def _slot_web_4b5e57f6eb(self):
        return self._cell(5)

    @property
    def _slot_sessions_1225ae6c1a(self):
        return self._cell(6)

    @property
    def _slot_opening_2b3fdf05c4(self):
        return self._cell(7)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(8)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(9)

_linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee = False
def fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, local_t2p_l0_f2d30b3280_0) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee"
    global _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[9].get() if value_3._addressed & (1 << 9) else value_3._fields[9])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Electron session owner retired")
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

def fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe(state):
    "Generated function: fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe"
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
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906(state, _Cell(argument0))
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_session_ts_JsSessionHost_9b72147fc5(value_2, value_4, value_6))
                        local_t2p_l1_135d58562b_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l1_135d58562b_7)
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

_linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f = False
def fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1):
    "Generated function: fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f"
    global _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f = True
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
                value_5 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l4_683efe3e44_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l4_683efe3e44_5
                            value_8 = local_t2p_l2_2f5406a576_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_7 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_17 = local_t2p_l2_2f5406a576_0.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l4_683efe3e44_5
                                    value_22 = value_21
                                    if math.isnan(value_22):
                                        value_22 = 0
                                    elif math.isinf(value_22):
                                        value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                    else:
                                        value_22 = int(value_22)
                                    value_23 = int(value_22) & ((1 << 64) - 1)
                                    if value_23 < 0 or value_23 >= len(value_20.cells):
                                        raise PortableFault(1, None)
                                    value_24 = value_20.cells[value_23].get()
                                    local_t2p_l5_b0cb50bf84_24 = _roots.bind(_Cell(value_24))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l5_b0cb50bf84_24.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l3_4724bf89c3_1.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_29, value_31)
                                    if value_32:
                                        def value_33():
                                            nonlocal local_t2p_l4_683efe3e44_5
                                            with _roots.heap.statement_context:
                                                value_34 = local_t2p_l5_b0cb50bf84_24.get()
                                                _stmt_stack[-1].append(value_34)
                                                _roots.operands[0].append(value_34)
                                                return (value_34,)
                                        _forwarded = value_33()
                                        if _forwarded is not None:
                                            return _forwarded[0]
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
                                value_35 = local_t2p_l4_683efe3e44_5
                                value_36 = value_35 + 1.0
                                local_t2p_l4_683efe3e44_5 = value_36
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
                value_37 = _Cell("Illegal invocation: Function must be called on an object of type Session")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_37)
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
            try:
                value_39 = local_t2p_l2_2f5406a576_0.get()
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                value_41 = (value_40._fields[6].get() if value_40._addressed & (1 << 6) else value_40._fields[6])
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = 0.0
                if math.isnan(value_43):
                    value_43 = 0
                elif math.isinf(value_43):
                    value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                else:
                    value_43 = int(value_43)
                value_44 = int(value_43) & ((1 << 64) - 1)
                if value_44 < 0 or value_44 >= len(value_42.cells):
                    raise PortableFault(1, None)
                value_45 = value_42.cells[value_44].get()
                _roots.operands[0].append(value_45)
                return value_45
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

def fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, local_t2p_l6_67104717c4_0) -> bool:
    "Generated function: fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146"
    with state._heap.frame(state, (local_t2p_l6_67104717c4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6_67104717c4_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l7_cf2c831fd4_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l7_cf2c831fd4_5)
                    value_8 = value_7
                local_t2p_l8_73d7c64049_8 = value_8
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l6_67104717c4_0.get()
                value_11 = value_10 == ""
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l8_73d7c64049_8
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = len(value_14.cells)
                    value_16 = int(value_15) & ((1 << 64) - 1)
                    value_17 = float(value_16)
                    value_18 = value_17 >= 8.0
                    value_19 = value_18
                    if value_18:
                        value_20 = local_t2p_l8_73d7c64049_8
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = 0.0
                        if math.isnan(value_22):
                            value_22 = 0
                        elif math.isinf(value_22):
                            value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                        else:
                            value_22 = int(value_22)
                        value_23 = int(value_22) & ((1 << 64) - 1)
                        value_24 = 8.0
                        if math.isnan(value_24):
                            value_24 = 0
                        elif math.isinf(value_24):
                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                        else:
                            value_24 = int(value_24)
                        value_25 = int(value_24) & ((1 << 64) - 1)
                        if value_23 < 0 or value_25 < value_23 or value_25 > len(value_21.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_26 = _roots.keep(bytearray())
                        for value_27 in range(value_23, value_25):
                            value_28 = _roots.keep(value_21.cells[value_27].get())
                            if not (0 <= value_28 <= 65535) or int(value_28) != value_28:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_29 = int(value_28)
                            value_26.append(value_29 & 255)
                            value_26.append(value_29 >> 8)
                        try:
                            value_30 = value_26.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_31 = value_30 == "persist:"
                        value_19 = value_31
                    value_12 = value_19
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

_linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25 = False
def fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1):
    "Generated function: fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25"
    global _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25, unit_08769edcdd54, unit_14928ca5c28c, unit_232313f05355, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_a4433a583004, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d31aac0c3202, unit_d79bc5f7d0bd, unit_e171ccd9393d, unit_ee938cab54f7
    if not _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import electron_protocol_3bee5fda53 as unit_d31aac0c3202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_dictionary_271ec638df as unit_e171ccd9393d
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25 = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10_bfb1783f2d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_7, value_8)
                local_t2p_l11_3de17e38ad_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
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
                local_t2p_l12_ce5cecb714_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l12_ce5cecb714_18
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("Session can only be received when app is ready")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        raise _Return(value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l10_bfb1783f2d_1.get()
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = len(value_28.cells)
                value_30 = int(value_29) & ((1 << 64) - 1)
                value_31 = float(value_30)
                value_32 = value_31 > 1.0
                if value_32:
                    value_34 = local_t2p_l10_bfb1783f2d_1.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = 1.0
                    if math.isnan(value_36):
                        value_36 = 0
                    elif math.isinf(value_36):
                        value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                    else:
                        value_36 = int(value_36)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    if value_37 < 0 or value_37 >= len(value_35.cells):
                        raise PortableFault(1, None)
                    value_38 = value_35.cells[value_37].get()
                    _stmt_stack[-1].append(value_38)
                    value_33 = value_38
                else:
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_39)
                    value_33 = value_39
                value_40 = _Cell(value_33)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_e171ccd9393d.fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55(state, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l13_7c5e0b83ce_41 = value_41
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l11_3de17e38ad_9
                value_47 = value_46 == "persist:"
                if value_47:
                    value_48 = ""
                else:
                    value_49 = local_t2p_l11_3de17e38ad_9
                    value_48 = value_49
                local_t2p_l14_1e0578a88a_49 = value_48
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l15_c11a0aeb31_50 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_52 = local_t2p_l15_c11a0aeb31_50
                            value_53 = local_t2p_l9_48b1474cb7_0.get()
                            if value_53 is None:
                                raise PortableFault(1, None)
                            value_54 = value_53.get()
                            value_55 = (value_54._fields[6].get() if value_54._addressed & (1 << 6) else value_54._fields[6])
                            if value_55 is None:
                                raise PortableFault(1, None)
                            value_56 = value_55.get()
                            value_57 = len(value_56.cells)
                            value_58 = int(value_57) & ((1 << 64) - 1)
                            value_59 = float(value_58)
                            value_60 = value_52 < value_59
                            value_61 = value_60
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_61:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_62 = local_t2p_l9_48b1474cb7_0.get()
                                _stmt_stack[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = (value_63._fields[6].get() if value_63._addressed & (1 << 6) else value_63._fields[6])
                                _stmt_stack[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l15_c11a0aeb31_50
                                value_67 = value_66
                                if math.isnan(value_67):
                                    value_67 = 0
                                elif math.isinf(value_67):
                                    value_67 = ((1 << 64) - 1) if value_67 > 0 else 0
                                else:
                                    value_67 = int(value_67)
                                value_68 = int(value_67) & ((1 << 64) - 1)
                                if value_68 < 0 or value_68 >= len(value_65.cells):
                                    raise PortableFault(1, None)
                                value_69 = value_65.cells[value_68].get()
                                _stmt_stack[-1].append(value_69)
                                if value_69 is None:
                                    raise PortableFault(1, None)
                                value_70 = value_69.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                value_72 = local_t2p_l14_1e0578a88a_49
                                value_73 = value_71 == value_72
                                if value_73:
                                    with _roots.heap.statement_context:
                                        value_74 = local_t2p_l9_48b1474cb7_0.get()
                                        _stmt_stack[-1].append(value_74)
                                        if value_74 is None:
                                            raise PortableFault(1, None)
                                        value_75 = value_74.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = (value_75._fields[6].get() if value_75._addressed & (1 << 6) else value_75._fields[6])
                                        _stmt_stack[-1].append(value_76)
                                        if value_76 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_76.get()
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = local_t2p_l15_c11a0aeb31_50
                                        value_79 = value_78
                                        if math.isnan(value_79):
                                            value_79 = 0
                                        elif math.isinf(value_79):
                                            value_79 = ((1 << 64) - 1) if value_79 > 0 else 0
                                        else:
                                            value_79 = int(value_79)
                                        value_80 = int(value_79) & ((1 << 64) - 1)
                                        if value_80 < 0 or value_80 >= len(value_77.cells):
                                            raise PortableFault(1, None)
                                        value_81 = value_77.cells[value_80].get()
                                        _stmt_stack[-1].append(value_81)
                                        if value_81 is None:
                                            raise PortableFault(1, None)
                                        value_82 = value_81.get()
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = (value_82._fields[1].get() if value_82._addressed & (1 << 1) else value_82._fields[1])
                                        _stmt_stack[-1].append(value_83)
                                        raise _Return(value_83)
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
                                value_84 = local_t2p_l15_c11a0aeb31_50
                                value_85 = value_84 + 1.0
                                local_t2p_l15_c11a0aeb31_50 = value_85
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
                try:
                    local_t2p_l16_0ee134e0ea_85 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_87 = local_t2p_l16_0ee134e0ea_85
                            value_88 = local_t2p_l9_48b1474cb7_0.get()
                            if value_88 is None:
                                raise PortableFault(1, None)
                            value_89 = value_88.get()
                            value_90 = (value_89._fields[7].get() if value_89._addressed & (1 << 7) else value_89._fields[7])
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_92 = len(value_91.cells)
                            value_93 = int(value_92) & ((1 << 64) - 1)
                            value_94 = float(value_93)
                            value_95 = value_87 < value_94
                            value_96 = value_95
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_96:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l9_48b1474cb7_0.get()
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = (value_98._fields[7].get() if value_98._addressed & (1 << 7) else value_98._fields[7])
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l16_0ee134e0ea_85
                                value_102 = value_101
                                if math.isnan(value_102):
                                    value_102 = 0
                                elif math.isinf(value_102):
                                    value_102 = ((1 << 64) - 1) if value_102 > 0 else 0
                                else:
                                    value_102 = int(value_102)
                                value_103 = int(value_102) & ((1 << 64) - 1)
                                if value_103 < 0 or value_103 >= len(value_100.cells):
                                    raise PortableFault(1, None)
                                value_104 = value_100.cells[value_103].get()
                                value_105 = local_t2p_l14_1e0578a88a_49
                                value_106 = value_104 == value_105
                                if value_106:
                                    with _roots.heap.statement_context:
                                        value_107 = _Cell("t2p: session storage reentered before creation")
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_107)
                                        _stmt_stack[-1].append(value_108)
                                        raise _Return(value_108)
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
                                value_109 = local_t2p_l16_0ee134e0ea_85
                                value_110 = value_109 + 1.0
                                local_t2p_l16_0ee134e0ea_85 = value_110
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
                value_111 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_111)
                if value_111 is None:
                    raise PortableFault(1, None)
                value_112 = value_111.get()
                _stmt_stack[-1].append(value_112)
                value_113 = (value_112._fields[7].get() if value_112._addressed & (1 << 7) else value_112._fields[7])
                _stmt_stack[-1].append(value_113)
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l14_1e0578a88a_49
                value_116 = value_114.capacity
                try:
                    value_114.cells.append(_Cell(value_115))
                    value_117 = len(value_114.cells)
                    value_114.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                    if value_114.capacity != value_116:
                        value_114.owner = object()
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
                value_118 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_120 = local_t2p_l9_48b1474cb7_0.get()
                            _stmt_stack[-1].append(value_120)
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = (value_121._fields[8].get() if value_121._addressed & (1 << 8) else value_121._fields[8])
                            _stmt_stack[-1].append(value_122)
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122.get()
                            _stmt_stack[-1].append(value_123)
                            value_124 = (value_123._fields[0].get() if value_123._addressed & (1 << 0) else value_123._fields[0])
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l14_1e0578a88a_49
                            value_126 = local_t2p_l13_7c5e0b83ce_41
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_127 = value_124.invoke(value_125, value_126)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_119:
                        raise
                except BaseException as value_119:
                    value_118 = value_119
                if not isinstance(value_118, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_118):
                            _stmt_stack.append([])
                            try:
                                value_128 = local_t2p_l9_48b1474cb7_0.get()
                                _stmt_stack[-1].append(value_128)
                                if value_128 is None:
                                    raise PortableFault(1, None)
                                value_129 = value_128.get()
                                _stmt_stack[-1].append(value_129)
                                value_130 = (value_129._fields[7].get() if value_129._addressed & (1 << 7) else value_129._fields[7])
                                _stmt_stack[-1].append(value_130)
                                if value_130 is None:
                                    raise PortableFault(1, None)
                                value_131 = value_130.get()
                                _stmt_stack[-1].append(value_131)
                                value_132 = len(value_131.cells)
                                value_133 = int(value_132) & ((1 << 64) - 1)
                                value_134 = value_133 > 0
                                if value_134:
                                    _stmt_stack.append([])
                                    try:
                                        value_135 = local_t2p_l9_48b1474cb7_0.get()
                                        _stmt_stack[-1].append(value_135)
                                        if value_135 is None:
                                            raise PortableFault(1, None)
                                        value_136 = value_135.get()
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = (value_136._fields[7].get() if value_136._addressed & (1 << 7) else value_136._fields[7])
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = local_t2p_l9_48b1474cb7_0.get()
                                        _stmt_stack[-1].append(value_138)
                                        if value_138 is None:
                                            raise PortableFault(1, None)
                                        value_139 = value_138.get()
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = (value_139._fields[7].get() if value_139._addressed & (1 << 7) else value_139._fields[7])
                                        _stmt_stack[-1].append(value_140)
                                        if value_140 is None:
                                            raise PortableFault(1, None)
                                        value_141 = value_140.get()
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = len(value_141.cells)
                                        value_143 = int(value_142) & ((1 << 64) - 1)
                                        value_144 = value_143 - 1
                                        value_145 = int(value_144) & ((1 << 64) - 1)
                                        if value_137 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_137.get()
                                        _stmt_stack[-1].append(value_146)
                                        if value_145 < 0 or value_145 > len(value_146.cells):
                                            raise PortableFault(1, None)
                                        for value_147 in value_146.cells[value_145:]:
                                            value_147.clear()
                                        del value_146.cells[value_145:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_119:
                        value_118 = value_119
                if value_118 is not None:
                    raise value_118
            except (_Return, _Thrown) as _stmt_error:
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
                value_148 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_149)
            except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_151)
                if value_151 is None:
                    raise PortableFault(1, None)
                value_152 = value_151.get()
                _stmt_stack[-1].append(value_152)
                value_153 = (value_152._fields[1].get() if value_152._addressed & (1 << 1) else value_152._fields[1])
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_154, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_158)
                _stmt_stack[-1].append(value_159)
                local_t2p_l17_abcbcd630c_159 = value_159
                _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_159)
            except (_Return, _Thrown) as _stmt_error:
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
                value_161 = local_t2p_l17_abcbcd630c_159
                value_162 = value_161.tag
                value_163 = value_162 == 7
                if value_163:
                    try:
                        value_164 = None
                        try:
                            value_166 = local_t2p_l17_abcbcd630c_159
                            if value_166.tag != 7:
                                raise PortableFault(1, None)
                            value_167 = value_166._read(0)
                            if value_167 is None:
                                raise PortableFault(1, None)
                            value_168 = value_167.get()
                            value_165 = value_168
                        except PortableFault as value_169:
                            value_164 = value_169
                            value_165 = None
                        if value_164 is not None:
                            raise value_164
                        value_165._cell(9).value = True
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
                value_170 = local_t2p_l17_abcbcd630c_159
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("Session.instance")
                _stmt_stack[-1].append(value_172)
                def value_173():
                    def invoke(argument0):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45(state, _Cell(argument0))
                    def clone():
                        return value_173()
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45), (state, ))
                value_174 = _roots.keep(value_173())
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_171, value_172, value_175)
            except (_Return, _Thrown) as _stmt_error:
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
                value_177 = local_t2p_l17_abcbcd630c_159
                value_178 = value_177.tag
                value_179 = value_178 == 7
                if value_179:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l18_8601e4b9fd_179 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_181 = local_t2p_l18_8601e4b9fd_179
                                    value_182 = local_t2p_l17_abcbcd630c_159
                                    if value_182.tag != 7:
                                        raise PortableFault(1, None)
                                    value_183 = value_182._read(0)
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    value_185 = (value_184._fields[3].get() if value_184._addressed & (1 << 3) else value_184._fields[3])
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_186 = value_185.get()
                                    value_187 = len(value_186.cells)
                                    value_188 = int(value_187) & ((1 << 64) - 1)
                                    value_189 = float(value_188)
                                    value_190 = value_181 < value_189
                                    value_191 = value_190
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_191:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_192 = local_t2p_l17_abcbcd630c_159
                                            if value_192.tag != 7:
                                                raise PortableFault(1, None)
                                            value_193 = value_192._read(0)
                                            if value_193 is None:
                                                raise PortableFault(1, None)
                                            value_194 = value_193.get()
                                            value_195 = (value_194._fields[3].get() if value_194._addressed & (1 << 3) else value_194._fields[3])
                                            if value_195 is None:
                                                raise PortableFault(1, None)
                                            value_196 = value_195.get()
                                            value_197 = local_t2p_l18_8601e4b9fd_179
                                            value_198 = value_197
                                            if math.isnan(value_198):
                                                value_198 = 0
                                            elif math.isinf(value_198):
                                                value_198 = ((1 << 64) - 1) if value_198 > 0 else 0
                                            else:
                                                value_198 = int(value_198)
                                            value_199 = int(value_198) & ((1 << 64) - 1)
                                            if value_199 < 0 or value_199 >= len(value_196.cells):
                                                raise PortableFault(1, None)
                                            value_200 = value_196.cells[value_199].get()
                                            local_t2p_l19_4c1a73dcb3_200 = _roots.bind(_Cell(value_200))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_202 = local_t2p_l19_4c1a73dcb3_200.get()
                                            if value_202 is None:
                                                raise PortableFault(1, None)
                                            value_203 = value_202.get()
                                            value_204 = (value_203._fields[0].get() if value_203._addressed & (1 << 0) else value_203._fields[0])
                                            local_t2p_l20_414de710bd_204 = value_204
                                            _roots.scopes[-1].append(local_t2p_l20_414de710bd_204)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_206 = local_t2p_l20_414de710bd_204
                                            value_207 = value_206.tag
                                            value_208 = value_207 == 4
                                            value_209 = value_208
                                            if value_208:
                                                value_210 = local_t2p_l20_414de710bd_204
                                                if value_210.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_211 = value_210._read(0)
                                                value_212 = value_211 == "_events"
                                                value_209 = value_212
                                            if value_209:
                                                def value_213():
                                                    nonlocal local_t2p_l11_3de17e38ad_9, local_t2p_l12_ce5cecb714_18, local_t2p_l14_1e0578a88a_49, local_t2p_l18_8601e4b9fd_179
                                                    try:
                                                        value_214 = None
                                                        try:
                                                            value_216 = local_t2p_l19_4c1a73dcb3_200.get()
                                                            if value_216 is None:
                                                                raise PortableFault(1, None)
                                                            value_217 = value_216.get()
                                                            value_215 = value_217
                                                        except PortableFault as value_218:
                                                            value_214 = value_218
                                                            value_215 = None
                                                        if value_214 is not None:
                                                            raise value_214
                                                        value_215._cell(8).value = "Session builtin IPC listeners require their source implementation"
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_213()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_219 = local_t2p_l18_8601e4b9fd_179
                                        value_220 = value_219 + 1.0
                                        local_t2p_l18_8601e4b9fd_179 = value_220
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_221 = local_t2p_l14_1e0578a88a_49
                        value_222 = local_t2p_l17_abcbcd630c_159
                        value_223 = local_t2p_l14_1e0578a88a_49
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, value_224)
                        value_226 = local_t2p_l14_1e0578a88a_49
                        value_227 = value_226 == ""
                        if value_227:
                            value_229 = local_t2p_l9_48b1474cb7_0.get()
                            _stmt_stack[-1].append(value_229)
                            if value_229 is None:
                                raise PortableFault(1, None)
                            value_230 = value_229.get()
                            _stmt_stack[-1].append(value_230)
                            value_231 = (value_230._fields[3].get() if value_230._addressed & (1 << 3) else value_230._fields[3])
                            _stmt_stack[-1].append(value_231)
                            if value_231 is None:
                                raise PortableFault(1, None)
                            value_232 = value_231.get()
                            _stmt_stack[-1].append(value_232)
                            value_233 = (value_232._fields[1].get() if value_232._addressed & (1 << 1) else value_232._fields[1])
                            _stmt_stack[-1].append(value_233)
                            value_228 = value_233
                        else:
                            value_234 = local_t2p_l9_48b1474cb7_0.get()
                            _stmt_stack[-1].append(value_234)
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            _stmt_stack[-1].append(value_235)
                            value_236 = (value_235._fields[3].get() if value_235._addressed & (1 << 3) else value_235._fields[3])
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d(state, value_237)
                            _stmt_stack[-1].append(value_238)
                            value_228 = value_238
                        value_239 = local_t2p_l9_48b1474cb7_0.get()
                        _stmt_stack[-1].append(value_239)
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239.get()
                        _stmt_stack[-1].append(value_240)
                        value_241 = (value_240._fields[4].get() if value_240._addressed & (1 << 4) else value_240._fields[4])
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_319b69b857(state, value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = local_t2p_l9_48b1474cb7_0.get()
                        _stmt_stack[-1].append(value_244)
                        if value_244 is None:
                            raise PortableFault(1, None)
                        value_245 = value_244.get()
                        _stmt_stack[-1].append(value_245)
                        value_246 = (value_245._fields[5].get() if value_245._addressed & (1 << 5) else value_245._fields[5])
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_2955c02bd5(state, value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = local_t2p_l9_48b1474cb7_0.get()
                        _stmt_stack[-1].append(value_249)
                        if value_249 is None:
                            raise PortableFault(1, None)
                        value_250 = value_249.get()
                        _stmt_stack[-1].append(value_250)
                        value_251 = (value_250._fields[2].get() if value_250._addressed & (1 << 2) else value_250._fields[2])
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569(state, value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _roots.keep(Type_t2p_rt_electron_session_ts_JsSessionInst_5a9a6969a2(value_221, value_222, value_228, value_243, value_248, value_253, value_225))
                        local_t2p_l21_5df930dc86_254 = _roots.bind(_Cell(value_254))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_256 = _roots.keep(local_t2p_l21_5df930dc86_254)
                    value_257 = value_256
                local_t2p_l22_ac72df1520_257 = value_257
                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_257)
            except (_Return, _Thrown) as _stmt_error:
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
                value_259 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_259)
                if value_259 is None:
                    raise PortableFault(1, None)
                value_260 = value_259.get()
                _stmt_stack[-1].append(value_260)
                value_261 = (value_260._fields[6].get() if value_260._addressed & (1 << 6) else value_260._fields[6])
                _stmt_stack[-1].append(value_261)
                if value_261 is None:
                    raise PortableFault(1, None)
                value_262 = value_261.get()
                _stmt_stack[-1].append(value_262)
                value_263 = local_t2p_l22_ac72df1520_257
                value_264 = value_262.capacity
                try:
                    value_262.cells.append(_Cell(value_263))
                    value_265 = len(value_262.cells)
                    value_262.capacity = value_264 if value_265 <= value_264 else max(value_265, max(1, value_264 * 2))
                    if value_262.capacity != value_264:
                        value_262.owner = object()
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
                value_266 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_266)
                if value_266 is None:
                    raise PortableFault(1, None)
                value_267 = value_266.get()
                _stmt_stack[-1].append(value_267)
                value_268 = (value_267._fields[8].get() if value_267._addressed & (1 << 8) else value_267._fields[8])
                _stmt_stack[-1].append(value_268)
                if value_268 is None:
                    raise PortableFault(1, None)
                value_269 = value_268.get()
                _stmt_stack[-1].append(value_269)
                value_270 = (value_269._fields[1].get() if value_269._addressed & (1 << 1) else value_269._fields[1])
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l22_ac72df1520_257
                value_272 = local_t2p_l13_7c5e0b83ce_41
                if value_270 is None:
                    raise PortableFault(1, None)
                value_273 = value_270.invoke(value_271, value_272)
            except (_Return, _Thrown) as _stmt_error:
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
                value_274 = local_t2p_l9_48b1474cb7_0.get()
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_275)
            except (_Return, _Thrown) as _stmt_error:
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
                value_277 = local_t2p_l17_abcbcd630c_159
                raise _Return(value_277)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d = False
def fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3):
    "Generated function: fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d"
    global _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d, unit_6ec0dbd18efc, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_ee938cab54f7
    if not _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24_80c640f929_1.get()
                value_6 = value_5 == "setPermissionCheckHandler"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l24_80c640f929_1.get()
                    value_9 = value_8 == "setPermissionRequestHandler"
                    value_7 = value_9
                if value_7:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l26_3953cfda15_3.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(0.0)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l27_bbe1d21ecf_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_13)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_15 = local_t2p_l23_70c7383ef8_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l25_e68f9c066f_2.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, value_16, value_18)
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l24_80c640f929_1.get()
                            value_24 = value_23 == "setPermissionCheckHandler"
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l27_bbe1d21ecf_13
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5(state, value_22, value_25, value_27)
                            _stmt_stack[-1].append(value_28)
                            _roots.operands[0].append(value_28)
                            return value_28
                        except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l25_e68f9c066f_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, value_30, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l28_fa5f01525c_33 = value_33
                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l24_80c640f929_1.get()
                value_36 = value_35 == "cookies.get"
                if value_36:
                    try:
                        value_37 = local_t2p_l28_fa5f01525c_33
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        value_39 = (value_38._fields[3].get() if value_38._addressed & (1 << 3) else value_38._fields[3])
                        if value_39 is None:
                            raise PortableFault(1, None)
                        value_40 = value_39.get()
                        value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                        _roots.operands[0].append(value_41)
                        return value_41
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
                value_42 = local_t2p_l24_80c640f929_1.get()
                value_43 = value_42 == "protocol.get"
                if value_43:
                    try:
                        value_44 = local_t2p_l28_fa5f01525c_33
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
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
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l24_80c640f929_1.get()
                value_48 = value_47 == "webRequest.get"
                if value_48:
                    try:
                        value_49 = local_t2p_l28_fa5f01525c_33
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        value_51 = (value_50._fields[4].get() if value_50._addressed & (1 << 4) else value_50._fields[4])
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                        _roots.operands[0].append(value_53)
                        return value_53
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
                value_54 = local_t2p_l24_80c640f929_1.get()
                value_55 = value_54 == "isPersistent"
                if value_55:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l28_fa5f01525c_33
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = (value_57._fields[6].get() if value_57._addressed & (1 << 6) else value_57._fields[6])
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l24_80c640f929_1.get()
                value_62 = value_61 == "storagePath.get"
                value_63 = value_62
                if not value_62:
                    value_64 = local_t2p_l24_80c640f929_1.get()
                    value_65 = value_64 == "getStoragePath"
                    value_63 = value_65
                if value_63:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l28_fa5f01525c_33
                        if value_66 is None:
                            raise PortableFault(1, None)
                        value_67 = value_66.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = (value_67._fields[6].get() if value_67._addressed & (1 << 6) else value_67._fields[6])
                        if value_68:
                            value_70 = local_t2p_l23_70c7383ef8_0.get()
                            _stmt_stack[-1].append(value_70)
                            if value_70 is None:
                                raise PortableFault(1, None)
                            value_71 = value_70.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = (value_71._fields[8].get() if value_71._addressed & (1 << 8) else value_71._fields[8])
                            _stmt_stack[-1].append(value_72)
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l28_fa5f01525c_33
                            if value_74 is None:
                                raise PortableFault(1, None)
                            value_76 = value_74.invoke(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_69 = value_76
                        else:
                            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                            _stmt_stack[-1].append(value_77)
                            value_69 = value_77
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l24_80c640f929_1.get()
                value_79 = "t2p: Electron Session." + value_78
                value_80 = value_79 + " needs its native operation"
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_81)
                _stmt_stack[-1].append(value_82)
                _roots.operands[0].append(value_82)
                return value_82
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731 = False
def fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3):
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731"
    global _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731, unit_08769edcdd54, unit_14928ca5c28c, unit_232313f05355, unit_3d0c4d3b503e, unit_6ec0dbd18efc, unit_a4433a583004, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731 = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l31_c45a39a612_2.get()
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
                local_t2p_l33_2273933e52_11 = value_11
                _roots.scopes[-1].append(local_t2p_l33_2273933e52_11)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l30_f4b3324412_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l33_2273933e52_11
                        value_16 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l34_ff37ecc8ca_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l34_ff37ecc8ca_17)
                            value_20 = value_19
                        with _roots.heap.scope_context:
                            try:
                                value_21 = _Vector([], 0)
                                local_t2p_l35_b2aa569bbd_21 = _roots.bind(_Cell(value_21))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = _roots.keep(local_t2p_l35_b2aa569bbd_21)
                            value_24 = value_23
                        value_25 = fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe(state)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l31_c45a39a612_2.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_b04f2d4bb6(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l29_4c5d1997b2_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l32_adacdc6612_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_2e34872ed7(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(Type_t2p_rt_electron_session_ts_JsElectronSes_48cdbf5ea5(value_16, value_15, value_13, value_14, value_30, value_35, value_20, value_24, value_25, True))
                        local_t2p_l36_817f2a98e4_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l36_817f2a98e4_36)
                    value_39 = value_38
                local_t2p_l37_91a9f6584d_39 = value_39
                _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = _Cell("Session.prototype.constructor")
                _stmt_stack[-1].append(value_41)
                def value_42():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_42()
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39), (state, ))
                value_43 = _roots.keep(value_42())
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_41, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l38_1ba6fabe56_45 = value_45
                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_45)
            except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l38_1ba6fabe56_45
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("prototype")
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l33_2273933e52_11
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(False)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_48, value_49, value_51, value_52, value_53, value_54)
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l33_2273933e52_11
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("Session.prototype")
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l37_91a9f6584d_39
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l38_1ba6fabe56_45
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                        value_68 = _Cell(value_67)
                        return value_63(value_65, value_68)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223), (state, capture0, capture1,))
                value_69 = _roots.keep(value_63(value_60, value_62))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_57, value_58, value_70)
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l37_91a9f6584d_39
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[0].get() if value_73._addressed & (1 << 0) else value_73._fields[0])
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("session")
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l37_91a9f6584d_39
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                def value_79(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577(state, capture0, _Cell(argument1))
                    def clone():
                        value_80 = capture0.get()
                        value_81 = _Cell(value_80)
                        return value_79(value_81)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577), (state, capture0,))
                value_82 = _roots.keep(value_79(value_78))
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_75, value_76, value_83)
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = None
                try:
                    value_87 = local_t2p_l30_f4b3324412_1.get()
                    _stmt_stack[-1].append(value_87)
                    if value_87 is None:
                        raise PortableFault(1, None)
                    value_88 = value_87.get()
                    _stmt_stack[-1].append(value_88)
                    value_86 = value_88
                except PortableFault as value_89:
                    value_85 = value_89
                    value_86 = None
                value_90 = local_t2p_l37_91a9f6584d_39
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                def value_92(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71(state, capture0)
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _Cell(value_93)
                        return value_92(value_94)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71), (state, capture0,))
                value_95 = _roots.keep(value_92(value_91))
                if value_85 is not None:
                    raise value_85
                value_86._cell(10).value = value_95
            except (_Return, _Thrown) as _stmt_error:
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
                value_96 = local_t2p_l37_91a9f6584d_39
                _roots.operands[0].append(value_96)
                return value_96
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

def fn_t2p_rt_electron_session_ts_jsElectronSes_bb34afe13f(state, local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_bb34afe13f"
    with state._heap.frame(state, (local_t2p_l39_f5e4bdac94_0, local_t2p_l40_8779ef86a9_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l39_f5e4bdac94_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_8 = local_t2p_l39_f5e4bdac94_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l40_8779ef86a9_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(8).value = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43"
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l42_cf6373f4d7_1.get()
                value_4 = local_t2p_l41_2e65edf862_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = len(value_5.cells)
                value_7 = int(value_6) & ((1 << 64) - 1)
                value_8 = float(value_7)
                value_9 = value_3 >= value_8
                if value_9:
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
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l41_2e65edf862_0.get()
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l42_cf6373f4d7_1.get()
                            value_15 = value_14
                            if math.isnan(value_15):
                                value_15 = 0
                            elif math.isinf(value_15):
                                value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                            else:
                                value_15 = int(value_15)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            if value_16 < 0 or value_16 >= len(value_13.cells):
                                raise PortableFault(1, None)
                            value_17 = value_13.cells[value_16].get()
                            _stmt_stack[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.invoke()
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_11:
                        raise
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l41_2e65edf862_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l42_cf6373f4d7_1.get()
                                value_22 = value_21 + 1.0
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43(state, value_20, value_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef = False
def fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef(state, local_t2p_l43_afdf41e8b9_0):
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef"
    global _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef, unit_08769edcdd54, unit_a4433a583004, unit_ee938cab54f7
    if not _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef = True
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l43_afdf41e8b9_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[9].get() if value_3._addressed & (1 << 9) else value_3._fields[9])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed), (state, ))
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
                    value_10 = local_t2p_l43_afdf41e8b9_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(9).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l44_98e87f3811_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l44_98e87f3811_13)
                    value_16 = value_15
                local_t2p_l45_43479e4ff3_16 = value_16
                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_16)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l46_1d7e83e9bb_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l46_1d7e83e9bb_17
                            value_20 = local_t2p_l43_afdf41e8b9_0.get()
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = len(value_23.cells)
                            value_25 = int(value_24) & ((1 << 64) - 1)
                            value_26 = float(value_25)
                            value_27 = value_19 < value_26
                            value_28 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_28:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l43_afdf41e8b9_0.get()
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    value_33 = local_t2p_l46_1d7e83e9bb_17
                                    value_34 = value_33
                                    if math.isnan(value_34):
                                        value_34 = 0
                                    elif math.isinf(value_34):
                                        value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                    else:
                                        value_34 = int(value_34)
                                    value_35 = int(value_34) & ((1 << 64) - 1)
                                    if value_35 < 0 or value_35 >= len(value_32.cells):
                                        raise PortableFault(1, None)
                                    value_36 = value_32.cells[value_35].get()
                                    local_t2p_l47_e24738c294_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l47_e24738c294_36)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l47_e24738c294_36
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsRetireS_67fc6a1d92(state, value_41)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_43 = local_t2p_l47_e24738c294_36
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_022cd06768(state, value_46)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_48 = local_t2p_l45_43479e4ff3_16
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l47_e24738c294_36
                                    if value_50 is None:
                                        raise PortableFault(1, None)
                                    value_51 = value_50.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_63b6b66022(state, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = value_49.capacity
                                    try:
                                        value_49.cells.append(_Cell(value_54))
                                        value_56 = len(value_49.cells)
                                        value_49.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                        if value_49.capacity != value_55:
                                            value_49.owner = object()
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
                                value_57 = local_t2p_l46_1d7e83e9bb_17
                                value_58 = value_57 + 1.0
                                local_t2p_l46_1d7e83e9bb_17 = value_58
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
                value_59 = None
                try:
                    value_61 = local_t2p_l43_afdf41e8b9_0.get()
                    _stmt_stack[-1].append(value_61)
                    if value_61 is None:
                        raise PortableFault(1, None)
                    value_62 = value_61.get()
                    _stmt_stack[-1].append(value_62)
                    value_60 = value_62
                except PortableFault as value_63:
                    value_59 = value_63
                    value_60 = None
                with _roots.heap.scope_context:
                    try:
                        value_64 = _Vector([], 0)
                        local_t2p_l48_6e13c3f6c3_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l48_6e13c3f6c3_64)
                    value_67 = value_66
                if value_59 is not None:
                    raise value_59
                value_60._cell(6).value = value_67
            except (_Return, _Thrown) as _stmt_error:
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
                value_68 = None
                try:
                    value_70 = local_t2p_l43_afdf41e8b9_0.get()
                    _stmt_stack[-1].append(value_70)
                    if value_70 is None:
                        raise PortableFault(1, None)
                    value_71 = value_70.get()
                    _stmt_stack[-1].append(value_71)
                    value_69 = value_71
                except PortableFault as value_72:
                    value_68 = value_72
                    value_69 = None
                value_73 = fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe(state)
                _stmt_stack[-1].append(value_73)
                if value_68 is not None:
                    raise value_68
                value_69._cell(8).value = value_73
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l45_43479e4ff3_16
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1(state, capture0)
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _Cell(value_77)
                        return value_76(value_78)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1), (state, capture0,))
                value_79 = _roots.keep(value_76(value_75))
                _roots.operands[0].append(value_79)
                return value_79
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l49_dfa465f779_0.get()
                value_4 = value_3 != ""
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l49_dfa465f779_0.get()
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, value_7)
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: a named persistent session requires its storage owner")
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

def fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092"
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906(state, local_t2p_l53_5fc9cb59f5_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906 = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: persistent session path requires its storage owner")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_2)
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45(state, local_t2p_l54_0591951947_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39 = True
    with state._heap.frame(state, (local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, local_t2p_l57_b6d032597d_2, local_t2p_l58_6c79e4146d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: Session construction needs its native template")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_5)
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

def fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce(state, local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4, local_t2p_l64_adcd6ff785_5):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce"
    with state._heap.frame(state, (local_t2p_l59_1390630493_0, local_t2p_l60_9f8a8b22eb_1, local_t2p_l61_2f58a2b6a6_2, local_t2p_l62_b3013a9588_3, local_t2p_l63_db453540ac_4, local_t2p_l64_adcd6ff785_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l59_1390630493_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l60_9f8a8b22eb_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l63_db453540ac_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l64_adcd6ff785_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d(state, value_8, value_10, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223 = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l67_c324e1f797_2.get()
                value_5 = value_4 == "constructor"
                if value_5:
                    try:
                        value_6 = local_t2p_l66_5e235f308e_1.get()
                        _roots.operands[0].append(value_6)
                        return value_6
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
                value_7 = local_t2p_l67_c324e1f797_2.get()
                value_8 = "Session.prototype." + value_7
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l65_f9c133897b_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l67_c324e1f797_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_9, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6, unit_51fda80c043a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6 = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, local_t2p_l73_0c46b7f83c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l68_7c1e8a52bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l69_b7c6e616fa_1.get()
                value_11 = value_10 == "defaultSession.get"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l68_7c1e8a52bd_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = _Cell("")
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _roots.keep(_Vector([value_16], 1))
                                local_t2p_l74_dfd2936577_17 = _roots.bind(_Cell(value_17))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l74_dfd2936577_17)
                            value_20 = value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25(state, value_13, value_21)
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
                value_23 = local_t2p_l69_b7c6e616fa_1.get()
                value_24 = value_23 == "fromPartition"
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l68_7c1e8a52bd_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l73_0c46b7f83c_5.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        _roots.operands[0].append(value_29)
                        return value_29
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l69_b7c6e616fa_1.get()
                value_31 = "t2p: Electron session." + value_30
                value_32 = value_31 + " requires its original storage mapping"
                value_33 = _Cell(value_32)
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577 = True
    with state._heap.frame(state, (local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l76_7abea40ec6_1.get()
                value_4 = "session." + value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l75_8904cfc5f1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l76_7abea40ec6_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_5, value_16)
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71(state, local_t2p_l77_93acd82ba8_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71 = True
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("defaultSession")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("protocol")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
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

def fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed(state) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_ff192c96ed"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1(state, local_t2p_l78_74f2c69a00_0) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1"
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l78_74f2c69a00_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43(state, value_3, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
