# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_session_ts_JsSessionInst_5a9a6969a2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637333635373337333639366636653566373437335f733461373335333635373337333639366636653439366537333734363136653633363535663331333133313334"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637333635373337333639366636653566373437335f73346137333533363537333733363936663665343836663733373435663331333333323333"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637333635373337333639366636653566373437335f733461373334353663363536333734373236663665353336353733373336393666366535663331333533313339"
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
def fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, local_t2p_l23429_6dec0ce2bf_0) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee"
    global _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee = True
    with state._heap.frame(state, (local_t2p_l23429_6dec0ce2bf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23429_6dec0ce2bf_0.get()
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
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_6)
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
                        local_t2p_l23430_eec320df8f_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l23430_eec320df8f_7)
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
def fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, local_t2p_l23431_b5cdcbe41d_0, local_t2p_l23432_a14e6fe456_1):
    "Generated function: fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f"
    global _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f = True
    with state._heap.frame(state, (local_t2p_l23431_b5cdcbe41d_0, local_t2p_l23432_a14e6fe456_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23431_b5cdcbe41d_0.get()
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
                    local_t2p_l23433_e0cb4d69b8_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l23433_e0cb4d69b8_5
                            value_8 = local_t2p_l23431_b5cdcbe41d_0.get()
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
                                    value_17 = local_t2p_l23431_b5cdcbe41d_0.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = (value_18._fields[6].get() if value_18._addressed & (1 << 6) else value_18._fields[6])
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = local_t2p_l23433_e0cb4d69b8_5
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
                                    local_t2p_l23434_572aef1fe3_24 = _roots.bind(_Cell(value_24))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l23434_572aef1fe3_24.get()
                                    _stmt_stack[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l23432_a14e6fe456_1.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_30, value_33)
                                    if value_34:
                                        def value_35():
                                            nonlocal local_t2p_l23433_e0cb4d69b8_5
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l23434_572aef1fe3_24.get()
                                                _stmt_stack[-1].append(value_36)
                                                _roots.operands[0].append(value_36)
                                                return (value_36,)
                                        _forwarded = value_35()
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
                                value_37 = local_t2p_l23433_e0cb4d69b8_5
                                value_38 = value_37 + 1.0
                                local_t2p_l23433_e0cb4d69b8_5 = value_38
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
                value_39 = _Cell("Illegal invocation: Function must be called on an object of type Session")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_39)
                _stmt_stack[-1].append(value_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l23431_b5cdcbe41d_0.get()
                if value_41 is None:
                    raise PortableFault(1, None)
                value_42 = value_41.get()
                value_43 = (value_42._fields[6].get() if value_42._addressed & (1 << 6) else value_42._fields[6])
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = 0.0
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_46 < 0 or value_46 >= len(value_44.cells):
                    raise PortableFault(1, None)
                value_47 = value_44.cells[value_46].get()
                _roots.operands[0].append(value_47)
                return value_47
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

def fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, local_t2p_l23435_c4575eb5e2_0) -> bool:
    "Generated function: fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146"
    with state._heap.frame(state, (local_t2p_l23435_c4575eb5e2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l23435_c4575eb5e2_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l23436_d927f2d754_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l23436_d927f2d754_5)
                    value_8 = value_7
                local_t2p_l23437_3314547e4d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l23437_3314547e4d_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l23435_c4575eb5e2_0.get()
                value_11 = value_10 == ""
                value_12 = value_11
                if not value_11:
                    value_13 = local_t2p_l23437_3314547e4d_8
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
                        value_20 = local_t2p_l23437_3314547e4d_8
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
def fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25(state, local_t2p_l23438_1489cf3af8_0, local_t2p_l23439_f373d844f4_1):
    "Generated function: fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25"
    global _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25, unit_08769edcdd54, unit_14928ca5c28c, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_a4433a583004, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d31aac0c3202, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e171ccd9393d, unit_ee938cab54f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_electron.runtime.units.runtime_source import electron_protocol_3bee5fda53 as unit_d31aac0c3202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_dictionary_271ec638df as unit_e171ccd9393d
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_session_ts_fromPartition_42e74bae25 = True
    with state._heap.frame(state, (local_t2p_l23438_1489cf3af8_0, local_t2p_l23439_f373d844f4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23439_f373d844f4_1.get()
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
                local_t2p_l23440_2cb8b2c955_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l23438_1489cf3af8_0.get()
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
                local_t2p_l23441_5c2c7f66b4_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l23438_1489cf3af8_0.get()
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
                value_23 = local_t2p_l23441_5c2c7f66b4_18
                value_24 = not (value_23)
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("Session can only be received when app is ready")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_25)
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
                value_27 = local_t2p_l23439_f373d844f4_1.get()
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
                    value_34 = local_t2p_l23439_f373d844f4_1.get()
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
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_33 = value_39
                else:
                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_40)
                    value_33 = value_40
                value_41 = _Cell(value_33)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_e171ccd9393d.fn_t2p_rt_electron_dictionary_ts_jsElectron_5d1b7aaf55(state, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l23442_05434a7039_42 = value_42
                _roots.scopes[-1].append(local_t2p_l23442_05434a7039_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l23438_1489cf3af8_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l23440_2cb8b2c955_9
                value_48 = value_47 == "persist:"
                if value_48:
                    value_49 = ""
                else:
                    value_50 = local_t2p_l23440_2cb8b2c955_9
                    value_49 = value_50
                local_t2p_l23443_544477f3d3_50 = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23444_53fc8a12fd_51 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_53 = local_t2p_l23444_53fc8a12fd_51
                            value_54 = local_t2p_l23438_1489cf3af8_0.get()
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_58 = len(value_57.cells)
                            value_59 = int(value_58) & ((1 << 64) - 1)
                            value_60 = float(value_59)
                            value_61 = value_53 < value_60
                            value_62 = value_61
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_62:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l23438_1489cf3af8_0.get()
                                _stmt_stack[-1].append(value_63)
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = (value_64._fields[6].get() if value_64._addressed & (1 << 6) else value_64._fields[6])
                                _stmt_stack[-1].append(value_65)
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = local_t2p_l23444_53fc8a12fd_51
                                value_68 = value_67
                                if math.isnan(value_68):
                                    value_68 = 0
                                elif math.isinf(value_68):
                                    value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                else:
                                    value_68 = int(value_68)
                                value_69 = int(value_68) & ((1 << 64) - 1)
                                if value_69 < 0 or value_69 >= len(value_66.cells):
                                    raise PortableFault(1, None)
                                value_70 = value_66.cells[value_69].get()
                                _stmt_stack[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = (value_71._fields[0].get() if value_71._addressed & (1 << 0) else value_71._fields[0])
                                value_73 = local_t2p_l23443_544477f3d3_50
                                value_74 = value_72 == value_73
                                if value_74:
                                    with _roots.heap.statement_context:
                                        value_75 = local_t2p_l23438_1489cf3af8_0.get()
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
                                        _stmt_stack[-1].append(value_77)
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l23444_53fc8a12fd_51
                                        value_80 = value_79
                                        if math.isnan(value_80):
                                            value_80 = 0
                                        elif math.isinf(value_80):
                                            value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                                        else:
                                            value_80 = int(value_80)
                                        value_81 = int(value_80) & ((1 << 64) - 1)
                                        if value_81 < 0 or value_81 >= len(value_78.cells):
                                            raise PortableFault(1, None)
                                        value_82 = value_78.cells[value_81].get()
                                        _stmt_stack[-1].append(value_82)
                                        if value_82 is None:
                                            raise PortableFault(1, None)
                                        value_83 = value_82.get()
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = (value_83._fields[1].get() if value_83._addressed & (1 << 1) else value_83._fields[1])
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                                        _stmt_stack[-1].append(value_85)
                                        raise _Return(value_85)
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
                                value_86 = local_t2p_l23444_53fc8a12fd_51
                                value_87 = value_86 + 1.0
                                local_t2p_l23444_53fc8a12fd_51 = value_87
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
                    local_t2p_l23445_327c84a405_87 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_89 = local_t2p_l23445_327c84a405_87
                            value_90 = local_t2p_l23438_1489cf3af8_0.get()
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            value_92 = (value_91._fields[7].get() if value_91._addressed & (1 << 7) else value_91._fields[7])
                            if value_92 is None:
                                raise PortableFault(1, None)
                            value_93 = value_92.get()
                            value_94 = len(value_93.cells)
                            value_95 = int(value_94) & ((1 << 64) - 1)
                            value_96 = float(value_95)
                            value_97 = value_89 < value_96
                            value_98 = value_97
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_98:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l23438_1489cf3af8_0.get()
                                _stmt_stack[-1].append(value_99)
                                if value_99 is None:
                                    raise PortableFault(1, None)
                                value_100 = value_99.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = (value_100._fields[7].get() if value_100._addressed & (1 << 7) else value_100._fields[7])
                                _stmt_stack[-1].append(value_101)
                                if value_101 is None:
                                    raise PortableFault(1, None)
                                value_102 = value_101.get()
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l23445_327c84a405_87
                                value_104 = value_103
                                if math.isnan(value_104):
                                    value_104 = 0
                                elif math.isinf(value_104):
                                    value_104 = ((1 << 64) - 1) if value_104 > 0 else 0
                                else:
                                    value_104 = int(value_104)
                                value_105 = int(value_104) & ((1 << 64) - 1)
                                if value_105 < 0 or value_105 >= len(value_102.cells):
                                    raise PortableFault(1, None)
                                value_106 = value_102.cells[value_105].get()
                                value_107 = local_t2p_l23443_544477f3d3_50
                                value_108 = value_106 == value_107
                                if value_108:
                                    with _roots.heap.statement_context:
                                        value_109 = _Cell("t2p: session storage reentered before creation")
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_109)
                                        _stmt_stack[-1].append(value_110)
                                        raise _Return(value_110)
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
                                value_111 = local_t2p_l23445_327c84a405_87
                                value_112 = value_111 + 1.0
                                local_t2p_l23445_327c84a405_87 = value_112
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
                value_113 = local_t2p_l23438_1489cf3af8_0.get()
                _stmt_stack[-1].append(value_113)
                if value_113 is None:
                    raise PortableFault(1, None)
                value_114 = value_113.get()
                _stmt_stack[-1].append(value_114)
                value_115 = (value_114._fields[7].get() if value_114._addressed & (1 << 7) else value_114._fields[7])
                _stmt_stack[-1].append(value_115)
                if value_115 is None:
                    raise PortableFault(1, None)
                value_116 = value_115.get()
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l23443_544477f3d3_50
                value_118 = value_116.capacity
                try:
                    value_116.cells.append(_Cell(value_117))
                    value_119 = len(value_116.cells)
                    value_116.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                    if value_116.capacity != value_118:
                        value_116.owner = object()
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
                value_120 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_122 = local_t2p_l23438_1489cf3af8_0.get()
                            _stmt_stack[-1].append(value_122)
                            if value_122 is None:
                                raise PortableFault(1, None)
                            value_123 = value_122.get()
                            _stmt_stack[-1].append(value_123)
                            value_124 = (value_123._fields[8].get() if value_123._addressed & (1 << 8) else value_123._fields[8])
                            _stmt_stack[-1].append(value_124)
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = (value_125._fields[0].get() if value_125._addressed & (1 << 0) else value_125._fields[0])
                            _stmt_stack[-1].append(value_126)
                            value_127 = local_t2p_l23443_544477f3d3_50
                            value_128 = local_t2p_l23442_05434a7039_42
                            value_129 = _storage._copy_722c8d56560652(value_128, False)
                            _stmt_stack[-1].append(value_129)
                            if value_126 is None:
                                raise PortableFault(1, None)
                            value_130 = value_126.invoke(value_127, value_129)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_121:
                        raise
                except BaseException as value_121:
                    value_120 = value_121
                if not isinstance(value_120, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_120):
                            _stmt_stack.append([])
                            try:
                                value_131 = local_t2p_l23438_1489cf3af8_0.get()
                                _stmt_stack[-1].append(value_131)
                                if value_131 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_131.get()
                                _stmt_stack[-1].append(value_132)
                                value_133 = (value_132._fields[7].get() if value_132._addressed & (1 << 7) else value_132._fields[7])
                                _stmt_stack[-1].append(value_133)
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = len(value_134.cells)
                                value_136 = int(value_135) & ((1 << 64) - 1)
                                value_137 = value_136 > 0
                                if value_137:
                                    _stmt_stack.append([])
                                    try:
                                        value_138 = local_t2p_l23438_1489cf3af8_0.get()
                                        _stmt_stack[-1].append(value_138)
                                        if value_138 is None:
                                            raise PortableFault(1, None)
                                        value_139 = value_138.get()
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = (value_139._fields[7].get() if value_139._addressed & (1 << 7) else value_139._fields[7])
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = local_t2p_l23438_1489cf3af8_0.get()
                                        _stmt_stack[-1].append(value_141)
                                        if value_141 is None:
                                            raise PortableFault(1, None)
                                        value_142 = value_141.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = (value_142._fields[7].get() if value_142._addressed & (1 << 7) else value_142._fields[7])
                                        _stmt_stack[-1].append(value_143)
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143.get()
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = len(value_144.cells)
                                        value_146 = int(value_145) & ((1 << 64) - 1)
                                        value_147 = value_146 - 1
                                        value_148 = int(value_147) & ((1 << 64) - 1)
                                        if value_140 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_140.get()
                                        _stmt_stack[-1].append(value_149)
                                        if value_148 < 0 or value_148 > len(value_149.cells):
                                            raise PortableFault(1, None)
                                        for value_150 in value_149.cells[value_148:]:
                                            value_150.clear()
                                        del value_149.cells[value_148:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_121:
                        value_120 = value_121
                if value_120 is not None:
                    raise value_120
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = local_t2p_l23438_1489cf3af8_0.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_152)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_154 = local_t2p_l23438_1489cf3af8_0.get()
                _stmt_stack[-1].append(value_154)
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154.get()
                _stmt_stack[-1].append(value_155)
                value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                _stmt_stack[-1].append(value_156)
                value_157 = _storage._copy_722c8d56560652(value_156, False)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_158, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_162)
                _stmt_stack[-1].append(value_163)
                local_t2p_l23446_e4491f41d7_163 = value_163
                _roots.scopes[-1].append(local_t2p_l23446_e4491f41d7_163)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = local_t2p_l23446_e4491f41d7_163
                value_166 = _storage._read_tag_722c8d56560652(value_165, _roots.operands[-1])
                value_167 = value_166 == 7
                if value_167:
                    try:
                        value_168 = None
                        try:
                            value_170 = local_t2p_l23446_e4491f41d7_163
                            if value_170.tag != 7:
                                raise PortableFault(1, None)
                            value_171 = value_170._read(0)
                            if value_171 is None:
                                raise PortableFault(1, None)
                            value_172 = value_171.get()
                            value_169 = value_172
                        except PortableFault as value_173:
                            value_168 = value_173
                            value_169 = None
                        if value_168 is not None:
                            raise value_168
                        value_169._cell(10).value = True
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
                value_174 = local_t2p_l23446_e4491f41d7_163
                value_175 = _storage._copy_722c8d56560652(value_174, False)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("Session.instance")
                _stmt_stack[-1].append(value_177)
                def value_178():
                    def invoke(argument0):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45(state, _Cell(argument0))
                    def clone():
                        return value_178()
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45), (state, ))
                value_179 = _roots.keep(value_178())
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_176, value_177, value_180)
            except (_Return, _Thrown) as _stmt_error:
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
                value_182 = local_t2p_l23446_e4491f41d7_163
                value_183 = _storage._read_tag_722c8d56560652(value_182, _roots.operands[-1])
                value_184 = value_183 == 7
                if value_184:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l23447_1f5c79ce6c_184 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_186 = local_t2p_l23447_1f5c79ce6c_184
                                    value_187 = local_t2p_l23446_e4491f41d7_163
                                    if value_187.tag != 7:
                                        raise PortableFault(1, None)
                                    value_188 = value_187._read(0)
                                    if value_188 is None:
                                        raise PortableFault(1, None)
                                    value_189 = value_188.get()
                                    value_190 = (value_189._fields[3].get() if value_189._addressed & (1 << 3) else value_189._fields[3])
                                    if value_190 is None:
                                        raise PortableFault(1, None)
                                    value_191 = value_190.get()
                                    value_192 = len(value_191.cells)
                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                    value_194 = float(value_193)
                                    value_195 = value_186 < value_194
                                    value_196 = value_195
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_196:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_197 = local_t2p_l23446_e4491f41d7_163
                                            if value_197.tag != 7:
                                                raise PortableFault(1, None)
                                            value_198 = value_197._read(0)
                                            if value_198 is None:
                                                raise PortableFault(1, None)
                                            value_199 = value_198.get()
                                            value_200 = (value_199._fields[3].get() if value_199._addressed & (1 << 3) else value_199._fields[3])
                                            if value_200 is None:
                                                raise PortableFault(1, None)
                                            value_201 = value_200.get()
                                            value_202 = local_t2p_l23447_1f5c79ce6c_184
                                            value_203 = value_202
                                            if math.isnan(value_203):
                                                value_203 = 0
                                            elif math.isinf(value_203):
                                                value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
                                            else:
                                                value_203 = int(value_203)
                                            value_204 = int(value_203) & ((1 << 64) - 1)
                                            if value_204 < 0 or value_204 >= len(value_201.cells):
                                                raise PortableFault(1, None)
                                            value_205 = value_201.cells[value_204].get()
                                            local_t2p_l23448_a3371137a6_205 = _roots.bind(_Cell(value_205))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_207 = local_t2p_l23448_a3371137a6_205.get()
                                            if value_207 is None:
                                                raise PortableFault(1, None)
                                            value_208 = value_207.get()
                                            value_209 = (value_208._fields[0].get() if value_208._addressed & (1 << 0) else value_208._fields[0])
                                            value_210 = _storage._copy_722c8d56560652(value_209, False)
                                            local_t2p_l23449_a27d353bd9_210 = value_210
                                            _roots.scopes[-1].append(local_t2p_l23449_a27d353bd9_210)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_212 = local_t2p_l23449_a27d353bd9_210
                                            value_213 = _storage._read_tag_722c8d56560652(value_212, _roots.operands[-1])
                                            value_214 = value_213 == 4
                                            value_215 = value_214
                                            if value_214:
                                                value_216 = local_t2p_l23449_a27d353bd9_210
                                                if value_216.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_217 = value_216._read(0)
                                                value_218 = value_217 == "_events"
                                                value_215 = value_218
                                            if value_215:
                                                def value_219():
                                                    nonlocal local_t2p_l23440_2cb8b2c955_9, local_t2p_l23441_5c2c7f66b4_18, local_t2p_l23443_544477f3d3_50, local_t2p_l23447_1f5c79ce6c_184
                                                    try:
                                                        value_220 = None
                                                        try:
                                                            value_222 = local_t2p_l23448_a3371137a6_205.get()
                                                            if value_222 is None:
                                                                raise PortableFault(1, None)
                                                            value_223 = value_222.get()
                                                            value_221 = value_223
                                                        except PortableFault as value_224:
                                                            value_220 = value_224
                                                            value_221 = None
                                                        if value_220 is not None:
                                                            raise value_220
                                                        value_221._cell(8).value = "Session builtin IPC listeners require their source implementation"
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_219()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_225 = local_t2p_l23447_1f5c79ce6c_184
                                        value_226 = value_225 + 1.0
                                        local_t2p_l23447_1f5c79ce6c_184 = value_226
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
                        value_227 = local_t2p_l23443_544477f3d3_50
                        value_228 = local_t2p_l23446_e4491f41d7_163
                        value_229 = _storage._copy_722c8d56560652(value_228, False)
                        _stmt_stack[-1].append(value_229)
                        value_230 = local_t2p_l23443_544477f3d3_50
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, value_231)
                        value_233 = local_t2p_l23443_544477f3d3_50
                        value_234 = value_233 == ""
                        if value_234:
                            value_236 = local_t2p_l23438_1489cf3af8_0.get()
                            _stmt_stack[-1].append(value_236)
                            if value_236 is None:
                                raise PortableFault(1, None)
                            value_237 = value_236.get()
                            _stmt_stack[-1].append(value_237)
                            value_238 = (value_237._fields[3].get() if value_237._addressed & (1 << 3) else value_237._fields[3])
                            _stmt_stack[-1].append(value_238)
                            if value_238 is None:
                                raise PortableFault(1, None)
                            value_239 = value_238.get()
                            _stmt_stack[-1].append(value_239)
                            value_240 = (value_239._fields[1].get() if value_239._addressed & (1 << 1) else value_239._fields[1])
                            _stmt_stack[-1].append(value_240)
                            value_241 = _storage._copy_722c8d56560652(value_240, False)
                            _stmt_stack[-1].append(value_241)
                            value_235 = value_241
                        else:
                            value_242 = local_t2p_l23438_1489cf3af8_0.get()
                            _stmt_stack[-1].append(value_242)
                            if value_242 is None:
                                raise PortableFault(1, None)
                            value_243 = value_242.get()
                            _stmt_stack[-1].append(value_243)
                            value_244 = (value_243._fields[3].get() if value_243._addressed & (1 << 3) else value_243._fields[3])
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_d31aac0c3202.fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d(state, value_245)
                            _stmt_stack[-1].append(value_246)
                            value_235 = value_246
                        value_247 = local_t2p_l23438_1489cf3af8_0.get()
                        _stmt_stack[-1].append(value_247)
                        if value_247 is None:
                            raise PortableFault(1, None)
                        value_248 = value_247.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = (value_248._fields[4].get() if value_248._addressed & (1 << 4) else value_248._fields[4])
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_319b69b857(state, value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = local_t2p_l23438_1489cf3af8_0.get()
                        _stmt_stack[-1].append(value_252)
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_253 = value_252.get()
                        _stmt_stack[-1].append(value_253)
                        value_254 = (value_253._fields[5].get() if value_253._addressed & (1 << 5) else value_253._fields[5])
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_2955c02bd5(state, value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = local_t2p_l23438_1489cf3af8_0.get()
                        _stmt_stack[-1].append(value_257)
                        if value_257 is None:
                            raise PortableFault(1, None)
                        value_258 = value_257.get()
                        _stmt_stack[-1].append(value_258)
                        value_259 = (value_258._fields[2].get() if value_258._addressed & (1 << 2) else value_258._fields[2])
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsSession_e87576c569(state, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _roots.keep(Type_t2p_rt_electron_session_ts_JsSessionInst_5a9a6969a2(value_227, value_229, value_235, value_251, value_256, value_261, value_232))
                        local_t2p_l23450_61cb4d7079_262 = _roots.bind(_Cell(value_262))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = _roots.keep(local_t2p_l23450_61cb4d7079_262)
                    value_265 = value_264
                local_t2p_l23451_cf32ed18dd_265 = value_265
                _roots.scopes[-1].append(local_t2p_l23451_cf32ed18dd_265)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_267 = local_t2p_l23438_1489cf3af8_0.get()
                _stmt_stack[-1].append(value_267)
                if value_267 is None:
                    raise PortableFault(1, None)
                value_268 = value_267.get()
                _stmt_stack[-1].append(value_268)
                value_269 = (value_268._fields[6].get() if value_268._addressed & (1 << 6) else value_268._fields[6])
                _stmt_stack[-1].append(value_269)
                if value_269 is None:
                    raise PortableFault(1, None)
                value_270 = value_269.get()
                _stmt_stack[-1].append(value_270)
                value_271 = local_t2p_l23451_cf32ed18dd_265
                value_272 = value_270.capacity
                try:
                    value_270.cells.append(_Cell(value_271))
                    value_273 = len(value_270.cells)
                    value_270.capacity = value_272 if value_273 <= value_272 else max(value_273, max(1, value_272 * 2))
                    if value_270.capacity != value_272:
                        value_270.owner = object()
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
                value_274 = local_t2p_l23438_1489cf3af8_0.get()
                _stmt_stack[-1].append(value_274)
                if value_274 is None:
                    raise PortableFault(1, None)
                value_275 = value_274.get()
                _stmt_stack[-1].append(value_275)
                value_276 = (value_275._fields[8].get() if value_275._addressed & (1 << 8) else value_275._fields[8])
                _stmt_stack[-1].append(value_276)
                if value_276 is None:
                    raise PortableFault(1, None)
                value_277 = value_276.get()
                _stmt_stack[-1].append(value_277)
                value_278 = (value_277._fields[1].get() if value_277._addressed & (1 << 1) else value_277._fields[1])
                _stmt_stack[-1].append(value_278)
                value_279 = local_t2p_l23451_cf32ed18dd_265
                value_280 = local_t2p_l23442_05434a7039_42
                value_281 = _storage._copy_722c8d56560652(value_280, False)
                _stmt_stack[-1].append(value_281)
                if value_278 is None:
                    raise PortableFault(1, None)
                value_282 = value_278.invoke(value_279, value_281)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_283 = local_t2p_l23438_1489cf3af8_0.get()
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = fn_t2p_rt_electron_session_ts_ensure_1786___d0621684ee(state, value_284)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_286 = local_t2p_l23446_e4491f41d7_163
                value_287 = _storage._copy_722c8d56560652(value_286, False)
                _stmt_stack[-1].append(value_287)
                raise _Return(value_287)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d(state, local_t2p_l23452_536c6c9ea1_0, local_t2p_l23453_10c230782d_1, local_t2p_l23454_a539c54d8c_2, local_t2p_l23455_cdb90aaeb5_3):
    "Generated function: fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d"
    global _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c, unit_ee938cab54f7
    if not _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        _linked_fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d = True
    with state._heap.frame(state, (local_t2p_l23452_536c6c9ea1_0, local_t2p_l23453_10c230782d_1, local_t2p_l23454_a539c54d8c_2, local_t2p_l23455_cdb90aaeb5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l23453_10c230782d_1.get()
                value_6 = value_5 == "setPermissionCheckHandler"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l23453_10c230782d_1.get()
                    value_9 = value_8 == "setPermissionRequestHandler"
                    value_7 = value_9
                if value_7:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l23455_cdb90aaeb5_3.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(0.0)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l23456_3f66f00068_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l23456_3f66f00068_13)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l23452_536c6c9ea1_0.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l23454_a539c54d8c_2.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _storage._copy_722c8d56560652(value_17, False)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, value_16, value_19)
                            _stmt_stack[-1].append(value_20)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l23453_10c230782d_1.get()
                            value_25 = value_24 == "setPermissionCheckHandler"
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l23456_3f66f00068_13
                            value_28 = _storage._copy_722c8d56560652(value_27, False)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_ee938cab54f7.fn_t2p_rt_electron_permissions_ts_jsSetSess_4f5c475dc5(state, value_23, value_26, value_29)
                            _stmt_stack[-1].append(value_30)
                            _roots.operands[0].append(value_30)
                            return value_30
                        except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l23452_536c6c9ea1_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l23454_a539c54d8c_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = fn_t2p_rt_electron_session_ts_jsSessionInst_5310f0992f(state, value_32, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l23457_d5eb2583d8_36 = value_36
                _roots.scopes[-1].append(local_t2p_l23457_d5eb2583d8_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l23453_10c230782d_1.get()
                value_39 = value_38 == "cookies.get"
                if value_39:
                    try:
                        value_40 = local_t2p_l23457_d5eb2583d8_36
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        value_42 = (value_41._fields[3].get() if value_41._addressed & (1 << 3) else value_41._fields[3])
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        _roots.operands[0].append(value_45)
                        return value_45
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
                value_46 = local_t2p_l23453_10c230782d_1.get()
                value_47 = value_46 == "protocol.get"
                if value_47:
                    try:
                        value_48 = local_t2p_l23457_d5eb2583d8_36
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                        _roots.operands[0].append(value_51)
                        return value_51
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
                value_52 = local_t2p_l23453_10c230782d_1.get()
                value_53 = value_52 == "webRequest.get"
                if value_53:
                    try:
                        value_54 = local_t2p_l23457_d5eb2583d8_36
                        if value_54 is None:
                            raise PortableFault(1, None)
                        value_55 = value_54.get()
                        value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                        value_59 = _storage._copy_722c8d56560652(value_58, False)
                        _roots.operands[0].append(value_59)
                        return value_59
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
                value_60 = local_t2p_l23453_10c230782d_1.get()
                value_61 = value_60 == "isPersistent"
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l23457_d5eb2583d8_36
                        if value_62 is None:
                            raise PortableFault(1, None)
                        value_63 = value_62.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = (value_63._fields[6].get() if value_63._addressed & (1 << 6) else value_63._fields[6])
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        _roots.operands[0].append(value_66)
                        return value_66
                    except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l23453_10c230782d_1.get()
                value_68 = value_67 == "storagePath.get"
                value_69 = value_68
                if not value_68:
                    value_70 = local_t2p_l23453_10c230782d_1.get()
                    value_71 = value_70 == "getStoragePath"
                    value_69 = value_71
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l23457_d5eb2583d8_36
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = (value_73._fields[6].get() if value_73._addressed & (1 << 6) else value_73._fields[6])
                        if value_74:
                            value_76 = local_t2p_l23452_536c6c9ea1_0.get()
                            _stmt_stack[-1].append(value_76)
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = (value_77._fields[8].get() if value_77._addressed & (1 << 8) else value_77._fields[8])
                            _stmt_stack[-1].append(value_78)
                            if value_78 is None:
                                raise PortableFault(1, None)
                            value_79 = value_78.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = (value_79._fields[2].get() if value_79._addressed & (1 << 2) else value_79._fields[2])
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l23457_d5eb2583d8_36
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_82 = value_80.invoke(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_75 = value_82
                        else:
                            value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_83)
                            value_75 = value_83
                        _roots.operands[0].append(value_75)
                        return value_75
                    except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l23453_10c230782d_1.get()
                value_85 = "t2p: Electron Session." + value_84
                value_86 = value_85 + " needs its native operation"
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_87)
                _stmt_stack[-1].append(value_88)
                _roots.operands[0].append(value_88)
                return value_88
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731(state, local_t2p_l23458_1b27b3d8e0_0, local_t2p_l23459_ff8c86673e_1, local_t2p_l23460_e0423084be_2, local_t2p_l23461_771ac6c32b_3):
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731"
    global _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731, unit_08769edcdd54, unit_14928ca5c28c, unit_232313f05355, unit_6ec0dbd18efc, unit_a4433a583004, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_86887cb731 = True
    with state._heap.frame(state, (local_t2p_l23458_1b27b3d8e0_0, local_t2p_l23459_ff8c86673e_1, local_t2p_l23460_e0423084be_2, local_t2p_l23461_771ac6c32b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l23460_e0423084be_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l23462_f6d3818650_12 = value_12
                _roots.scopes[-1].append(local_t2p_l23462_f6d3818650_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l23458_1b27b3d8e0_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l23459_ff8c86673e_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l23462_f6d3818650_12
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = _Vector([], 0)
                                local_t2p_l23463_6ab99347a0_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l23463_6ab99347a0_19)
                            value_22 = value_21
                        with _roots.heap.scope_context:
                            try:
                                value_23 = _Vector([], 0)
                                local_t2p_l23464_ab8dfa511b_23 = _roots.bind(_Cell(value_23))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = _roots.keep(local_t2p_l23464_ab8dfa511b_23)
                            value_26 = value_25
                        value_27 = fn_t2p_rt_electron_session_ts_absent_1902___c00bdc18fe(state)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l23458_1b27b3d8e0_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l23460_e0423084be_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _storage._copy_722c8d56560652(value_30, False)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_08769edcdd54.fn_t2p_rt_electron_session_cookies_ts_jsSes_b04f2d4bb6(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l23458_1b27b3d8e0_0.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l23461_771ac6c32b_3.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a4433a583004.fn_t2p_rt_electron_session_web_request_ts_j_2e34872ed7(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _roots.keep(Type_t2p_rt_electron_session_ts_JsElectronSes_48cdbf5ea5(value_18, value_17, value_14, value_15, value_33, value_39, value_22, value_26, value_27, True))
                        local_t2p_l23465_ba2c3359a4_40 = _roots.bind(_Cell(value_40))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l23465_ba2c3359a4_40)
                    value_43 = value_42
                local_t2p_l23466_eb38ace999_43 = value_43
                _roots.scopes[-1].append(local_t2p_l23466_eb38ace999_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = _Cell("Session.prototype.constructor")
                _stmt_stack[-1].append(value_45)
                def value_46():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_46()
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39), (state, ))
                value_47 = _roots.keep(value_46())
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_45, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l23467_fd63d48f0b_49 = value_49
                _roots.scopes[-1].append(local_t2p_l23467_fd63d48f0b_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l23467_fd63d48f0b_49
                value_52 = _storage._copy_722c8d56560652(value_51, False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("prototype")
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l23462_f6d3818650_12
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_53, value_54, value_57, value_58, value_59, value_60)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l23462_f6d3818650_12
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("Session.prototype")
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l23466_eb38ace999_43
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l23467_fd63d48f0b_49
                value_69 = _storage._copy_722c8d56560652(value_68, False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                def value_71(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture1.get()
                        value_75 = _storage._copy_722c8d56560652(value_74, True)
                        value_76 = _Cell(value_75)
                        return value_71(value_73, value_76)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223), (state, capture0, capture1,))
                value_77 = _roots.keep(value_71(value_67, value_70))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_64, value_65, value_78)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_80 = local_t2p_l23466_eb38ace999_43
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                _stmt_stack[-1].append(value_81)
                value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                _stmt_stack[-1].append(value_82)
                value_83 = _storage._copy_722c8d56560652(value_82, False)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("session")
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l23466_eb38ace999_43
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                def value_88(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577(state, capture0, _Cell(argument1))
                    def clone():
                        value_89 = capture0.get()
                        value_90 = _Cell(value_89)
                        return value_88(value_90)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577), (state, capture0,))
                value_91 = _roots.keep(value_88(value_87))
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_af65d07aa4(state, value_84, value_85, value_92)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_94 = None
                try:
                    value_96 = local_t2p_l23459_ff8c86673e_1.get()
                    _stmt_stack[-1].append(value_96)
                    if value_96 is None:
                        raise PortableFault(1, None)
                    value_97 = value_96.get()
                    _stmt_stack[-1].append(value_97)
                    value_95 = value_97
                except PortableFault as value_98:
                    value_94 = value_98
                    value_95 = None
                value_99 = local_t2p_l23466_eb38ace999_43
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                def value_101(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71(state, capture0)
                    def clone():
                        value_102 = capture0.get()
                        value_103 = _Cell(value_102)
                        return value_101(value_103)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71), (state, capture0,))
                value_104 = _roots.keep(value_101(value_100))
                if value_94 is not None:
                    raise value_94
                value_95._cell(10).value = value_104
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l23466_eb38ace999_43
                _roots.operands[0].append(value_105)
                return value_105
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

def fn_t2p_rt_electron_session_ts_jsElectronSes_bb34afe13f(state, local_t2p_l23468_fd84f07f82_0, local_t2p_l23469_32de464410_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_bb34afe13f"
    with state._heap.frame(state, (local_t2p_l23468_fd84f07f82_0, local_t2p_l23469_32de464410_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23468_fd84f07f82_0.get()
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
                    value_8 = local_t2p_l23468_fd84f07f82_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l23469_32de464410_1.get()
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

def fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43(state, local_t2p_l23470_dbaaa2d5d6_0, local_t2p_l23471_7fb66d3d7d_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_releaseAll_75_05e9f6cb43"
    with state._heap.frame(state, (local_t2p_l23470_dbaaa2d5d6_0, local_t2p_l23471_7fb66d3d7d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23471_7fb66d3d7d_1.get()
                value_4 = local_t2p_l23470_dbaaa2d5d6_0.get()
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
                            value_12 = local_t2p_l23470_dbaaa2d5d6_0.get()
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l23471_7fb66d3d7d_1.get()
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
                                value_19 = local_t2p_l23470_dbaaa2d5d6_0.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l23471_7fb66d3d7d_1.get()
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
def fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef(state, local_t2p_l23472_bae3a5d60a_0):
    "Generated function: fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef"
    global _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef, unit_08769edcdd54, unit_a4433a583004, unit_ee938cab54f7
    if not _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef:
        from pcc_electron.runtime.units.runtime_source import electron_session_cookies_338dfcace3 as unit_08769edcdd54
        from pcc_electron.runtime.units.runtime_source import electron_session_web_request_614e5e290a as unit_a4433a583004
        from pcc_electron.runtime.units.runtime_source import electron_permissions_b463b653d7 as unit_ee938cab54f7
        _linked_fn_t2p_rt_electron_session_ts_jsElectronSes_5601cf95ef = True
    with state._heap.frame(state, (local_t2p_l23472_bae3a5d60a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23472_bae3a5d60a_0.get()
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
                    value_10 = local_t2p_l23472_bae3a5d60a_0.get()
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
                        local_t2p_l23473_cfb6ed54eb_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l23473_cfb6ed54eb_13)
                    value_16 = value_15
                local_t2p_l23474_b30ad4824f_16 = value_16
                _roots.scopes[-1].append(local_t2p_l23474_b30ad4824f_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l23475_41ece9658f_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_19 = local_t2p_l23475_41ece9658f_17
                            value_20 = local_t2p_l23472_bae3a5d60a_0.get()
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
                                    value_29 = local_t2p_l23472_bae3a5d60a_0.get()
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    value_33 = local_t2p_l23475_41ece9658f_17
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
                                    local_t2p_l23476_20e61c1e11_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l23476_20e61c1e11_36)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l23476_20e61c1e11_36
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
                                    value_43 = local_t2p_l23476_20e61c1e11_36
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
                                    value_48 = local_t2p_l23474_b30ad4824f_16
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l23476_20e61c1e11_36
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
                                value_57 = local_t2p_l23475_41ece9658f_17
                                value_58 = value_57 + 1.0
                                local_t2p_l23475_41ece9658f_17 = value_58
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
                    value_61 = local_t2p_l23472_bae3a5d60a_0.get()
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
                        local_t2p_l23477_7b01567afa_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l23477_7b01567afa_64)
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
                    value_70 = local_t2p_l23472_bae3a5d60a_0.get()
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
                value_74 = local_t2p_l23474_b30ad4824f_16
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
def fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee(state, local_t2p_l23478_12b5610485_0, local_t2p_l23479_1d6706e359_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_01edeaa4ee = True
    with state._heap.frame(state, (local_t2p_l23478_12b5610485_0, local_t2p_l23479_1d6706e359_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23478_12b5610485_0.get()
                value_4 = value_3 != ""
                value_5 = value_4
                if value_4:
                    value_6 = local_t2p_l23478_12b5610485_0.get()
                    value_7 = _Cell(value_6)
                    _stmt_stack[-1].append(value_7)
                    value_8 = fn_t2p_rt_electron_session_ts_isPersistentP_97fb866146(state, value_7)
                    value_5 = value_8
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("t2p: a named persistent session requires its storage owner")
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

def fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092(state, local_t2p_l23480_7914eda36e_0, local_t2p_l23481_05c35402e7_1) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_0ed91e4092"
    with state._heap.frame(state, (local_t2p_l23480_7914eda36e_0, local_t2p_l23481_05c35402e7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906(state, local_t2p_l23482_96addbe5df_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_ea47b70906 = True
    with state._heap.frame(state, (local_t2p_l23482_96addbe5df_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: persistent session path requires its storage owner")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2)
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
def fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45(state, local_t2p_l23483_12e06c2716_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_73216b8c45 = True
    with state._heap.frame(state, (local_t2p_l23483_12e06c2716_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
def fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39(state, local_t2p_l23484_63da2d690a_0, local_t2p_l23485_4de26ec025_1, local_t2p_l23486_97f80fe9c9_2, local_t2p_l23487_ed94f22962_3):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_d16aaa7d39 = True
    with state._heap.frame(state, (local_t2p_l23484_63da2d690a_0, local_t2p_l23485_4de26ec025_1, local_t2p_l23486_97f80fe9c9_2, local_t2p_l23487_ed94f22962_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: Session construction needs its native template")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_5)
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

def fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce(state, local_t2p_l23488_e989570390_0, local_t2p_l23489_7a4a623e83_1, local_t2p_l23490_6b792981ae_2, local_t2p_l23491_63778cf5de_3, local_t2p_l23492_f9fa9662fd_4, local_t2p_l23493_258a47d37a_5):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce"
    with state._heap.frame(state, (local_t2p_l23488_e989570390_0, local_t2p_l23489_7a4a623e83_1, local_t2p_l23490_6b792981ae_2, local_t2p_l23491_63778cf5de_3, local_t2p_l23492_f9fa9662fd_4, local_t2p_l23493_258a47d37a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l23488_e989570390_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l23489_7a4a623e83_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l23492_f9fa9662fd_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l23493_258a47d37a_5.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_electron_session_ts_sessionMethod_0c4e4e3a7d(state, value_8, value_10, value_13, value_15)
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223(state, local_t2p_l23494_beb4390489_0, local_t2p_l23495_b210b23af4_1, local_t2p_l23496_820c458ac4_2):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_2ce019e223 = True
    with state._heap.frame(state, (local_t2p_l23494_beb4390489_0, local_t2p_l23495_b210b23af4_1, local_t2p_l23496_820c458ac4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l23496_820c458ac4_2.get()
                value_5 = value_4 == "constructor"
                if value_5:
                    try:
                        value_6 = local_t2p_l23495_b210b23af4_1.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        _roots.operands[0].append(value_7)
                        return value_7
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
                value_8 = local_t2p_l23496_820c458ac4_2.get()
                value_9 = "Session.prototype." + value_8
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l23494_beb4390489_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l23496_820c458ac4_2.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_15(value_17, value_19)
                    return _Function(fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce, invoke, clone, state._function_code(fn_t2p_rt_electron_session_ts_t2p_static_fn_829d5e9dce), (state, capture0, capture1,))
                value_20 = _roots.keep(value_15(value_12, value_14))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_14928ca5c28c.fn_t2p_rt_electron_session_native_ts_jsSess_b778a53d58(state, value_10, value_21)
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

_linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6 = False
def fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6(state, local_t2p_l23497_1c6292afab_0, local_t2p_l23498_8e5fb594b9_1, local_t2p_l23499_3865002404_2, local_t2p_l23500_e7a0f1feea_3, local_t2p_l23501_f6e5bce280_4, local_t2p_l23502_a2a24bafdb_5):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_119bfeafc6 = True
    with state._heap.frame(state, (local_t2p_l23497_1c6292afab_0, local_t2p_l23498_8e5fb594b9_1, local_t2p_l23499_3865002404_2, local_t2p_l23500_e7a0f1feea_3, local_t2p_l23501_f6e5bce280_4, local_t2p_l23502_a2a24bafdb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l23497_1c6292afab_0.get()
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
                value_10 = local_t2p_l23498_8e5fb594b9_1.get()
                value_11 = value_10 == "defaultSession.get"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l23497_1c6292afab_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = _Cell("")
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _roots.keep(_Vector([value_16], 1))
                                local_t2p_l23503_1266aa9e57_17 = _roots.bind(_Cell(value_17))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l23503_1266aa9e57_17)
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
                value_23 = local_t2p_l23498_8e5fb594b9_1.get()
                value_24 = value_23 == "fromPartition"
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l23497_1c6292afab_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l23502_a2a24bafdb_5.get()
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
                value_30 = local_t2p_l23498_8e5fb594b9_1.get()
                value_31 = "t2p: Electron session." + value_30
                value_32 = value_31 + " requires its original storage mapping"
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_33)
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
def fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577(state, local_t2p_l23504_0d2c5ae027_0, local_t2p_l23505_846eb48ace_1):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577, unit_14928ca5c28c
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577:
        from pcc_electron.runtime.units.runtime_source import electron_session_native_e1d05605d4 as unit_14928ca5c28c
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_5154874577 = True
    with state._heap.frame(state, (local_t2p_l23504_0d2c5ae027_0, local_t2p_l23505_846eb48ace_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23505_846eb48ace_1.get()
                value_4 = "session." + value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l23504_0d2c5ae027_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l23505_846eb48ace_1.get()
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
def fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71(state, local_t2p_l23506_640fd08207_0):
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71"
    global _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_session_ts_t2p_static_fn_12a330da71 = True
    with state._heap.frame(state, (local_t2p_l23506_640fd08207_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23506_640fd08207_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("defaultSession")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("protocol")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1(state, local_t2p_l23507_675f2e641b_0) -> None:
    "Generated function: fn_t2p_rt_electron_session_ts_t2p_static_fn_6d691728d1"
    with state._heap.frame(state, (local_t2p_l23507_675f2e641b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23507_675f2e641b_0.get()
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
