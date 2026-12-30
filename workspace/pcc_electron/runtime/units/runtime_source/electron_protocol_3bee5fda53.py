# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s4a7350726f746f636f6c536368656d655f393338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_scheme_cd89249445(self):
        return self._cell(0)

    @property
    def _slot_standard_fe6d3468cf(self):
        return self._cell(1)

    @property
    def _slot_secure_6a934b4514(self):
        return self._cell(2)

    @property
    def _slot_bypassCSP_3be72a2a11(self):
        return self._cell(3)

    @property
    def _slot_allowServiceWorkers_543d8b3a6f(self):
        return self._cell(4)

    @property
    def _slot_supportFetchAPI_4a1f0baff4(self):
        return self._cell(5)

    @property
    def _slot_corsEnabled_2fa26fd847(self):
        return self._cell(6)

    @property
    def _slot_stream_dca83e717b(self):
        return self._cell(7)

    @property
    def _slot_codeCache_6fb6e52bcb(self):
        return self._cell(8)

class Type_t2p_rt_electron_protocol_ts_JsProtocolHo_fb2641deab(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s4a7350726f746f636f6c486f73745f31313433"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_schemes_a53e9e45d6(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_protocol_ts_Handler_1246_38f2bb8834(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s48616e646c65725f31323436"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_scheme_cd89249445(self):
        return self._cell(0)

    @property
    def _slot_intercept_2ba9ed81ae(self):
        return self._cell(1)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(2)

class Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s50726f746f636f6c52656769737472795f31333135"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(1)

class Type_t2p_rt_electron_protocol_ts_JsElectronPr_16f8162889(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f70726f746f636f6c5f7473_s4a73456c656374726f6e50726f746f636f6c5f31333834"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_session_3f3af1eceb(self):
        return self._cell(1)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(2)

    @property
    def _slot_constructor_e3c1703abf(self):
        return self._cell(3)

    @property
    def _slot_global_8001c27439(self):
        return self._cell(4)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(5)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(6)

    @property
    def _slot_http_e0603c499a(self):
        return self._cell(7)

    @property
    def _slot_standards_0b21aaddae(self):
        return self._cell(8)

    @property
    def _slot_registries_06402afab8(self):
        return self._cell(9)

    @property
    def _slot_defaultProtocol_eb91fc1628(self):
        return self._cell(10)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(11)

_linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9 = False
def fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9"
    global _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron protocol requires its native document host")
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

def fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54"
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
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6(state, _Cell(argument0))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_protocol_ts_JsProtocolHo_fb2641deab(value_2, value_4, value_6))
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

_linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70 = False
def fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, local_t2p_l1_135d58562b_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70"
    global _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70 = True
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
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Electron protocol owner is retired")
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

_linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = False
def fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, local_t2p_l2_2f5406a576_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399"
    global _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399, unit_232313f05355, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_de618a50001c.fn_t2p_rt_core_ts_jsErrorClass_109786____1ac9c074fa(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l2_2f5406a576_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_114309____046f78ab38(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_7)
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

def fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, local_t2p_l3_4724bf89c3_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l3_4724bf89c3_0.get()
            value_3 = value_2.tag
            value_4 = value_3 == 7
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l3_4724bf89c3_0.get()
                if value_6.tag != 7:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                value_10 = _storage._read_tag_1ace6f09ebc9cd(value_9, None)
                value_11 = value_10 == 3
                value_5 = value_11
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l3_4724bf89c3_0, _leaf_result))

def fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Argument must be an array of custom schemes.")
                _stmt_stack[-1].append(value_1)
                value_2 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_1)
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

def fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, local_t2p_l4_683efe3e44_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80"
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l4_683efe3e44_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l5_b0cb50bf84_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l5_b0cb50bf84_5)
                    value_8 = value_7
                local_t2p_l6_67104717c4_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l6_67104717c4_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                if value_15:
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
                try:
                    local_t2p_l7_cf2c831fd4_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l7_cf2c831fd4_15
                            value_18 = local_t2p_l6_67104717c4_8
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_24:
                            break
                        try:
                            try:
                                value_25 = local_t2p_l6_67104717c4_8
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l7_cf2c831fd4_15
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
                                local_t2p_l8_73d7c64049_30 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_32 = local_t2p_l8_73d7c64049_30
                                value_33 = value_32 >= 65.0
                                value_34 = value_33
                                if value_33:
                                    value_35 = local_t2p_l8_73d7c64049_30
                                    value_36 = value_35 <= 90.0
                                    value_34 = value_36
                                value_37 = value_34
                                if not value_34:
                                    value_38 = local_t2p_l8_73d7c64049_30
                                    value_39 = value_38 >= 97.0
                                    value_40 = value_39
                                    if value_39:
                                        value_41 = local_t2p_l8_73d7c64049_30
                                        value_42 = value_41 <= 122.0
                                        value_40 = value_42
                                    value_37 = value_40
                                local_t2p_l9_48b1474cb7_42 = value_37
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l9_48b1474cb7_42
                                value_45 = not (value_44)
                                value_46 = value_45
                                if value_45:
                                    value_47 = local_t2p_l7_cf2c831fd4_15
                                    value_48 = value_47 == 0.0
                                    value_49 = value_48
                                    if not value_48:
                                        value_50 = local_t2p_l8_73d7c64049_30
                                        value_51 = value_50 >= 48.0
                                        value_52 = value_51
                                        if value_51:
                                            value_53 = local_t2p_l8_73d7c64049_30
                                            value_54 = value_53 <= 57.0
                                            value_52 = value_54
                                        value_55 = value_52
                                        if not value_52:
                                            value_56 = local_t2p_l8_73d7c64049_30
                                            value_57 = value_56 == 43.0
                                            value_55 = value_57
                                        value_58 = value_55
                                        if not value_55:
                                            value_59 = local_t2p_l8_73d7c64049_30
                                            value_60 = value_59 == 45.0
                                            value_58 = value_60
                                        value_61 = value_58
                                        if not value_58:
                                            value_62 = local_t2p_l8_73d7c64049_30
                                            value_63 = value_62 == 46.0
                                            value_61 = value_63
                                        value_64 = not (value_61)
                                        value_49 = value_64
                                    value_46 = value_49
                                if value_46:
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_65 = local_t2p_l7_cf2c831fd4_15
                                value_66 = value_65 + 1.0
                                local_t2p_l7_cf2c831fd4_15 = value_66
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
                return True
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

_linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e = False
def fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e"
    global _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e = True
    with state._heap.frame(state, (local_t2p_l10_bfb1783f2d_0, local_t2p_l11_3de17e38ad_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10_bfb1783f2d_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 != 7
                if value_5:
                    _stmt_stack.append([])
                    try:
                        raise _Return(False)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_6 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l10_bfb1783f2d_0.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = local_t2p_l11_3de17e38ad_1.get()
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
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
                    except _Thrown as value_7:
                        if value_7.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l12_ce5cecb714_14 = _roots.bind(_Cell(value_7.value))
                                _stmt_stack.append([])
                                try:
                                    raise _Return(False)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_7:
                    value_6 = value_7
                if not isinstance(value_6, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_6):
                            pass
                    except BaseException as value_7:
                        value_6 = value_7
                if value_6 is not None:
                    raise value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31 = False
def fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31(state, local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31"
    global _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31, unit_232313f05355, unit_3d0c4d3b503e, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_ac73ed8aef22, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31 = True
    with state._heap.frame(state, (local_t2p_l13_7c5e0b83ce_0, local_t2p_l14_1e0578a88a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l14_1e0578a88a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l15_c11a0aeb31_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[6].get() if value_12._addressed & (1 << 6) else value_12._fields[6])
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.invoke()
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("protocol.registerSchemesAsPrivileged should be called before app is ready")
                        _stmt_stack[-1].append(value_17)
                        value_18 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        raise _Return(value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l15_c11a0aeb31_9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, value_20)
                value_22 = not (value_21)
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                        _stmt_stack[-1].append(value_23)
                        raise _Return(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = _Vector([], 0)
                        local_t2p_l16_0ee134e0ea_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l16_0ee134e0ea_24)
                    value_27 = value_26
                local_t2p_l17_abcbcd630c_27 = value_27
                _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l15_c11a0aeb31_9.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsArrayLength_63278____083f652b3e(state, value_30)
                local_t2p_l18_8601e4b9fd_31 = value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_33)
                local_t2p_l19_4c1a73dcb3_33 = _roots.bind(_Cell(value_33))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l20_414de710bd_34 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l21_5df930dc86_35 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_37 = local_t2p_l21_5df930dc86_35
                            value_38 = local_t2p_l18_8601e4b9fd_31
                            value_39 = value_37 < value_38
                            value_40 = value_39
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_40:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l20_414de710bd_34 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l22_ac72df1520_41 = _roots.bind(_Cell(value_41))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l23_70c7383ef8_43 = _roots.bind(_Cell(value_43))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                    local_t2p_l24_80c640f929_45 = _roots.bind(_Cell(value_45))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = None
                                    try:
                                        try:
                                            def value_49():
                                                nonlocal local_t2p_l18_8601e4b9fd_31, local_t2p_l20_414de710bd_34, local_t2p_l21_5df930dc86_35
                                                _stmt_stack.append([])
                                                try:
                                                    value_50 = local_t2p_l15_c11a0aeb31_9.get()
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = local_t2p_l21_5df930dc86_35
                                                    value_53 = _Cell(value_52)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetIndex_55767____3b4b9d6a2a(state, value_51, value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    local_t2p_l22_ac72df1520_41.value = value_54
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_55 = local_t2p_l22_ac72df1520_41.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = value_55.tag
                                                    value_57 = value_56 != 7
                                                    if value_57:
                                                        with _roots.heap.statement_context:
                                                            value_58 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                            _stmt_stack[-1].append(value_58)
                                                            raise _Return(value_58)
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_59 = local_t2p_l22_ac72df1520_41.get()
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = _Cell(value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell("scheme")
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    local_t2p_l23_70c7383ef8_43.value = value_62
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_49()
                                        except _Thrown as value_48:
                                            if value_48.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l25_e68f9c066f_62 = _roots.bind(_Cell(value_48.value))
                                                    with _roots.heap.statement_context:
                                                        value_64 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                        _stmt_stack[-1].append(value_64)
                                                        raise _Return(value_64)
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
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l23_70c7383ef8_43.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = value_65.tag
                                    value_67 = value_66 != 4
                                    if value_67:
                                        def value_68():
                                            nonlocal local_t2p_l18_8601e4b9fd_31, local_t2p_l20_414de710bd_34, local_t2p_l21_5df930dc86_35
                                            _stmt_stack.append([])
                                            try:
                                                value_69 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                _stmt_stack[-1].append(value_69)
                                                raise _Return(value_69)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_68()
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
                                    value_70 = None
                                    try:
                                        try:
                                            def value_72():
                                                nonlocal local_t2p_l18_8601e4b9fd_31, local_t2p_l20_414de710bd_34, local_t2p_l21_5df930dc86_35
                                                _stmt_stack.append([])
                                                try:
                                                    value_73 = local_t2p_l22_ac72df1520_41.get()
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell(value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell("privileges")
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                                                    _stmt_stack[-1].append(value_76)
                                                    local_t2p_l24_80c640f929_45.value = value_76
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_72()
                                        except _Thrown as value_71:
                                            if value_71.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l26_3953cfda15_76 = _roots.bind(_Cell(value_71.value))
                                                    try:
                                                        value_78 = local_t2p_l26_3953cfda15_76.get()
                                                        local_t2p_l19_4c1a73dcb3_33.value = value_78
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l20_414de710bd_34 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            else:
                                                raise
                                    except BaseException as value_71:
                                        value_70 = value_71
                                    if not isinstance(value_70, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_70):
                                                pass
                                        except BaseException as value_71:
                                            value_70 = value_71
                                    if value_70 is not None:
                                        raise value_70
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("standard")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_80, value_81)
                                    local_t2p_l27_bbe1d21ecf_82 = value_82
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("secure")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_85, value_86)
                                    local_t2p_l28_fa5f01525c_87 = value_87
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("bypassCSP")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_90, value_91)
                                    local_t2p_l29_4c5d1997b2_92 = value_92
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_94 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("allowServiceWorkers")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_95, value_96)
                                    local_t2p_l30_f4b3324412_97 = value_97
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("supportFetchAPI")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_100, value_101)
                                    local_t2p_l31_c45a39a612_102 = value_102
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("corsEnabled")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_105, value_106)
                                    local_t2p_l32_adacdc6612_107 = value_107
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell("stream")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_110, value_111)
                                    local_t2p_l33_2273933e52_112 = value_112
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_114 = local_t2p_l24_80c640f929_45.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell("codeCache")
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_115, value_116)
                                    local_t2p_l34_ff37ecc8ca_117 = value_117
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l17_abcbcd630c_27
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    _stmt_stack[-1].append(value_120)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_121 = local_t2p_l23_70c7383ef8_43.get()
                                            if value_121.tag != 4:
                                                raise PortableFault(1, None)
                                            value_122 = value_121._read(0)
                                            value_123 = local_t2p_l27_bbe1d21ecf_82
                                            value_124 = local_t2p_l28_fa5f01525c_87
                                            value_125 = local_t2p_l29_4c5d1997b2_92
                                            value_126 = local_t2p_l30_f4b3324412_97
                                            value_127 = local_t2p_l31_c45a39a612_102
                                            value_128 = local_t2p_l32_adacdc6612_107
                                            value_129 = local_t2p_l33_2273933e52_112
                                            value_130 = local_t2p_l34_ff37ecc8ca_117
                                            value_131 = Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(value_122, value_123, value_124, value_125, value_126, value_127, value_128, value_129, value_130)
                                            local_t2p_l35_b2aa569bbd_131 = _roots.bind(_Cell(value_131))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_133 = _roots.keep(local_t2p_l35_b2aa569bbd_131)
                                        value_134 = value_133
                                    value_135 = value_120.capacity
                                    try:
                                        value_120.cells.append(_Cell(value_134))
                                        value_136 = len(value_120.cells)
                                        value_120.capacity = value_135 if value_136 <= value_135 else max(value_136, max(1, value_135 * 2))
                                        if value_120.capacity != value_135:
                                            value_120.owner = object()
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
                                value_137 = local_t2p_l21_5df930dc86_35
                                value_138 = value_137 + 1.0
                                local_t2p_l21_5df930dc86_35 = value_138
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l36_817f2a98e4_138 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_140 = local_t2p_l36_817f2a98e4_138
                            value_141 = local_t2p_l17_abcbcd630c_27
                            if value_141 is None:
                                raise PortableFault(1, None)
                            value_142 = value_141.get()
                            value_143 = len(value_142.cells)
                            value_144 = int(value_143) & ((1 << 64) - 1)
                            value_145 = float(value_144)
                            value_146 = value_140 < value_145
                            value_147 = value_146
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_147:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_148 = local_t2p_l17_abcbcd630c_27
                                    if value_148 is None:
                                        raise PortableFault(1, None)
                                    value_149 = value_148.get()
                                    value_150 = local_t2p_l36_817f2a98e4_138
                                    value_151 = value_150
                                    if math.isnan(value_151):
                                        value_151 = 0
                                    elif math.isinf(value_151):
                                        value_151 = ((1 << 64) - 1) if value_151 > 0 else 0
                                    else:
                                        value_151 = int(value_151)
                                    value_152 = int(value_151) & ((1 << 64) - 1)
                                    if value_152 < 0 or value_152 >= len(value_149.cells):
                                        raise PortableFault(1, None)
                                    value_153 = value_149.cells[value_152].get()
                                    local_t2p_l37_91a9f6584d_153 = _roots.bind(_Cell(value_153))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_155 = local_t2p_l37_91a9f6584d_153.get()
                                    _stmt_stack[-1].append(value_155)
                                    if value_155 is None:
                                        raise PortableFault(1, None)
                                    value_156 = value_155.get()
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, value_158)
                                    value_160 = not (value_159)
                                    if value_160:
                                        def value_161():
                                            nonlocal local_t2p_l18_8601e4b9fd_31, local_t2p_l20_414de710bd_34, local_t2p_l36_817f2a98e4_138
                                            with _roots.heap.statement_context:
                                                value_162 = local_t2p_l37_91a9f6584d_153.get()
                                                _stmt_stack[-1].append(value_162)
                                                if value_162 is None:
                                                    raise PortableFault(1, None)
                                                value_163 = value_162.get()
                                                _stmt_stack[-1].append(value_163)
                                                value_164 = (value_163._fields[0].get() if value_163._addressed & (1 << 0) else value_163._fields[0])
                                                value_165 = "Invalid scheme name '" + value_164
                                                value_166 = value_165 + "'. Scheme names must start with an ASCII letter and contain only ASCII letters, digits, '+', '-', or '.'."
                                                value_167 = _Cell(value_166)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_167)
                                                _stmt_stack[-1].append(value_168)
                                                raise _Return(value_168)
                                        value_161()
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
                                    value_169 = local_t2p_l37_91a9f6584d_153.get()
                                    _stmt_stack[-1].append(value_169)
                                    if value_169 is None:
                                        raise PortableFault(1, None)
                                    value_170 = value_169.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = (value_170._fields[8].get() if value_170._addressed & (1 << 8) else value_170._fields[8])
                                    value_172 = value_171
                                    if value_171:
                                        value_173 = local_t2p_l37_91a9f6584d_153.get()
                                        _stmt_stack[-1].append(value_173)
                                        if value_173 is None:
                                            raise PortableFault(1, None)
                                        value_174 = value_173.get()
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = (value_174._fields[1].get() if value_174._addressed & (1 << 1) else value_174._fields[1])
                                        value_176 = not (value_175)
                                        value_172 = value_176
                                    if value_172:
                                        def value_177():
                                            nonlocal local_t2p_l18_8601e4b9fd_31, local_t2p_l20_414de710bd_34, local_t2p_l36_817f2a98e4_138
                                            with _roots.heap.statement_context:
                                                value_178 = _Cell("Code cache can only be enabled when the custom scheme is registered as standard scheme.")
                                                _stmt_stack[-1].append(value_178)
                                                value_179 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_178)
                                                _stmt_stack[-1].append(value_179)
                                                raise _Return(value_179)
                                        value_177()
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
                                value_180 = local_t2p_l36_817f2a98e4_138
                                value_181 = value_180 + 1.0
                                local_t2p_l36_817f2a98e4_138 = value_181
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
                with _roots.heap.scope_context:
                    try:
                        value_182 = _Vector([], 0)
                        local_t2p_l38_1ba6fabe56_182 = _roots.bind(_Cell(value_182))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_184 = _roots.keep(local_t2p_l38_1ba6fabe56_182)
                    value_185 = value_184
                local_t2p_l39_f5e4bdac94_185 = value_185
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_185)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l40_8779ef86a9_186 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_188 = local_t2p_l40_8779ef86a9_186
                            value_189 = local_t2p_l17_abcbcd630c_27
                            if value_189 is None:
                                raise PortableFault(1, None)
                            value_190 = value_189.get()
                            value_191 = len(value_190.cells)
                            value_192 = int(value_191) & ((1 << 64) - 1)
                            value_193 = float(value_192)
                            value_194 = value_188 < value_193
                            value_195 = value_194
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_195:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_196 = local_t2p_l17_abcbcd630c_27
                                if value_196 is None:
                                    raise PortableFault(1, None)
                                value_197 = value_196.get()
                                _stmt_stack[-1].append(value_197)
                                value_198 = local_t2p_l40_8779ef86a9_186
                                value_199 = value_198
                                if math.isnan(value_199):
                                    value_199 = 0
                                elif math.isinf(value_199):
                                    value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                                else:
                                    value_199 = int(value_199)
                                value_200 = int(value_199) & ((1 << 64) - 1)
                                if value_200 < 0 or value_200 >= len(value_197.cells):
                                    raise PortableFault(1, None)
                                value_201 = value_197.cells[value_200].get()
                                _stmt_stack[-1].append(value_201)
                                if value_201 is None:
                                    raise PortableFault(1, None)
                                value_202 = value_201.get()
                                _stmt_stack[-1].append(value_202)
                                value_203 = (value_202._fields[1].get() if value_202._addressed & (1 << 1) else value_202._fields[1])
                                if value_203:
                                    with _roots.heap.statement_context:
                                        value_204 = local_t2p_l39_f5e4bdac94_185
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = local_t2p_l17_abcbcd630c_27
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = local_t2p_l40_8779ef86a9_186
                                        value_209 = value_208
                                        if math.isnan(value_209):
                                            value_209 = 0
                                        elif math.isinf(value_209):
                                            value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                                        else:
                                            value_209 = int(value_209)
                                        value_210 = int(value_209) & ((1 << 64) - 1)
                                        if value_210 < 0 or value_210 >= len(value_207.cells):
                                            raise PortableFault(1, None)
                                        value_211 = value_207.cells[value_210].get()
                                        _stmt_stack[-1].append(value_211)
                                        if value_211 is None:
                                            raise PortableFault(1, None)
                                        value_212 = value_211.get()
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = (value_212._fields[0].get() if value_212._addressed & (1 << 0) else value_212._fields[0])
                                        value_214 = value_205.capacity
                                        try:
                                            value_205.cells.append(_Cell(value_213))
                                            value_215 = len(value_205.cells)
                                            value_205.capacity = value_214 if value_215 <= value_214 else max(value_215, max(1, value_214 * 2))
                                            if value_205.capacity != value_214:
                                                value_205.owner = object()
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
                                value_216 = local_t2p_l40_8779ef86a9_186
                                value_217 = value_216 + 1.0
                                local_t2p_l40_8779ef86a9_186 = value_217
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
                value_218 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_221 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_221)
                if value_221 is None:
                    raise PortableFault(1, None)
                value_222 = value_221.get()
                _stmt_stack[-1].append(value_222)
                value_223 = (value_222._fields[6].get() if value_222._addressed & (1 << 6) else value_222._fields[6])
                _stmt_stack[-1].append(value_223)
                if value_223 is None:
                    raise PortableFault(1, None)
                value_224 = value_223.get()
                _stmt_stack[-1].append(value_224)
                value_225 = (value_224._fields[1].get() if value_224._addressed & (1 << 1) else value_224._fields[1])
                _stmt_stack[-1].append(value_225)
                value_226 = local_t2p_l17_abcbcd630c_27
                if value_225 is None:
                    raise PortableFault(1, None)
                value_227 = value_225.invoke(value_226)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_228 = local_t2p_l13_7c5e0b83ce_0.get()
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_229)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l41_2e65edf862_230 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_232 = local_t2p_l41_2e65edf862_230
                            value_233 = local_t2p_l39_f5e4bdac94_185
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
                            _stmt_stack.append([])
                            try:
                                value_240 = local_t2p_l13_7c5e0b83ce_0.get()
                                _stmt_stack[-1].append(value_240)
                                if value_240 is None:
                                    raise PortableFault(1, None)
                                value_241 = value_240.get()
                                _stmt_stack[-1].append(value_241)
                                value_242 = (value_241._fields[8].get() if value_241._addressed & (1 << 8) else value_241._fields[8])
                                _stmt_stack[-1].append(value_242)
                                if value_242 is None:
                                    raise PortableFault(1, None)
                                value_243 = value_242.get()
                                _stmt_stack[-1].append(value_243)
                                value_244 = local_t2p_l39_f5e4bdac94_185
                                if value_244 is None:
                                    raise PortableFault(1, None)
                                value_245 = value_244.get()
                                _stmt_stack[-1].append(value_245)
                                value_246 = local_t2p_l41_2e65edf862_230
                                value_247 = value_246
                                if math.isnan(value_247):
                                    value_247 = 0
                                elif math.isinf(value_247):
                                    value_247 = ((1 << 64) - 1) if value_247 > 0 else 0
                                else:
                                    value_247 = int(value_247)
                                value_248 = int(value_247) & ((1 << 64) - 1)
                                if value_248 < 0 or value_248 >= len(value_245.cells):
                                    raise PortableFault(1, None)
                                value_249 = value_245.cells[value_248].get()
                                value_250 = value_243.capacity
                                try:
                                    value_243.cells.append(_Cell(value_249))
                                    value_251 = len(value_243.cells)
                                    value_243.capacity = value_250 if value_251 <= value_250 else max(value_251, max(1, value_250 * 2))
                                    if value_243.capacity != value_250:
                                        value_243.owner = object()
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
                                value_252 = local_t2p_l41_2e65edf862_230
                                value_253 = value_252 + 1.0
                                local_t2p_l41_2e65edf862_230 = value_253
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
                value_254 = local_t2p_l20_414de710bd_34
                if value_254:
                    _stmt_stack.append([])
                    try:
                        value_255 = local_t2p_l19_4c1a73dcb3_33.get()
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrow_114177____743a5d45f6(state, value_256)
                        _stmt_stack[-1].append(value_257)
                        raise _Return(value_257)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_258)
                raise _Return(value_258)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69 = False
def fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, local_t2p_l42_cf6373f4d7_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69"
    global _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69 = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = _Cell("http")
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("https")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("file")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_4, value_7, value_10], 3))
                        local_t2p_l43_afdf41e8b9_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l43_afdf41e8b9_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l44_98e87f3811_16 = value_16
                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l44_98e87f3811_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("includes")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l44_98e87f3811_16
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l42_cf6373f4d7_0.get()
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_26], 1)
                        local_t2p_l45_43479e4ff3_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l45_43479e4ff3_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("[\"http\",\"https\",\"file\"].includes")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = False
def fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c"
    global _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c, unit_232313f05355, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = True
    with state._heap.frame(state, (local_t2p_l46_1d7e83e9bb_0, local_t2p_l47_e24738c294_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l46_1d7e83e9bb_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l48_6e13c3f6c3_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l48_6e13c3f6c3_5
                            value_8 = local_t2p_l46_1d7e83e9bb_0.get()
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = (value_9._fields[9].get() if value_9._addressed & (1 << 9) else value_9._fields[9])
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
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l46_1d7e83e9bb_0.get()
                                _stmt_stack[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _stmt_stack[-1].append(value_18)
                                value_19 = (value_18._fields[9].get() if value_18._addressed & (1 << 9) else value_18._fields[9])
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l48_6e13c3f6c3_5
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
                                _stmt_stack[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l47_e24738c294_1.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_27, value_29)
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l46_1d7e83e9bb_0.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = (value_32._fields[9].get() if value_32._addressed & (1 << 9) else value_32._fields[9])
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l48_6e13c3f6c3_5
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
                                        _roots.operands[0].append(value_38)
                                        return value_38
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
                                value_39 = local_t2p_l48_6e13c3f6c3_5
                                value_40 = value_39 + 1.0
                                local_t2p_l48_6e13c3f6c3_5 = value_40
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
                value_41 = _Cell("Illegal invocation: Function must be called on an object of type Protocol")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_41)
                _stmt_stack[-1].append(value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_43)
                        with _roots.heap.scope_context:
                            try:
                                value_44 = _Vector([], 0)
                                local_t2p_l49_dfa465f779_44 = _roots.bind(_Cell(value_44))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = _roots.keep(local_t2p_l49_dfa465f779_44)
                            value_47 = value_46
                        value_48 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_43, value_47))
                        local_t2p_l50_a93244f920_48 = _roots.bind(_Cell(value_48))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l50_a93244f920_48)
                    value_51 = value_50
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2) -> float:
    "Generated function: fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5"
    with state._heap.frame(state, (local_t2p_l51_495981ac44_0, local_t2p_l52_4223434bf1_1, local_t2p_l53_5fc9cb59f5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l54_0591951947_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l54_0591951947_3
                            value_6 = local_t2p_l51_495981ac44_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_5 < value_12
                            value_14 = value_13
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_15 = local_t2p_l51_495981ac44_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l54_0591951947_3
                                    value_20 = value_19
                                    if math.isnan(value_20):
                                        value_20 = 0
                                    elif math.isinf(value_20):
                                        value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                    else:
                                        value_20 = int(value_20)
                                    value_21 = int(value_20) & ((1 << 64) - 1)
                                    if value_21 < 0 or value_21 >= len(value_18.cells):
                                        raise PortableFault(1, None)
                                    value_22 = value_18.cells[value_21].get()
                                    local_t2p_l55_88de113ff7_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l55_88de113ff7_22)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l55_88de113ff7_22
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    value_27 = local_t2p_l52_4223434bf1_1.get()
                                    value_28 = value_26 == value_27
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l55_88de113ff7_22
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                        value_33 = local_t2p_l53_5fc9cb59f5_2.get()
                                        value_34 = value_32 == value_33
                                        value_29 = value_34
                                    if value_29:
                                        def value_35():
                                            nonlocal local_t2p_l54_0591951947_3
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l54_0591951947_3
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
                                value_37 = local_t2p_l54_0591951947_3
                                value_38 = value_37 + 1.0
                                local_t2p_l54_0591951947_3 = value_38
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
                value_39 = -(1.0)
                return value_39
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

_linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b = False
def fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b"
    global _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b, unit_232313f05355, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b = True
    with state._heap.frame(state, (local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l57_b6d032597d_1.get()
                value_6 = value_5 == "registerProtocol"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l57_b6d032597d_1.get()
                    value_9 = value_8 == "interceptProtocol"
                    value_7 = value_9
                local_t2p_l60_9f8a8b22eb_9 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l57_b6d032597d_1.get()
                value_12 = value_11 == "unregisterProtocol"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l57_b6d032597d_1.get()
                    value_15 = value_14 == "uninterceptProtocol"
                    value_13 = value_15
                local_t2p_l61_2f58a2b6a6_15 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l57_b6d032597d_1.get()
                value_18 = value_17 == "isProtocolRegistered"
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l57_b6d032597d_1.get()
                    value_21 = value_20 == "isProtocolIntercepted"
                    value_19 = value_21
                local_t2p_l62_b3013a9588_21 = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l60_9f8a8b22eb_9
                value_24 = not (value_23)
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l61_2f58a2b6a6_15
                    value_27 = not (value_26)
                    value_25 = value_27
                value_28 = value_25
                if value_25:
                    value_29 = local_t2p_l62_b3013a9588_21
                    value_30 = not (value_29)
                    value_28 = value_30
                value_31 = value_28
                if value_28:
                    value_32 = local_t2p_l57_b6d032597d_1.get()
                    value_33 = value_32 != "getSource"
                    value_31 = value_33
                value_34 = value_31
                if value_31:
                    value_35 = local_t2p_l57_b6d032597d_1.get()
                    value_36 = value_35 != "unregisterSource"
                    value_34 = value_36
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l57_b6d032597d_1.get()
                        value_38 = "t2p: Electron protocol." + value_37
                        value_39 = value_38 + " needs its source/native protocol"
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_40)
                        _stmt_stack[-1].append(value_41)
                        _roots.operands[0].append(value_41)
                        return value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_42)
                local_t2p_l63_db453540ac_42 = _roots.bind(_Cell(value_42))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l60_9f8a8b22eb_9
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l59_1390630493_3.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(1.0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l63_db453540ac_42.value = value_48
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l63_db453540ac_42.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsIsCallable_102449____a62bb6f76d(state, value_50)
                        value_52 = not (value_51)
                        if value_52:
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l63_db453540ac_42.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = value_53.tag
                                value_55 = value_54 == 4
                                if value_55:
                                    value_57 = local_t2p_l63_db453540ac_42.get()
                                    _stmt_stack[-1].append(value_57)
                                    if value_57.tag != 4:
                                        raise PortableFault(1, None)
                                    value_58 = value_57._read(0)
                                    value_56 = value_58
                                else:
                                    value_59 = local_t2p_l63_db453540ac_42.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = value_59.tag
                                    value_61 = value_60 == 0
                                    if value_61:
                                        value_62 = "undefined"
                                    else:
                                        value_63 = local_t2p_l63_db453540ac_42.get()
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = value_63.tag
                                        value_65 = value_64 == 1
                                        if value_65:
                                            value_66 = "null"
                                        else:
                                            value_66 = ""
                                        value_62 = value_66
                                    value_56 = value_62
                                value_67 = "Error processing argument at index 1, conversion failure from " + value_56
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_68)
                                _stmt_stack[-1].append(value_69)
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
                value_70 = local_t2p_l59_1390630493_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(0.0)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(False)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_74, value_75)
                local_t2p_l64_adcd6ff785_76 = value_76
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_78 = local_t2p_l56_3eec12e389_0.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l58_6c79e4146d_2.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_79, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l65_f9c133897b_82 = value_82
                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l57_b6d032597d_1.get()
                value_85 = value_84 == "interceptProtocol"
                value_86 = value_85
                if not value_85:
                    value_87 = local_t2p_l57_b6d032597d_1.get()
                    value_88 = value_87 == "isProtocolIntercepted"
                    value_86 = value_88
                value_89 = value_86
                if not value_86:
                    value_90 = local_t2p_l57_b6d032597d_1.get()
                    value_91 = value_90 == "uninterceptProtocol"
                    value_89 = value_91
                local_t2p_l66_5e235f308e_91 = value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_93 = local_t2p_l65_f9c133897b_82
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l64_adcd6ff785_76
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l66_5e235f308e_91
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_94, value_96, value_98)
                local_t2p_l67_c324e1f797_99 = value_99
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l57_b6d032597d_1.get()
                value_102 = value_101 == "getSource"
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_103)
                        _roots.operands[0].append(value_103)
                        return value_103
                    except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l57_b6d032597d_1.get()
                value_105 = value_104 == "unregisterSource"
                if value_105:
                    _stmt_stack.append([])
                    try:
                        value_106 = _Cell(False)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_106)
                        _stmt_stack[-1].append(value_107)
                        _roots.operands[0].append(value_107)
                        return value_107
                    except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l62_b3013a9588_21
                if value_108:
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l67_c324e1f797_99
                        value_110 = value_109 >= 0.0
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_111)
                        _stmt_stack[-1].append(value_112)
                        _roots.operands[0].append(value_112)
                        return value_112
                    except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l60_9f8a8b22eb_9
                if value_113:
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l67_c324e1f797_99
                        value_115 = value_114 >= 0.0
                        if value_115:
                            _stmt_stack.append([])
                            try:
                                value_116 = _Cell(False)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_116)
                                _stmt_stack[-1].append(value_117)
                                _roots.operands[0].append(value_117)
                                return value_117
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_118 = local_t2p_l65_f9c133897b_82
                        if value_118 is None:
                            raise PortableFault(1, None)
                        value_119 = value_118.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                        _stmt_stack[-1].append(value_120)
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120.get()
                        _stmt_stack[-1].append(value_121)
                        with _roots.heap.scope_context:
                            try:
                                value_122 = local_t2p_l64_adcd6ff785_76
                                value_123 = local_t2p_l66_5e235f308e_91
                                value_124 = local_t2p_l63_db453540ac_42.get()
                                value_125 = Type_t2p_rt_electron_protocol_ts_Handler_1246_38f2bb8834(value_122, value_123, value_124)
                                local_t2p_l68_7c1e8a52bd_125 = _roots.bind(_Cell(value_125))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_127 = _roots.keep(local_t2p_l68_7c1e8a52bd_125)
                            value_128 = value_127
                        value_129 = value_121.capacity
                        try:
                            value_121.cells.append(_Cell(value_128))
                            value_130 = len(value_121.cells)
                            value_121.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                            if value_121.capacity != value_129:
                                value_121.owner = object()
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
                        value_131 = _Cell(True)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_131)
                        _stmt_stack[-1].append(value_132)
                        _roots.operands[0].append(value_132)
                        return value_132
                    except (_Return, _Thrown) as _stmt_error:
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
                value_133 = local_t2p_l67_c324e1f797_99
                value_134 = value_133 < 0.0
                if value_134:
                    _stmt_stack.append([])
                    try:
                        value_135 = _Cell(False)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_135)
                        _stmt_stack[-1].append(value_136)
                        _roots.operands[0].append(value_136)
                        return value_136
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = _Vector([], 0)
                        local_t2p_l69_b7c6e616fa_137 = _roots.bind(_Cell(value_137))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = _roots.keep(local_t2p_l69_b7c6e616fa_137)
                    value_140 = value_139
                local_t2p_l70_df915044d4_140 = value_140
                _roots.scopes[-1].append(local_t2p_l70_df915044d4_140)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l71_410ee583b3_141 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_143 = local_t2p_l71_410ee583b3_141
                            value_144 = local_t2p_l65_f9c133897b_82
                            if value_144 is None:
                                raise PortableFault(1, None)
                            value_145 = value_144.get()
                            value_146 = (value_145._fields[1].get() if value_145._addressed & (1 << 1) else value_145._fields[1])
                            if value_146 is None:
                                raise PortableFault(1, None)
                            value_147 = value_146.get()
                            value_148 = len(value_147.cells)
                            value_149 = int(value_148) & ((1 << 64) - 1)
                            value_150 = float(value_149)
                            value_151 = value_143 < value_150
                            value_152 = value_151
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_152:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_153 = local_t2p_l71_410ee583b3_141
                                value_154 = local_t2p_l67_c324e1f797_99
                                value_155 = value_153 != value_154
                                if value_155:
                                    with _roots.heap.statement_context:
                                        value_156 = local_t2p_l70_df915044d4_140
                                        if value_156 is None:
                                            raise PortableFault(1, None)
                                        value_157 = value_156.get()
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = local_t2p_l65_f9c133897b_82
                                        if value_158 is None:
                                            raise PortableFault(1, None)
                                        value_159 = value_158.get()
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                                        _stmt_stack[-1].append(value_160)
                                        if value_160 is None:
                                            raise PortableFault(1, None)
                                        value_161 = value_160.get()
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = local_t2p_l71_410ee583b3_141
                                        value_163 = value_162
                                        if math.isnan(value_163):
                                            value_163 = 0
                                        elif math.isinf(value_163):
                                            value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                                        else:
                                            value_163 = int(value_163)
                                        value_164 = int(value_163) & ((1 << 64) - 1)
                                        if value_164 < 0 or value_164 >= len(value_161.cells):
                                            raise PortableFault(1, None)
                                        value_165 = value_161.cells[value_164].get()
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = value_157.capacity
                                        try:
                                            value_157.cells.append(_Cell(value_165))
                                            value_167 = len(value_157.cells)
                                            value_157.capacity = value_166 if value_167 <= value_166 else max(value_167, max(1, value_166 * 2))
                                            if value_157.capacity != value_166:
                                                value_157.owner = object()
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
                                value_168 = local_t2p_l71_410ee583b3_141
                                value_169 = value_168 + 1.0
                                local_t2p_l71_410ee583b3_141 = value_169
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
                value_170 = None
                try:
                    value_172 = local_t2p_l65_f9c133897b_82
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172.get()
                    value_171 = value_173
                except PortableFault as value_174:
                    value_170 = value_174
                    value_171 = None
                value_175 = local_t2p_l70_df915044d4_140
                if value_170 is not None:
                    raise value_170
                value_171._cell(1).value = value_175
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_176 = _Cell(True)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_176)
                _stmt_stack[-1].append(value_177)
                _roots.operands[0].append(value_177)
                return value_177
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2 = False
def fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2"
    global _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2, unit_232313f05355, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2 = True
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l73_0c46b7f83c_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l76_7abea40ec6_9 = value_9
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l76_7abea40ec6_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("call")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l77_93acd82ba8_14 = value_14
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l77_93acd82ba8_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l76_7abea40ec6_9
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = local_t2p_l72_8a8b358134_0.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l74_dfd2936577_2.get()
                        value_23 = _Cell(value_22)
                        value_24 = _Vector([value_21, value_23], 2)
                        local_t2p_l78_74f2c69a00_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l78_74f2c69a00_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l75_8904cfc5f1_3.get()
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_28, value_30, value_31)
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

_linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf = False
def fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, local_t2p_l79_e582939d8a_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_resultError__66579973cf"
    global _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf = True
    with state._heap.frame(state, (local_t2p_l79_e582939d8a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_2)
                local_t2p_l80_57d75c6e32_2 = value_2
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l80_57d75c6e32_2
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("error")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l79_e582939d8a_0.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_5, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l80_57d75c6e32_2
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723 = False
def fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723"
    global _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723, unit_ac2a4879f67a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723 = True
    with state._heap.frame(state, (local_t2p_l81_ac80d6242e_0, local_t2p_l82_620cd159b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Protocol.handler")
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l81_ac80d6242e_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l82_620cd159b2_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _Cell(value_9)
                        value_11 = capture1.get()
                        value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                        value_13 = _Cell(value_12)
                        return value_8(value_10, value_13)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222), (state, capture0, capture1,))
                value_14 = _roots.keep(value_8(value_5, value_7))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_3, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l83_8862fa430a_16 = value_16
                _roots.scopes[-1].append(local_t2p_l83_8862fa430a_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l83_8862fa430a_16
                value_19 = value_18.tag
                value_20 = value_19 == 7
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = None
                        try:
                            value_23 = local_t2p_l83_8862fa430a_16
                            if value_23.tag != 7:
                                raise PortableFault(1, None)
                            value_24 = value_23._read(0)
                            _stmt_stack[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _stmt_stack[-1].append(value_25)
                            value_22 = value_25
                        except PortableFault as value_26:
                            value_21 = value_26
                            value_22 = None
                        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_fbbfe7cbc9(state)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("prototype")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        if value_21 is not None:
                            raise value_21
                        value_22._cell(0).value = value_30
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l83_8862fa430a_16
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9 = False
def fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9"
    global _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9 = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2, local_t2p_l87_b8501ed3b0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l84_b80febd6a6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l87_b8501ed3b0_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l88_53a4f681e3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l88_53a4f681e3_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, value_14)
                local_t2p_l89_8ab40717a2_15 = value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l85_d19e62c43f_1.get()
                value_18 = value_17 == "handle"
                if value_18:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_19 = local_t2p_l86_e42fdd540d_2.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l89_8ab40717a2_15
                            if value_21:
                                value_22 = "interceptProtocol"
                            else:
                                value_22 = "registerProtocol"
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_23)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l90_7eadb0def4_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l90_7eadb0def4_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("call")
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                            _stmt_stack[-1].append(value_29)
                            local_t2p_l91_73f9084c56_29 = value_29
                            _roots.scopes[-1].append(local_t2p_l91_73f9084c56_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l84_b80febd6a6_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l87_b8501ed3b0_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(1.0)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, value_32, value_37)
                            _stmt_stack[-1].append(value_38)
                            local_t2p_l92_887e886a3b_38 = value_38
                            _roots.scopes[-1].append(local_t2p_l92_887e886a3b_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l91_73f9084c56_29
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l90_7eadb0def4_24
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = local_t2p_l86_e42fdd540d_2.get()
                                    value_45 = _Cell(value_44)
                                    value_46 = local_t2p_l88_53a4f681e3_11
                                    value_47 = _Cell(value_46)
                                    value_48 = local_t2p_l92_887e886a3b_38
                                    value_49 = _Cell(value_48)
                                    value_50 = _Vector([value_45, value_47, value_49], 3)
                                    local_t2p_l93_bae8f70828_50 = _roots.bind(_Cell(value_50))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_52 = _roots.keep(local_t2p_l93_bae8f70828_50)
                                value_53 = value_52
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_41, value_43, value_54, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                            value_60 = not (value_59)
                            if value_60:
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l88_53a4f681e3_11
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_62)
                                    value_64 = "Failed to register protocol: " + value_63
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_65)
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
                            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_67)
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
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l85_d19e62c43f_1.get()
                value_69 = value_68 == "unhandle"
                if value_69:
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l86_e42fdd540d_2.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l89_8ab40717a2_15
                        if value_72:
                            value_73 = "uninterceptProtocol"
                        else:
                            value_73 = "unregisterProtocol"
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l88_53a4f681e3_11
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                        _stmt_stack[-1].append(value_77)
                        value_78 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_71, value_74, value_76, value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                        value_81 = not (value_80)
                        value_82 = value_81
                        if value_81:
                            value_83 = local_t2p_l86_e42fdd540d_2.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell("unregisterSource")
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l86_e42fdd540d_2.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            with _roots.heap.scope_context:
                                try:
                                    value_90 = local_t2p_l88_53a4f681e3_11
                                    value_91 = _Cell(value_90)
                                    value_92 = _Vector([value_91], 1)
                                    local_t2p_l94_457d2acd90_92 = _roots.bind(_Cell(value_92))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = _roots.keep(local_t2p_l94_457d2acd90_92)
                                value_95 = value_94
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell("this.unregisterSource")
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(True)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_87, value_89, value_96, value_97, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                            value_102 = not (value_101)
                            value_82 = value_102
                        if value_82:
                            _stmt_stack.append([])
                            try:
                                value_103 = local_t2p_l88_53a4f681e3_11
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_104)
                                value_106 = "Failed to unhandle protocol: " + value_105
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_107)
                                _stmt_stack[-1].append(value_108)
                                _roots.operands[0].append(value_108)
                                return value_108
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_109)
                        _roots.operands[0].append(value_109)
                        return value_109
                    except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l86_e42fdd540d_2.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l89_8ab40717a2_15
                if value_112:
                    value_113 = "isProtocolIntercepted"
                else:
                    value_113 = "isProtocolRegistered"
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l88_53a4f681e3_11
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                _stmt_stack[-1].append(value_117)
                value_118 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_111, value_114, value_116, value_117)
                _stmt_stack[-1].append(value_118)
                local_t2p_l95_83189293b8_118 = value_118
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l95_83189293b8_118
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_121)
                if value_122:
                    value_124 = local_t2p_l95_83189293b8_118
                    value_123 = value_124
                else:
                    value_125 = local_t2p_l86_e42fdd540d_2.get()
                    _stmt_stack[-1].append(value_125)
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = _Cell("getSource")
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = _Cell(value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = local_t2p_l86_e42fdd540d_2.get()
                    _stmt_stack[-1].append(value_130)
                    value_131 = _Cell(value_130)
                    _stmt_stack[-1].append(value_131)
                    with _roots.heap.scope_context:
                        try:
                            value_132 = local_t2p_l88_53a4f681e3_11
                            value_133 = _Cell(value_132)
                            value_134 = _Vector([value_133], 1)
                            local_t2p_l96_15cb31a92e_134 = _roots.bind(_Cell(value_134))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_136 = _roots.keep(local_t2p_l96_15cb31a92e_134)
                        value_137 = value_136
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = _Cell("this.getSource")
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(True)
                    _stmt_stack[-1].append(value_140)
                    value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_129, value_131, value_138, value_139, value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                    _stmt_stack[-1].append(value_143)
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_142, value_144)
                    value_146 = not (value_145)
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_147)
                    _stmt_stack[-1].append(value_148)
                    value_123 = value_148
                _roots.operands[0].append(value_123)
                return value_123
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a = False
def fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a"
    global _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a, unit_1827dcb0993c, unit_6ec0dbd18efc, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a = True
    with state._heap.frame(state, (local_t2p_l97_710aa6b62f_0, local_t2p_l98_fb80d8a83a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l99_92f082e013_3 = value_3
                _roots.scopes[-1].append(local_t2p_l99_92f082e013_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l100_b145b592de_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l100_b145b592de_4
                            value_7 = local_t2p_l99_92f082e013_3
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
                                value_14 = local_t2p_l99_92f082e013_3
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l100_b145b592de_4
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
                                value_22 = local_t2p_l97_710aa6b62f_0.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l99_92f082e013_3
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = local_t2p_l100_b145b592de_4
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
                                        value_31 = local_t2p_l98_fb80d8a83a_1.get()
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
                                value_34 = local_t2p_l100_b145b592de_4
                                value_35 = value_34 + 1.0
                                local_t2p_l100_b145b592de_4 = value_35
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
                value_36 = local_t2p_l97_710aa6b62f_0.get()
                value_37 = "t2p: protocol native metadata absent: " + value_36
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

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b, unit_1827dcb0993c, unit_232313f05355, unit_3d0c4d3b503e, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d0555a11aee2, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b = True
    with state._heap.frame(state, (local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_4)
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
                local_t2p_l103_c6600a5705_11 = value_11
                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l103_c6600a5705_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l104_7e36effbcb_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                _stmt_stack[-1].append(value_21)
                local_t2p_l105_94afa48e74_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l104_7e36effbcb_19.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_24, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l106_ce297db04e_29 = value_29
                _roots.scopes[-1].append(local_t2p_l106_ce297db04e_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_31 = local_t2p_l105_94afa48e74_21.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l106_ce297db04e_29
                        value_33 = local_t2p_l104_7e36effbcb_19.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l102_cfdbf1cea5_1.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l101_11840e347f_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l102_cfdbf1cea5_1.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = _Vector([], 0)
                                local_t2p_l107_4e12ac27c8_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l107_4e12ac27c8_41)
                            value_44 = value_43
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_45 = local_t2p_l106_ce297db04e_29
                                        def value_46():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_47 = _Vector([], 0)
                                                    local_t2p_l108_d9cd7b3475_47 = _roots.bind(_Cell(value_47))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_49 = _roots.keep(local_t2p_l108_d9cd7b3475_47)
                                                value_50 = value_49
                                            return value_50
                                        value_51 = _roots.keep(value_46())
                                        value_52 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_45, value_51))
                                        local_t2p_l109_9cb708f1bd_52 = _roots.bind(_Cell(value_52))
                                    value_54 = _roots.keep(local_t2p_l109_9cb708f1bd_52)
                                    value_55 = value_54
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _roots.keep(_Vector([value_56], 1))
                                local_t2p_l110_ea352cdc7a_57 = _roots.bind(_Cell(value_57))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_59 = _roots.keep(local_t2p_l110_ea352cdc7a_57)
                            value_60 = value_59
                        value_61 = local_t2p_l106_ce297db04e_29
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        def value_63(capture0):
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, capture0)
                            def clone():
                                value_64 = capture0.get()
                                value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                                value_66 = _Cell(value_65)
                                return value_63(value_66)
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7), (state, capture0,))
                        value_67 = _roots.keep(value_63(value_62))
                        value_68 = _roots.keep(Type_t2p_rt_electron_protocol_ts_JsElectronPr_16f8162889(value_31, value_32, value_33, value_34, value_35, value_36, value_37, value_40, value_44, value_60, value_67, True))
                        local_t2p_l111_90fcc95819_68 = _roots.bind(_Cell(value_68))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l111_90fcc95819_68)
                    value_71 = value_70
                local_t2p_l112_d2555c70f0_71 = _roots.bind(_Cell(value_71))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = None
                try:
                    value_75 = local_t2p_l112_d2555c70f0_71.get()
                    _stmt_stack[-1].append(value_75)
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75.get()
                    _stmt_stack[-1].append(value_76)
                    value_74 = value_76
                except PortableFault as value_77:
                    value_73 = value_77
                    value_74 = None
                value_78 = local_t2p_l106_ce297db04e_29
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l112_d2555c70f0_71.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                def value_82(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, capture0, capture1)
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        return value_82(value_85, value_87)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3), (state, capture0, capture1,))
                value_88 = _roots.keep(value_82(value_79, value_81))
                if value_73 is not None:
                    raise value_73
                value_74._cell(10).value = value_88
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l106_ce297db04e_29
                value_90 = value_89.tag
                value_91 = value_90 == 7
                if value_91:
                    try:
                        value_92 = None
                        try:
                            value_94 = local_t2p_l106_ce297db04e_29
                            if value_94.tag != 7:
                                raise PortableFault(1, None)
                            value_95 = value_94._read(0)
                            if value_95 is None:
                                raise PortableFault(1, None)
                            value_96 = value_95.get()
                            value_93 = value_96
                        except PortableFault as value_97:
                            value_92 = value_97
                            value_93 = None
                        if value_92 is not None:
                            raise value_92
                        value_93._cell(9).value = True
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
                value_98 = _Cell("Protocol.base.constructor")
                _stmt_stack[-1].append(value_98)
                def value_99():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_99()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa), (state, ))
                value_100 = _roots.keep(value_99())
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_98, value_101)
                _stmt_stack[-1].append(value_102)
                local_t2p_l113_2af19f2002_102 = value_102
                _roots.scopes[-1].append(local_t2p_l113_2af19f2002_102)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_104 = local_t2p_l103_c6600a5705_11
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("constructor")
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l113_2af19f2002_102
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(False)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(True)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_105, value_106, value_108, value_109, value_110, value_111)
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = local_t2p_l113_2af19f2002_102
                value_114 = value_113.tag
                value_115 = value_114 == 7
                if value_115:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l114_c1b047f1d0_115 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_117 = local_t2p_l114_c1b047f1d0_115
                                    value_118 = local_t2p_l113_2af19f2002_102
                                    if value_118.tag != 7:
                                        raise PortableFault(1, None)
                                    value_119 = value_118._read(0)
                                    if value_119 is None:
                                        raise PortableFault(1, None)
                                    value_120 = value_119.get()
                                    value_121 = (value_120._fields[3].get() if value_120._addressed & (1 << 3) else value_120._fields[3])
                                    if value_121 is None:
                                        raise PortableFault(1, None)
                                    value_122 = value_121.get()
                                    value_123 = len(value_122.cells)
                                    value_124 = int(value_123) & ((1 << 64) - 1)
                                    value_125 = float(value_124)
                                    value_126 = value_117 < value_125
                                    value_127 = value_126
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_127:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_128 = local_t2p_l113_2af19f2002_102
                                            if value_128.tag != 7:
                                                raise PortableFault(1, None)
                                            value_129 = value_128._read(0)
                                            if value_129 is None:
                                                raise PortableFault(1, None)
                                            value_130 = value_129.get()
                                            value_131 = (value_130._fields[3].get() if value_130._addressed & (1 << 3) else value_130._fields[3])
                                            if value_131 is None:
                                                raise PortableFault(1, None)
                                            value_132 = value_131.get()
                                            value_133 = local_t2p_l114_c1b047f1d0_115
                                            value_134 = value_133
                                            if math.isnan(value_134):
                                                value_134 = 0
                                            elif math.isinf(value_134):
                                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                            else:
                                                value_134 = int(value_134)
                                            value_135 = int(value_134) & ((1 << 64) - 1)
                                            if value_135 < 0 or value_135 >= len(value_132.cells):
                                                raise PortableFault(1, None)
                                            value_136 = value_132.cells[value_135].get()
                                            local_t2p_l115_7d3eede67d_136 = _roots.bind(_Cell(value_136))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_138 = local_t2p_l115_7d3eede67d_136.get()
                                            if value_138 is None:
                                                raise PortableFault(1, None)
                                            value_139 = value_138.get()
                                            value_140 = (value_139._fields[0].get() if value_139._addressed & (1 << 0) else value_139._fields[0])
                                            local_t2p_l116_1b5eaeac14_140 = value_140
                                            _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_140)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_142 = local_t2p_l116_1b5eaeac14_140
                                            value_143 = value_142.tag
                                            value_144 = value_143 == 4
                                            value_145 = value_144
                                            if value_144:
                                                value_146 = local_t2p_l116_1b5eaeac14_140
                                                if value_146.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_147 = value_146._read(0)
                                                value_148 = value_147 == "prototype"
                                                value_145 = value_148
                                            if value_145:
                                                def value_149():
                                                    nonlocal local_t2p_l114_c1b047f1d0_115
                                                    try:
                                                        value_150 = None
                                                        try:
                                                            value_152 = local_t2p_l115_7d3eede67d_136.get()
                                                            if value_152 is None:
                                                                raise PortableFault(1, None)
                                                            value_153 = value_152.get()
                                                            value_151 = value_153
                                                        except PortableFault as value_154:
                                                            value_150 = value_154
                                                            value_151 = None
                                                        if value_150 is not None:
                                                            raise value_150
                                                        value_151._cell(8).value = "native Protocol ancestor prototype needs its template protocol"
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_149()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_155 = local_t2p_l114_c1b047f1d0_115
                                        value_156 = value_155 + 1.0
                                        local_t2p_l114_c1b047f1d0_115 = value_156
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
                value_157 = None
                try:
                    value_159 = local_t2p_l112_d2555c70f0_71.get()
                    _stmt_stack[-1].append(value_159)
                    if value_159 is None:
                        raise PortableFault(1, None)
                    value_160 = value_159.get()
                    _stmt_stack[-1].append(value_160)
                    value_158 = value_160
                except PortableFault as value_161:
                    value_157 = value_161
                    value_158 = None
                value_162 = _Cell("Protocol")
                _stmt_stack[-1].append(value_162)
                def value_163():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_163()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb), (state, ))
                value_164 = _roots.keep(value_163())
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_162, value_165)
                _stmt_stack[-1].append(value_166)
                if value_157 is not None:
                    raise value_157
                value_158._cell(3).value = value_166
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_167 = local_t2p_l112_d2555c70f0_71.get()
                _stmt_stack[-1].append(value_167)
                if value_167 is None:
                    raise PortableFault(1, None)
                value_168 = value_167.get()
                _stmt_stack[-1].append(value_168)
                value_169 = (value_168._fields[3].get() if value_168._addressed & (1 << 3) else value_168._fields[3])
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell("prototype")
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l104_7e36effbcb_19.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(False)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(True)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(False)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_170, value_171, value_173, value_174, value_175, value_176)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_178 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9(state)
                _stmt_stack[-1].append(value_178)
                local_t2p_l117_eddef7ff3e_178 = value_178
                _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_178)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l118_0f6ac37989_179 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_181 = local_t2p_l118_0f6ac37989_179
                            value_182 = local_t2p_l117_eddef7ff3e_178
                            if value_182 is None:
                                raise PortableFault(1, None)
                            value_183 = value_182.get()
                            value_184 = len(value_183.cells)
                            value_185 = int(value_184) & ((1 << 64) - 1)
                            value_186 = float(value_185)
                            value_187 = value_181 < value_186
                            value_188 = value_187
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_188:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_189 = local_t2p_l117_eddef7ff3e_178
                                    if value_189 is None:
                                        raise PortableFault(1, None)
                                    value_190 = value_189.get()
                                    value_191 = local_t2p_l118_0f6ac37989_179
                                    value_192 = value_191
                                    if math.isnan(value_192):
                                        value_192 = 0
                                    elif math.isinf(value_192):
                                        value_192 = ((1 << 64) - 1) if value_192 > 0 else 0
                                    else:
                                        value_192 = int(value_192)
                                    value_193 = int(value_192) & ((1 << 64) - 1)
                                    if value_193 < 0 or value_193 >= len(value_190.cells):
                                        raise PortableFault(1, None)
                                    value_194 = value_190.cells[value_193].get()
                                    local_t2p_l119_ee62bc8e3f_194 = _roots.bind(_Cell(value_194))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_196 = local_t2p_l119_ee62bc8e3f_194.get()
                                    if value_196 is None:
                                        raise PortableFault(1, None)
                                    value_197 = value_196.get()
                                    value_198 = (value_197._fields[1].get() if value_197._addressed & (1 << 1) else value_197._fields[1])
                                    local_t2p_l120_83e9545801_198 = value_198
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_200 = local_t2p_l119_ee62bc8e3f_194.get()
                                    _stmt_stack[-1].append(value_200)
                                    if value_200 is None:
                                        raise PortableFault(1, None)
                                    value_201 = value_200.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = (value_201._fields[0].get() if value_201._addressed & (1 << 0) else value_201._fields[0])
                                    value_203 = value_202 == "Protocol.prototype"
                                    if value_203:
                                        def value_204():
                                            nonlocal local_t2p_l118_0f6ac37989_179, local_t2p_l120_83e9545801_198
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_205 = local_t2p_l120_83e9545801_198
                                                    value_206 = value_205 == "constructor"
                                                    if value_206:
                                                        value_208 = local_t2p_l112_d2555c70f0_71.get()
                                                        _stmt_stack[-1].append(value_208)
                                                        if value_208 is None:
                                                            raise PortableFault(1, None)
                                                        value_209 = value_208.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = (value_209._fields[3].get() if value_209._addressed & (1 << 3) else value_209._fields[3])
                                                        _stmt_stack[-1].append(value_210)
                                                        value_207 = value_210
                                                    else:
                                                        value_211 = local_t2p_l120_83e9545801_198
                                                        value_212 = "Protocol.prototype." + value_211
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = local_t2p_l112_d2555c70f0_71.get()
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = _Cell(value_214)
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = local_t2p_l120_83e9545801_198
                                                        value_217 = _Cell(value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        def value_218(capture0, capture1):
                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_219 = capture0.get()
                                                                value_220 = _Cell(value_219)
                                                                value_221 = capture1.get()
                                                                value_222 = _Cell(value_221)
                                                                return value_218(value_220, value_222)
                                                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a), (state, capture0, capture1,))
                                                        value_223 = _roots.keep(value_218(value_215, value_217))
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_213, value_224)
                                                        _stmt_stack[-1].append(value_225)
                                                        value_207 = value_225
                                                    local_t2p_l121_e79894b9e9_225 = value_207
                                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_225)
                                                with _roots.heap.statement_context:
                                                    value_227 = local_t2p_l104_7e36effbcb_19.get()
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = _Cell(value_227)
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = local_t2p_l120_83e9545801_198
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = local_t2p_l121_e79894b9e9_225
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = local_t2p_l119_ee62bc8e3f_194.get()
                                                    _stmt_stack[-1].append(value_233)
                                                    if value_233 is None:
                                                        raise PortableFault(1, None)
                                                    value_234 = value_233.get()
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = (value_234._fields[2].get() if value_234._addressed & (1 << 2) else value_234._fields[2])
                                                    value_236 = _Cell(value_235)
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = local_t2p_l119_ee62bc8e3f_194.get()
                                                    _stmt_stack[-1].append(value_237)
                                                    if value_237 is None:
                                                        raise PortableFault(1, None)
                                                    value_238 = value_237.get()
                                                    _stmt_stack[-1].append(value_238)
                                                    value_239 = (value_238._fields[4].get() if value_238._addressed & (1 << 4) else value_238._fields[4])
                                                    value_240 = _Cell(value_239)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = local_t2p_l119_ee62bc8e3f_194.get()
                                                    _stmt_stack[-1].append(value_241)
                                                    if value_241 is None:
                                                        raise PortableFault(1, None)
                                                    value_242 = value_241.get()
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = (value_242._fields[3].get() if value_242._addressed & (1 << 3) else value_242._fields[3])
                                                    value_244 = _Cell(value_243)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_228, value_230, value_232, value_236, value_240, value_244)
                                        value_204()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_246 = local_t2p_l119_ee62bc8e3f_194.get()
                                    _stmt_stack[-1].append(value_246)
                                    if value_246 is None:
                                        raise PortableFault(1, None)
                                    value_247 = value_246.get()
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = (value_247._fields[0].get() if value_247._addressed & (1 << 0) else value_247._fields[0])
                                    value_249 = value_248 == "protocol"
                                    if value_249:
                                        def value_250():
                                            nonlocal local_t2p_l118_0f6ac37989_179, local_t2p_l120_83e9545801_198
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_251 = local_t2p_l120_83e9545801_198
                                                    value_252 = "protocol." + value_251
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = local_t2p_l112_d2555c70f0_71.get()
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = _Cell(value_254)
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = local_t2p_l120_83e9545801_198
                                                    value_257 = _Cell(value_256)
                                                    _stmt_stack[-1].append(value_257)
                                                    def value_258(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_259 = capture0.get()
                                                            value_260 = _Cell(value_259)
                                                            value_261 = capture1.get()
                                                            value_262 = _Cell(value_261)
                                                            return value_258(value_260, value_262)
                                                        return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76), (state, capture0, capture1,))
                                                    value_263 = _roots.keep(value_258(value_255, value_257))
                                                    value_264 = _Cell(value_263)
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_253, value_264)
                                                    _stmt_stack[-1].append(value_265)
                                                    local_t2p_l122_6062ad4e09_265 = value_265
                                                    _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_265)
                                                with _roots.heap.statement_context:
                                                    value_267 = local_t2p_l105_94afa48e74_21.get()
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = local_t2p_l120_83e9545801_198
                                                    value_270 = _Cell(value_269)
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = local_t2p_l122_6062ad4e09_265
                                                    value_272 = _Cell(value_271)
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = local_t2p_l119_ee62bc8e3f_194.get()
                                                    _stmt_stack[-1].append(value_273)
                                                    if value_273 is None:
                                                        raise PortableFault(1, None)
                                                    value_274 = value_273.get()
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = (value_274._fields[2].get() if value_274._addressed & (1 << 2) else value_274._fields[2])
                                                    value_276 = _Cell(value_275)
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = local_t2p_l119_ee62bc8e3f_194.get()
                                                    _stmt_stack[-1].append(value_277)
                                                    if value_277 is None:
                                                        raise PortableFault(1, None)
                                                    value_278 = value_277.get()
                                                    _stmt_stack[-1].append(value_278)
                                                    value_279 = (value_278._fields[4].get() if value_278._addressed & (1 << 4) else value_278._fields[4])
                                                    value_280 = _Cell(value_279)
                                                    _stmt_stack[-1].append(value_280)
                                                    value_281 = local_t2p_l119_ee62bc8e3f_194.get()
                                                    _stmt_stack[-1].append(value_281)
                                                    if value_281 is None:
                                                        raise PortableFault(1, None)
                                                    value_282 = value_281.get()
                                                    _stmt_stack[-1].append(value_282)
                                                    value_283 = (value_282._fields[3].get() if value_282._addressed & (1 << 3) else value_282._fields[3])
                                                    value_284 = _Cell(value_283)
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_268, value_270, value_272, value_276, value_280, value_284)
                                        value_250()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_286 = local_t2p_l118_0f6ac37989_179
                                value_287 = value_286 + 1.0
                                local_t2p_l118_0f6ac37989_179 = value_287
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
                value_288 = local_t2p_l112_d2555c70f0_71.get()
                _roots.operands[0].append(value_288)
                return value_288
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

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6"
    with state._heap.frame(state, (local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l123_b768544202_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_8 = local_t2p_l123_b768544202_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l124_90f030d837_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(6).value = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c"
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l125_dfc203f750_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_8 = local_t2p_l125_dfc203f750_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l126_a538c967b7_1.get()
                if value_6 is not None:
                    raise value_6
                value_7._cell(7).value = value_11
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217"
    with state._heap.frame(state, (local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2, local_t2p_l130_57da4bd172_3, local_t2p_l131_8161343142_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l127_ca7e0756c7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l127_ca7e0756c7_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l128_3a025aedb1_1.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l129_56603719a4_2.get()
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l130_57da4bd172_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l131_8161343142_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, value_7, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d(state, local_t2p_l132_5f21fb8a24_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d, unit_232313f05355, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = True
    with state._heap.frame(state, (local_t2p_l132_5f21fb8a24_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l133_93c8fd8dd5_13 = value_13
                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l133_93c8fd8dd5_13
                value_16 = value_15.tag
                value_17 = value_16 == 7
                if value_17:
                    try:
                        value_18 = None
                        try:
                            value_20 = local_t2p_l133_93c8fd8dd5_13
                            if value_20.tag != 7:
                                raise PortableFault(1, None)
                            value_21 = value_20._read(0)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_19 = value_22
                        except PortableFault as value_23:
                            value_18 = value_23
                            value_19 = None
                        if value_18 is not None:
                            raise value_18
                        value_19._cell(9).value = True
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
                value_24 = local_t2p_l132_5f21fb8a24_0.get()
                _stmt_stack[-1].append(value_24)
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = (value_25._fields[9].get() if value_25._addressed & (1 << 9) else value_25._fields[9])
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l133_93c8fd8dd5_13
                        with _roots.heap.scope_context:
                            try:
                                value_29 = _Vector([], 0)
                                local_t2p_l134_a802cd0be7_29 = _roots.bind(_Cell(value_29))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = _roots.keep(local_t2p_l134_a802cd0be7_29)
                            value_32 = value_31
                        value_33 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_28, value_32))
                        local_t2p_l135_096085a258_33 = _roots.bind(_Cell(value_33))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l135_096085a258_33)
                    value_36 = value_35
                value_37 = value_27.capacity
                try:
                    value_27.cells.append(_Cell(value_36))
                    value_38 = len(value_27.cells)
                    value_27.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                    if value_27.capacity != value_37:
                        value_27.owner = object()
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
                value_39 = local_t2p_l133_93c8fd8dd5_13
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, local_t2p_l138_ca7e7b6362_2, local_t2p_l139_5521bc3a57_3, local_t2p_l140_e536a2cffc_4, local_t2p_l141_870182163f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l136_ae846fa7aa_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l137_81d478ef98_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l142_7614050236_11 = value_11
                _roots.scopes[-1].append(local_t2p_l142_7614050236_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l142_7614050236_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l138_ca7e7b6362_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l139_5521bc3a57_3.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_14, value_16, value_18)
                local_t2p_l143_6d81c35155_19 = value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l143_6d81c35155_19
                value_22 = value_21 < 0.0
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("t2p: native protocol request has no selected handler")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l142_7614050236_11
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                value_27 = (value_26._fields[1].get() if value_26._addressed & (1 << 1) else value_26._fields[1])
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = local_t2p_l143_6d81c35155_19
                value_30 = value_29
                if math.isnan(value_30):
                    value_30 = 0
                elif math.isinf(value_30):
                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                else:
                    value_30 = int(value_30)
                value_31 = int(value_30) & ((1 << 64) - 1)
                if value_31 < 0 or value_31 >= len(value_28.cells):
                    raise PortableFault(1, None)
                value_32 = value_28.cells[value_31].get()
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                local_t2p_l144_afba9a0f90_34 = value_34
                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_34)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l136_ae846fa7aa_0.get()
                _stmt_stack[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l140_e536a2cffc_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l141_870182163f_5.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l144_afba9a0f90_34
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, capture0, capture1, capture2)
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _storage._copy_e18b50ad06c684(value_51, True)
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                        value_56 = _Cell(value_55)
                        return value_47(value_50, value_53, value_56)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631), (state, capture0, capture1, capture2,))
                value_57 = _roots.keep(value_47(value_42, value_44, value_46))
                if value_40 is None:
                    raise PortableFault(1, None)
                value_58 = value_40.invoke(value_57)
                _stmt_stack[-1].append(value_58)
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0 = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0(state, local_t2p_l145_0cd52f4c23_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0, unit_d0555a11aee2
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0 = True
    with state._heap.frame(state, (local_t2p_l145_0cd52f4c23_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[11].get() if value_3._addressed & (1 << 11) else value_3._fields[11])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576), (state, ))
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
                    value_10 = local_t2p_l145_0cd52f4c23_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(11).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l145_0cd52f4c23_0.get()
                    _stmt_stack[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                with _roots.heap.scope_context:
                    try:
                        value_18 = _Vector([], 0)
                        local_t2p_l146_e0c98ecf34_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l146_e0c98ecf34_18)
                    value_21 = value_20
                if value_13 is not None:
                    raise value_13
                value_14._cell(9).value = value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l145_0cd52f4c23_0.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                def value_27():
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1(state)
                    def clone():
                        return value_27()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1), (state, ))
                value_28 = _roots.keep(value_27())
                if value_22 is not None:
                    raise value_22
                value_23._cell(10).value = value_28
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l145_0cd52f4c23_0.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                local_t2p_l147_f90dc91665_31 = value_31
                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_31)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l145_0cd52f4c23_0.get()
                    _stmt_stack[-1].append(value_35)
                    if value_35 is None:
                        raise PortableFault(1, None)
                    value_36 = value_35.get()
                    _stmt_stack[-1].append(value_36)
                    value_34 = value_36
                except PortableFault as value_37:
                    value_33 = value_37
                    value_34 = None
                value_38 = fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state)
                _stmt_stack[-1].append(value_38)
                if value_33 is not None:
                    raise value_33
                value_34._cell(6).value = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = None
                try:
                    value_41 = local_t2p_l145_0cd52f4c23_0.get()
                    _stmt_stack[-1].append(value_41)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                value_44 = local_t2p_l145_0cd52f4c23_0.get()
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_47)
                _stmt_stack[-1].append(value_48)
                if value_39 is not None:
                    raise value_39
                value_40._cell(7).value = value_48
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l147_f90dc91665_31
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, capture0)
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        return value_51(value_53)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6), (state, capture0,))
                value_54 = _roots.keep(value_51(value_50))
                _roots.operands[0].append(value_54)
                return value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c(state) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_300b6cee1c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state)
                _stmt_stack[-1].append(value_1)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6(state, local_t2p_l148_6d4368a803_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6"
    with state._heap.frame(state, (local_t2p_l148_6d4368a803_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9(state)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_a92f0e518b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43(state, local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43 = True
    with state._heap.frame(state, (local_t2p_l149_a3697c3e83_0, local_t2p_l150_e87f8ce08f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l149_a3697c3e83_0.get()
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
                        value_9 = local_t2p_l150_e87f8ce08f_1.get()
                        value_10 = _Cell(value_9)
                        value_11 = _Vector([value_10], 1)
                        local_t2p_l151_9fc4f6207a_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l151_9fc4f6207a_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_6, value_8, value_15)
                _stmt_stack[-1].append(value_16)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3, local_t2p_l156_cfe87aebb9_4) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9 = True
    with state._heap.frame(state, (local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, local_t2p_l154_d6377fcd0c_2, local_t2p_l155_a896252f35_3, local_t2p_l156_cfe87aebb9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l152_3241db987f_0.get()
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _stmt_stack[-1].append(value_7)
                value_8 = (value_7._fields[11].get() if value_7._addressed & (1 << 11) else value_7._fields[11])
                value_9 = not (value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l155_a896252f35_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_11)
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_12 = value_10.invoke(value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l152_3241db987f_0.get()
                            _stmt_stack[-1].append(value_15)
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = (value_16._fields[7].get() if value_16._addressed & (1 << 7) else value_16._fields[7])
                            _stmt_stack[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = (value_18._fields[4].get() if value_18._addressed & (1 << 4) else value_18._fields[4])
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l156_cfe87aebb9_4.get()
                            _stmt_stack[-1].append(value_20)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_21 = value_19.invoke(value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l152_3241db987f_0.get()
                            _stmt_stack[-1].append(value_22)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            _stmt_stack[-1].append(value_23)
                            value_24 = (value_23._fields[11].get() if value_23._addressed & (1 << 11) else value_23._fields[11])
                            if value_24:
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l154_d6377fcd0c_2.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_29 = -(9.0)
                                            value_30 = _Cell(value_29)
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, value_30)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = _Cell(value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _roots.keep(_Vector([value_32], 1))
                                            local_t2p_l157_50fb04dc1b_33 = _roots.bind(_Cell(value_33))
                                        value_35 = _roots.keep(local_t2p_l157_50fb04dc1b_33)
                                        value_36 = value_35
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_26, value_28, value_37)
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
                            value_39 = local_t2p_l155_a896252f35_3.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_40)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_41 = value_39.invoke(value_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l158_d72a5b5a82_41 = _roots.bind(_Cell(value_14.value))
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l153_32630c5be0_1.get()
                                    _stmt_stack[-1].append(value_43)
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_49 = local_t2p_l158_d72a5b5a82_41.get()
                                            value_50 = _Cell(value_49)
                                            value_51 = _Vector([value_50], 1)
                                            local_t2p_l159_6525af1b89_51 = _roots.bind(_Cell(value_51))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_53 = _roots.keep(local_t2p_l159_6525af1b89_51)
                                        value_54 = value_53
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_46, value_48, value_55)
                                    _stmt_stack[-1].append(value_56)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330"
    with state._heap.frame(state, (local_t2p_l160_dba3228c45_0, local_t2p_l161_56399994a4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l160_dba3228c45_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                if value_5:
                    value_7 = local_t2p_l160_dba3228c45_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l161_56399994a4_1.get()
                    _stmt_stack[-1].append(value_12)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_13 = value_11.invoke(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_6 = value_13
                else:
                    value_14 = local_t2p_l161_56399994a4_1.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.invoke()
                    _stmt_stack[-1].append(value_15)
                    value_6 = value_15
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, local_t2p_l166_17780fbaaa_4, local_t2p_l167_539316a31d_5, local_t2p_l168_b0cb593167_6):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d = True
    with state._heap.frame(state, (local_t2p_l162_8080691cd2_0, local_t2p_l163_2b47db7f96_1, local_t2p_l164_eedf7b2887_2, local_t2p_l165_e9f40e69ab_3, local_t2p_l166_17780fbaaa_4, local_t2p_l167_539316a31d_5, local_t2p_l168_b0cb593167_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l162_8080691cd2_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[11].get() if value_9._addressed & (1 << 11) else value_9._fields[11])
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l164_eedf7b2887_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_13)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_14 = value_12.invoke(value_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_15)
                        raise _Return(value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l162_8080691cd2_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[3].get() if value_21._addressed & (1 << 3) else value_21._fields[3])
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l166_17780fbaaa_4.get()
                                _stmt_stack[-1].append(value_23)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_22.invoke(value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l169_cfb1510321_24 = _roots.bind(_Cell(value_24))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l162_8080691cd2_0.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[11].get() if value_27._addressed & (1 << 11) else value_27._fields[11])
                                if value_28:
                                    _stmt_stack.append([])
                                    try:
                                        value_29 = local_t2p_l163_2b47db7f96_1.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        def value_33():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_34 = local_t2p_l169_cfb1510321_24.get()
                                                    value_35 = _Cell(value_34)
                                                    value_36 = _Vector([value_35], 1)
                                                    local_t2p_l170_ee05324780_36 = _roots.bind(_Cell(value_36))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_38 = _roots.keep(local_t2p_l170_ee05324780_36)
                                                value_39 = value_38
                                            return value_39
                                        value_40 = _roots.keep(value_33())
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_30, value_32, value_41)
                                        _stmt_stack[-1].append(value_42)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_43 = local_t2p_l164_eedf7b2887_2.get()
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_44)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_45 = value_43.invoke(value_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_17:
                        if value_17.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l171_a234491217_45 = _roots.bind(_Cell(value_17.value))
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l165_e9f40e69ab_3.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l171_a234491217_45.get()
                                    _stmt_stack[-1].append(value_48)
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_47.invoke(value_48)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            pass
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_50)
                raise _Return(value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e = True
    with state._heap.frame(state, (local_t2p_l172_329f1406cf_0, local_t2p_l173_06567c6827_1, local_t2p_l174_40543aba3e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l172_329f1406cf_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l174_40543aba3e_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, local_t2p_l180_1b5db7117d_5, local_t2p_l181_d33c509333_6):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, unit_1939b7e81368, unit_276a81d31fb4, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283 = True
    with state._heap.frame(state, (local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, local_t2p_l179_3f91bb9e57_4, local_t2p_l180_1b5db7117d_5, local_t2p_l181_d33c509333_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l175_9a4619eb6b_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[11].get() if value_9._addressed & (1 << 11) else value_9._fields[11])
                value_11 = not (value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l177_6943ff4e80_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_13)
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_14 = value_12.invoke(value_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_15)
                        raise _Return(value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_16 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l175_9a4619eb6b_0.get()
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = (value_19._fields[7].get() if value_19._addressed & (1 << 7) else value_19._fields[7])
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l181_d33c509333_6.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(0.0)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_22.invoke(value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l182_cadb927072_27 = _roots.bind(_Cell(value_27))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l175_9a4619eb6b_0.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = (value_30._fields[11].get() if value_30._addressed & (1 << 11) else value_30._fields[11])
                                value_32 = not (value_31)
                                if value_32:
                                    _stmt_stack.append([])
                                    try:
                                        value_33 = local_t2p_l177_6943ff4e80_2.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_34)
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_35 = value_33.invoke(value_34)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_36)
                                        raise _Return(value_36)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_37 = local_t2p_l182_cadb927072_27.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                value_40 = value_39 == 0.0
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l177_6943ff4e80_2.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l176_e12fe5541c_1.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        def value_46():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_47 = local_t2p_l182_cadb927072_27.get()
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                                                    value_50 = _Cell(value_49)
                                                    value_51 = _Vector([value_50], 1)
                                                    local_t2p_l183_c8ce4b4dfb_51 = _roots.bind(_Cell(value_51))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_53 = _roots.keep(local_t2p_l183_c8ce4b4dfb_51)
                                                value_54 = value_53
                                            return value_54
                                        value_55 = _roots.keep(value_46())
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_43, value_45, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_41.invoke(value_57)
                                    _stmt_stack.append([])
                                    try:
                                        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_59)
                                        raise _Return(value_59)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_60 = local_t2p_l182_cadb927072_27.get()
                                _stmt_stack[-1].append(value_60)
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                value_63 = value_62 == 1.0
                                if value_63:
                                    with _roots.heap.statement_context:
                                        value_64 = local_t2p_l176_e12fe5541c_1.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        def value_68():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_69 = local_t2p_l182_cadb927072_27.get()
                                                    if value_69 is None:
                                                        raise PortableFault(1, None)
                                                    value_70 = value_69.get()
                                                    value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                                                    value_72 = _Cell(value_71)
                                                    value_73 = _Vector([value_72], 1)
                                                    local_t2p_l184_b59a86a168_73 = _roots.bind(_Cell(value_73))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_75 = _roots.keep(local_t2p_l184_b59a86a168_73)
                                                value_76 = value_75
                                            return value_76
                                        value_77 = _roots.keep(value_68())
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_65, value_67, value_78)
                                        _stmt_stack[-1].append(value_79)
                                    _stmt_stack.append([])
                                    try:
                                        value_80 = local_t2p_l177_6943ff4e80_2.get()
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_81)
                                        if value_80 is None:
                                            raise PortableFault(1, None)
                                        value_82 = value_80.invoke(value_81)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_83)
                                        raise _Return(value_83)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_84 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l185_cf50a3ed13_84 = _roots.bind(_Cell(value_84))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_86 = None
                                try:
                                    try:
                                        def value_88():
                                            with _roots.heap.statement_context:
                                                value_89 = local_t2p_l185_cf50a3ed13_84.get()
                                                _stmt_stack[-1].append(value_89)
                                                if value_89 is None:
                                                    raise PortableFault(1, None)
                                                value_90 = value_89.get()
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = (value_90._fields[1].get() if value_90._addressed & (1 << 1) else value_90._fields[1])
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_95 = local_t2p_l175_9a4619eb6b_0.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        if value_95 is None:
                                                            raise PortableFault(1, None)
                                                        value_96 = value_95.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = (value_96._fields[7].get() if value_96._addressed & (1 << 7) else value_96._fields[7])
                                                        _stmt_stack[-1].append(value_97)
                                                        if value_97 is None:
                                                            raise PortableFault(1, None)
                                                        value_98 = value_97.get()
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = (value_98._fields[2].get() if value_98._addressed & (1 << 2) else value_98._fields[2])
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = local_t2p_l182_cadb927072_27.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        if value_99 is None:
                                                            raise PortableFault(1, None)
                                                        value_101 = value_99.invoke(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _roots.keep(_Vector([value_102], 1))
                                                        local_t2p_l186_9ff616a9ae_103 = _roots.bind(_Cell(value_103))
                                                    value_105 = _roots.keep(local_t2p_l186_9ff616a9ae_103)
                                                    value_106 = value_105
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_92, value_94, value_107)
                                                _stmt_stack[-1].append(value_108)
                                        value_88()
                                    except _Thrown as value_87:
                                        if value_87.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l187_a8ac76b31e_108 = _roots.bind(_Cell(value_87.value))
                                                with _roots.heap.statement_context:
                                                    value_110 = local_t2p_l185_cf50a3ed13_84.get()
                                                    _stmt_stack[-1].append(value_110)
                                                    if value_110 is None:
                                                        raise PortableFault(1, None)
                                                    value_111 = value_110.get()
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = (value_111._fields[2].get() if value_111._addressed & (1 << 2) else value_111._fields[2])
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    def value_116():
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_117 = local_t2p_l187_a8ac76b31e_108.get()
                                                                value_118 = _Cell(value_117)
                                                                value_119 = _Vector([value_118], 1)
                                                                local_t2p_l188_42f5e9db0d_119 = _roots.bind(_Cell(value_119))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_121 = _roots.keep(local_t2p_l188_42f5e9db0d_119)
                                                            value_122 = value_121
                                                        return value_122
                                                    value_123 = _roots.keep(value_116())
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_113, value_115, value_124)
                                                    _stmt_stack[-1].append(value_125)
                                        else:
                                            raise
                                except BaseException as value_87:
                                    value_86 = value_87
                                if not isinstance(value_86, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_86):
                                            pass
                                    except BaseException as value_87:
                                        value_86 = value_87
                                if value_86 is not None:
                                    raise value_86
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l185_cf50a3ed13_84.get()
                                _stmt_stack[-1].append(value_126)
                                if value_126 is None:
                                    raise PortableFault(1, None)
                                value_127 = value_126.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = (value_127._fields[0].get() if value_127._addressed & (1 << 0) else value_127._fields[0])
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell("")
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(1.0)
                                _stmt_stack[-1].append(value_131)
                                value_132 = local_t2p_l175_9a4619eb6b_0.get()
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = local_t2p_l176_e12fe5541c_1.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = local_t2p_l177_6943ff4e80_2.get()
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = local_t2p_l178_3fae759af4_3.get()
                                _stmt_stack[-1].append(value_138)
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l182_cadb927072_27.get()
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                def value_142(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_143 = capture0.get()
                                        value_144 = _Cell(value_143)
                                        value_145 = capture1.get()
                                        value_146 = _storage._copy_e18b50ad06c684(value_145, True)
                                        value_147 = _Cell(value_146)
                                        value_148 = capture2.get()
                                        value_149 = value_148.clone() if value_148 is not None else None
                                        value_150 = _Cell(value_149)
                                        value_151 = capture3.get()
                                        value_152 = value_151.clone() if value_151 is not None else None
                                        value_153 = _Cell(value_152)
                                        value_154 = capture4.get()
                                        value_155 = _Cell(value_154)
                                        return value_142(value_144, value_147, value_150, value_153, value_155)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_156 = _roots.keep(value_142(value_133, value_135, value_137, value_139, value_141))
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_130, value_131, value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell("")
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(1.0)
                                _stmt_stack[-1].append(value_161)
                                value_162 = local_t2p_l178_3fae759af4_3.get()
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                def value_164(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_165 = capture0.get()
                                        value_166 = value_165.clone() if value_165 is not None else None
                                        value_167 = _Cell(value_166)
                                        return value_164(value_167)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e), (state, capture0,))
                                value_168 = _roots.keep(value_164(value_163))
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_160, value_161, value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = local_t2p_l179_3f91bb9e57_4.get()
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, value_129, value_159, value_171, value_173)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_17:
                        if value_17.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l189_8a5c294126_174 = _roots.bind(_Cell(value_17.value))
                                _stmt_stack.append([])
                                try:
                                    value_176 = local_t2p_l178_3fae759af4_3.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = local_t2p_l189_8a5c294126_174.get()
                                    _stmt_stack[-1].append(value_177)
                                    if value_176 is None:
                                        raise PortableFault(1, None)
                                    value_178 = value_176.invoke(value_177)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_17:
                    value_16 = value_17
                if not isinstance(value_16, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_16):
                            pass
                    except BaseException as value_17:
                        value_16 = value_17
                if value_16 is not None:
                    raise value_16
            _stmt_stack.append([])
            try:
                value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_179)
                raise _Return(value_179)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5 = True
    with state._heap.frame(state, (local_t2p_l190_f685e4f0ec_0, local_t2p_l191_cb775d94fb_1, local_t2p_l192_b4c235048b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l190_f685e4f0ec_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l192_b4c235048b_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3, local_t2p_l197_205f8a75d2_4, local_t2p_l198_da5bf2b888_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222 = True
    with state._heap.frame(state, (local_t2p_l193_447a231ebb_0, local_t2p_l194_cfeac37c04_1, local_t2p_l195_c327a541d6_2, local_t2p_l196_c7afb23433_3, local_t2p_l197_205f8a75d2_4, local_t2p_l198_da5bf2b888_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_7)
                local_t2p_l199_7c77063e68_7 = value_7
                _roots.scopes[-1].append(local_t2p_l199_7c77063e68_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l198_da5bf2b888_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l200_41909c15b8_12 = value_12
                _roots.scopes[-1].append(local_t2p_l200_41909c15b8_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l198_da5bf2b888_5.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l201_6cec617665_17 = value_17
                _roots.scopes[-1].append(local_t2p_l201_6cec617665_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l199_7c77063e68_7
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43(state, capture0, _Cell(argument1))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        return value_21(value_23)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43), (state, capture0,))
                value_24 = _roots.keep(value_21(value_20))
                local_t2p_l202_29620d5fd4_24 = value_24
                _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l193_447a231ebb_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l199_7c77063e68_7
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l201_6cec617665_17
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l202_29620d5fd4_24
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture2.get()
                        value_40 = _storage._copy_e18b50ad06c684(value_39, True)
                        value_41 = _Cell(value_40)
                        value_42 = capture3.get()
                        value_43 = value_42.clone() if value_42 is not None else None
                        value_44 = _Cell(value_43)
                        return value_34(value_36, value_38, value_41, value_44)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9), (state, capture0, capture1, capture2, capture3,))
                value_45 = _roots.keep(value_34(value_27, value_29, value_31, value_33))
                local_t2p_l203_4e0e49947a_45 = value_45
                _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_47 = local_t2p_l193_447a231ebb_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        def value_49(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, capture0, _Cell(argument1))
                            def clone():
                                value_50 = capture0.get()
                                value_51 = _Cell(value_50)
                                return value_49(value_51)
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330), (state, capture0,))
                        value_52 = _roots.keep(value_49(value_48))
                        value_53 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_52))
                        local_t2p_l204_5d2babe075_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l204_5d2babe075_53)
                    value_56 = value_55
                local_t2p_l205_1523613f66_56 = value_56
                _roots.scopes[-1].append(local_t2p_l205_1523613f66_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l193_447a231ebb_0.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l193_447a231ebb_0.get()
                                _stmt_stack[-1].append(value_63)
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = (value_64._fields[7].get() if value_64._addressed & (1 << 7) else value_64._fields[7])
                                _stmt_stack[-1].append(value_65)
                                if value_65 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_65.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = (value_66._fields[0].get() if value_66._addressed & (1 << 0) else value_66._fields[0])
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l200_41909c15b8_12
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_67.invoke(value_68)
                                _stmt_stack[-1].append(value_69)
                                local_t2p_l206_5d7f623191_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l206_5d7f623191_69)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l193_447a231ebb_0.get()
                                _stmt_stack[-1].append(value_71)
                                if value_71 is None:
                                    raise PortableFault(1, None)
                                value_72 = value_71.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = (value_72._fields[11].get() if value_72._addressed & (1 << 11) else value_72._fields[11])
                                value_74 = not (value_73)
                                if value_74:
                                    _stmt_stack.append([])
                                    try:
                                        value_75 = local_t2p_l202_29620d5fd4_24
                                        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                        _stmt_stack[-1].append(value_76)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_77 = value_75.invoke(value_76)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_78 = local_t2p_l199_7c77063e68_7
                                        if value_78 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_78.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                        _stmt_stack[-1].append(value_80)
                                        raise _Return(value_80)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_81 = local_t2p_l194_cfeac37c04_1.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                with _roots.heap.scope_context:
                                    try:
                                        value_85 = local_t2p_l206_5d7f623191_69
                                        value_86 = _Cell(value_85)
                                        value_87 = _Vector([value_86], 1)
                                        local_t2p_l207_f203ca8f52_87 = _roots.bind(_Cell(value_87))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_89 = _roots.keep(local_t2p_l207_f203ca8f52_87)
                                    value_90 = value_89
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell("t")
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(True)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_82, value_84, value_91, value_92, value_93)
                                _stmt_stack[-1].append(value_94)
                                local_t2p_l208_22c452a454_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l208_22c452a454_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l208_22c452a454_94
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell("")
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(1.0)
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l193_447a231ebb_0.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = local_t2p_l201_6cec617665_17
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = local_t2p_l202_29620d5fd4_24
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l203_4e0e49947a_45
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l205_1523613f66_56
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                def value_110(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_111 = capture0.get()
                                        value_112 = _Cell(value_111)
                                        value_113 = capture1.get()
                                        value_114 = _storage._copy_e18b50ad06c684(value_113, True)
                                        value_115 = _Cell(value_114)
                                        value_116 = capture2.get()
                                        value_117 = value_116.clone() if value_116 is not None else None
                                        value_118 = _Cell(value_117)
                                        value_119 = capture3.get()
                                        value_120 = value_119.clone() if value_119 is not None else None
                                        value_121 = _Cell(value_120)
                                        value_122 = capture4.get()
                                        value_123 = _Cell(value_122)
                                        return value_110(value_112, value_115, value_118, value_121, value_123)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_124 = _roots.keep(value_110(value_101, value_103, value_105, value_107, value_109))
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_98, value_99, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell("")
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(1.0)
                                _stmt_stack[-1].append(value_129)
                                value_130 = local_t2p_l203_4e0e49947a_45
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                def value_132(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_133 = capture0.get()
                                        value_134 = value_133.clone() if value_133 is not None else None
                                        value_135 = _Cell(value_134)
                                        return value_132(value_135)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5), (state, capture0,))
                                value_136 = _roots.keep(value_132(value_131))
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsFunctionWithArity_84793_f488c98765(state, value_128, value_129, value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l205_1523613f66_56
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, value_97, value_127, value_139, value_141)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_59:
                        if value_59.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l209_724b6680cc_142 = _roots.bind(_Cell(value_59.value))
                                _stmt_stack.append([])
                                try:
                                    value_144 = local_t2p_l203_4e0e49947a_45
                                    value_145 = local_t2p_l209_724b6680cc_142.get()
                                    _stmt_stack[-1].append(value_145)
                                    if value_144 is None:
                                        raise PortableFault(1, None)
                                    value_146 = value_144.invoke(value_145)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_59:
                    value_58 = value_59
                if not isinstance(value_58, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_58):
                            pass
                    except BaseException as value_59:
                        value_58 = value_59
                if value_58 is not None:
                    raise value_58
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_147 = local_t2p_l199_7c77063e68_7
                if value_147 is None:
                    raise PortableFault(1, None)
                value_148 = value_147.get()
                _stmt_stack[-1].append(value_148)
                value_149 = (value_148._fields[0].get() if value_148._addressed & (1 << 0) else value_148._fields[0])
                _stmt_stack[-1].append(value_149)
                raise _Return(value_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, local_t2p_l210_0f00f135c2_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l210_0f00f135c2_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l210_0f00f135c2_0, _leaf_result))

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, unit_232313f05355
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = True
    with state._heap.frame(state, (local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l212_c44a312e45_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[6].get() if value_4._addressed & (1 << 6) else value_4._fields[6])
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.invoke()
                if value_8:
                    value_10 = local_t2p_l211_804722c2e7_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_9 = value_10
                else:
                    value_11 = _Cell("Session can only be received when app is ready")
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_11)
                    _stmt_stack[-1].append(value_12)
                    value_9 = value_12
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa = True
    with state._heap.frame(state, (local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: native Protocol ancestor construction needs its template protocol")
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = True
    with state._heap.frame(state, (local_t2p_l217_b4ca42f6f8_0, local_t2p_l218_d0778f7314_1, local_t2p_l219_02df5149c4_2, local_t2p_l220_e44eb8cb0e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: native Protocol construction needs its session template protocol")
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3, local_t2p_l225_a8efe57cb0_4, local_t2p_l226_6c9e9c148d_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a"
    with state._heap.frame(state, (local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3, local_t2p_l225_a8efe57cb0_4, local_t2p_l226_6c9e9c148d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l222_6f0d581dde_1.get()
                value_8 = value_7 == "handle"
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l222_6f0d581dde_1.get()
                    value_11 = value_10 == "unhandle"
                    value_9 = value_11
                value_12 = value_9
                if not value_9:
                    value_13 = local_t2p_l222_6f0d581dde_1.get()
                    value_14 = value_13 == "isProtocolHandled"
                    value_12 = value_14
                if value_12:
                    value_16 = local_t2p_l221_d6c300ab65_0.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l222_6f0d581dde_1.get()
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l225_a8efe57cb0_4.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l226_6c9e9c148d_5.get()
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, value_17, value_19, value_21, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_15 = value_24
                else:
                    value_25 = local_t2p_l221_d6c300ab65_0.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l222_6f0d581dde_1.get()
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l225_a8efe57cb0_4.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l226_6c9e9c148d_5.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, value_26, value_28, value_30, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_15 = value_33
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76 = True
    with state._heap.frame(state, (local_t2p_l227_2d4d13c241_0, local_t2p_l228_6a7fb1bc94_1, local_t2p_l229_5aaa784563_2, local_t2p_l230_8e22a7c75d_3, local_t2p_l231_a364d5672e_4, local_t2p_l232_30d45adcf1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l227_2d4d13c241_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l228_6a7fb1bc94_1.get()
                value_11 = value_10 == "registerSchemesAsPrivileged"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l227_2d4d13c241_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l232_30d45adcf1_5.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31(state, value_13, value_15)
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
                value_17 = local_t2p_l228_6a7fb1bc94_1.get()
                value_18 = value_17 == "getStandardSchemes"
                if value_18:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = _Vector([], 0)
                                    local_t2p_l233_e0ea624ee3_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_21 = _roots.keep(local_t2p_l233_e0ea624ee3_19)
                                value_22 = value_21
                            local_t2p_l234_99f8724dff_22 = _roots.bind(_Cell(value_22))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l235_26c22d455c_23 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_25 = local_t2p_l235_26c22d455c_23
                                        value_26 = local_t2p_l227_2d4d13c241_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[8].get() if value_27._addressed & (1 << 8) else value_27._fields[8])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = len(value_29.cells)
                                        value_31 = int(value_30) & ((1 << 64) - 1)
                                        value_32 = float(value_31)
                                        value_33 = value_25 < value_32
                                        value_34 = value_33
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_34:
                                        break
                                    try:
                                        def value_35():
                                            nonlocal local_t2p_l235_26c22d455c_23
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l234_99f8724dff_22.get()
                                                _stmt_stack[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = local_t2p_l227_2d4d13c241_0.get()
                                                _stmt_stack[-1].append(value_38)
                                                if value_38 is None:
                                                    raise PortableFault(1, None)
                                                value_39 = value_38.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = (value_39._fields[8].get() if value_39._addressed & (1 << 8) else value_39._fields[8])
                                                _stmt_stack[-1].append(value_40)
                                                if value_40 is None:
                                                    raise PortableFault(1, None)
                                                value_41 = value_40.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = local_t2p_l235_26c22d455c_23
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
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = value_37.capacity
                                                try:
                                                    value_37.cells.append(_Cell(value_47))
                                                    value_49 = len(value_37.cells)
                                                    value_37.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                                                    if value_37.capacity != value_48:
                                                        value_37.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_35()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_50():
                                            nonlocal local_t2p_l235_26c22d455c_23
                                            try:
                                                value_51 = local_t2p_l235_26c22d455c_23
                                                value_52 = value_51 + 1.0
                                                local_t2p_l235_26c22d455c_23 = value_52
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_50()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l234_99f8724dff_22.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_54)
                            _stmt_stack[-1].append(value_55)
                            _roots.operands[0].append(value_55)
                            return value_55
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l232_30d45adcf1_5.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l236_fe30b3e5b5_58 = value_58
                _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l227_2d4d13c241_0.get()
                _stmt_stack[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _stmt_stack[-1].append(value_61)
                value_62 = (value_61._fields[10].get() if value_61._addressed & (1 << 10) else value_61._fields[10])
                _stmt_stack[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.invoke()
                _stmt_stack[-1].append(value_63)
                local_t2p_l237_c486ecb3d7_63 = value_63
                _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l237_c486ecb3d7_63
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l228_6a7fb1bc94_1.get()
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l238_82cc8a8f4f_69 = value_69
                _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_71 = _Vector([], 0)
                        local_t2p_l239_4a1fc9c484_71 = _roots.bind(_Cell(value_71))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l239_4a1fc9c484_71)
                    value_74 = value_73
                local_t2p_l240_b2de68daa3_74 = value_74
                _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l240_b2de68daa3_74
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l236_fe30b3e5b5_58
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_77, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l238_82cc8a8f4f_69
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l237_c486ecb3d7_63
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l240_b2de68daa3_74
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l228_6a7fb1bc94_1.get()
                value_88 = "s.session.defaultSession.protocol." + value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(True)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_82, value_84, value_86, value_89, value_90)
                _stmt_stack[-1].append(value_91)
                _roots.operands[0].append(value_91)
                return value_91
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631 = True
    with state._heap.frame(state, (local_t2p_l241_ea025e53d8_0, local_t2p_l242_b6edf2537f_1, local_t2p_l243_ca8ea9adc4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l243_ca8ea9adc4_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l241_ea025e53d8_0.get()
                        value_9 = _Cell(value_8)
                        value_10 = local_t2p_l242_b6edf2537f_1.get()
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_9, value_11], 2)
                        local_t2p_l244_a1c0e986e2_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l244_a1c0e986e2_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_5, value_7, value_16)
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576(state) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_dc08af9576"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1(state):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron protocol owner is retired")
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, local_t2p_l245_2dbae27358_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6"
    with state._heap.frame(state, (local_t2p_l245_2dbae27358_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l245_2dbae27358_0.get()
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
