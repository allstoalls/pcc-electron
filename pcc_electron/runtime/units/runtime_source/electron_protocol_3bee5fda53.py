# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f7334613733353037323666373436663633366636633533363336383635366436353566333933333338"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f733461373335303732366637343666363336663663343836663733373435663331333133343333"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f73343836313665363436633635373235663331333233343336"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f73353037323666373436663633366636633532363536373639373337343732373935663331333333313335"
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
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373037323666373436663633366636633566373437335f7334613733343536633635363337343732366636653530373236663734366636333666366335663331333333383334"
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
    global _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_missing_1647_9d9b0a0cf9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron protocol requires its native document host")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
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
                        local_t2p_l22858_f52979de97_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l22858_f52979de97_7)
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
def fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, local_t2p_l22859_bea034d176_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70"
    global _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70 = True
    with state._heap.frame(state, (local_t2p_l22859_bea034d176_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22859_bea034d176_0.get()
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

_linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = False
def fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, local_t2p_l22860_fe244c6eaf_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399"
    global _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399 = True
    with state._heap.frame(state, (local_t2p_l22860_fe244c6eaf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l22860_fe244c6eaf_0.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_3, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_7)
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

def fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, local_t2p_l22861_2b081a5395_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l22861_2b081a5395_0.get()
            value_3 = _storage._read_tag_722c8d56560652(value_2, None)
            value_4 = value_3 == 7
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l22861_2b081a5395_0.get()
                if value_6.tag != 7:
                    raise PortableFault(1, None)
                value_7 = value_6._read(0)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                value_10 = _storage._read_tag_bd2038ed2e069f(value_9, None)
                value_11 = value_10 == 3
                value_5 = value_11
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l22861_2b081a5395_0, _leaf_result))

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

def fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, local_t2p_l22862_684c4a6b27_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80"
    with state._heap.frame(state, (local_t2p_l22862_684c4a6b27_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l22862_684c4a6b27_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l22863_94f8f93729_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l22863_94f8f93729_5)
                    value_8 = value_7
                local_t2p_l22864_c8f6e25d86_8 = value_8
                _roots.scopes[-1].append(local_t2p_l22864_c8f6e25d86_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l22864_c8f6e25d86_8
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
                    local_t2p_l22865_814581aa79_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l22865_814581aa79_15
                            value_18 = local_t2p_l22864_c8f6e25d86_8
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
                                value_25 = local_t2p_l22864_c8f6e25d86_8
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l22865_814581aa79_15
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
                                local_t2p_l22866_dcf6ff4357_30 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_32 = local_t2p_l22866_dcf6ff4357_30
                                value_33 = value_32 >= 65.0
                                value_34 = value_33
                                if value_33:
                                    value_35 = local_t2p_l22866_dcf6ff4357_30
                                    value_36 = value_35 <= 90.0
                                    value_34 = value_36
                                value_37 = value_34
                                if not value_34:
                                    value_38 = local_t2p_l22866_dcf6ff4357_30
                                    value_39 = value_38 >= 97.0
                                    value_40 = value_39
                                    if value_39:
                                        value_41 = local_t2p_l22866_dcf6ff4357_30
                                        value_42 = value_41 <= 122.0
                                        value_40 = value_42
                                    value_37 = value_40
                                local_t2p_l22867_73195ec204_42 = value_37
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l22867_73195ec204_42
                                value_45 = not (value_44)
                                value_46 = value_45
                                if value_45:
                                    value_47 = local_t2p_l22865_814581aa79_15
                                    value_48 = value_47 == 0.0
                                    value_49 = value_48
                                    if not value_48:
                                        value_50 = local_t2p_l22866_dcf6ff4357_30
                                        value_51 = value_50 >= 48.0
                                        value_52 = value_51
                                        if value_51:
                                            value_53 = local_t2p_l22866_dcf6ff4357_30
                                            value_54 = value_53 <= 57.0
                                            value_52 = value_54
                                        value_55 = value_52
                                        if not value_52:
                                            value_56 = local_t2p_l22866_dcf6ff4357_30
                                            value_57 = value_56 == 43.0
                                            value_55 = value_57
                                        value_58 = value_55
                                        if not value_55:
                                            value_59 = local_t2p_l22866_dcf6ff4357_30
                                            value_60 = value_59 == 45.0
                                            value_58 = value_60
                                        value_61 = value_58
                                        if not value_58:
                                            value_62 = local_t2p_l22866_dcf6ff4357_30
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
                                value_65 = local_t2p_l22865_814581aa79_15
                                value_66 = value_65 + 1.0
                                local_t2p_l22865_814581aa79_15 = value_66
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
def fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, local_t2p_l22868_910bc4386e_0, local_t2p_l22869_ef99af5bc2_1) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e"
    global _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e = True
    with state._heap.frame(state, (local_t2p_l22868_910bc4386e_0, local_t2p_l22869_ef99af5bc2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22868_910bc4386e_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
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
                            value_8 = local_t2p_l22868_910bc4386e_0.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _storage._copy_722c8d56560652(value_8, False)
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = local_t2p_l22869_ef99af5bc2_1.get()
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14)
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
                    except _Thrown as value_7:
                        if value_7.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l22870_03583db47e_15 = _roots.bind(_Cell(value_7.value))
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
def fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31(state, local_t2p_l22871_f4f3530c35_0, local_t2p_l22872_16c55867dc_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31"
    global _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_registerSche_4c139f2e31 = True
    with state._heap.frame(state, (local_t2p_l22871_f4f3530c35_0, local_t2p_l22872_16c55867dc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22871_f4f3530c35_0.get()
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
                value_6 = local_t2p_l22872_16c55867dc_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(0.0)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l22873_d0b324f9f7_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l22871_f4f3530c35_0.get()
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
                value_19 = local_t2p_l22873_d0b324f9f7_9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_t2p_rt_electron_protocol_ts_array_2114___edcde78775(state, value_21)
                value_23 = not (value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                        _stmt_stack[-1].append(value_24)
                        raise _Return(value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = _Vector([], 0)
                        local_t2p_l22874_183b8c41dd_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l22874_183b8c41dd_25)
                    value_28 = value_27
                local_t2p_l22875_bb71c2004a_28 = value_28
                _roots.scopes[-1].append(local_t2p_l22875_bb71c2004a_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l22873_d0b324f9f7_9.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_32)
                local_t2p_l22876_8278e21a2b_33 = value_33
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_35)
                local_t2p_l22877_69733122f6_35 = _roots.bind(_Cell(value_35))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l22878_d1c306cb24_36 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l22879_cd92348cbb_37 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_39 = local_t2p_l22879_cd92348cbb_37
                            value_40 = local_t2p_l22876_8278e21a2b_33
                            value_41 = value_39 < value_40
                            value_42 = value_41
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_42:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l22878_d1c306cb24_36 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l22880_260c3ab642_43 = _roots.bind(_Cell(value_43))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_45)
                                    local_t2p_l22881_c75110b566_45 = _roots.bind(_Cell(value_45))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l22882_862906d55b_47 = _roots.bind(_Cell(value_47))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_49 = None
                                    try:
                                        try:
                                            def value_51():
                                                nonlocal local_t2p_l22876_8278e21a2b_33, local_t2p_l22878_d1c306cb24_36, local_t2p_l22879_cd92348cbb_37
                                                _stmt_stack.append([])
                                                try:
                                                    value_52 = local_t2p_l22873_d0b324f9f7_9.get()
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l22879_cd92348cbb_37
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_54, value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    local_t2p_l22880_260c3ab642_43.value = _storage._store_722c8d56560652(local_t2p_l22880_260c3ab642_43.value, value_57)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_58 = local_t2p_l22880_260c3ab642_43.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                                                    value_60 = value_59 != 7
                                                    if value_60:
                                                        with _roots.heap.statement_context:
                                                            value_61 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                            _stmt_stack[-1].append(value_61)
                                                            raise _Return(value_61)
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_62 = local_t2p_l22880_260c3ab642_43.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _Cell("scheme")
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, value_65)
                                                    _stmt_stack[-1].append(value_66)
                                                    local_t2p_l22881_c75110b566_45.value = _storage._store_722c8d56560652(local_t2p_l22881_c75110b566_45.value, value_66)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_51()
                                        except _Thrown as value_50:
                                            if value_50.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l22883_fa537868f6_66 = _roots.bind(_Cell(value_50.value))
                                                    with _roots.heap.statement_context:
                                                        value_68 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                        _stmt_stack[-1].append(value_68)
                                                        raise _Return(value_68)
                                            else:
                                                raise
                                    except BaseException as value_50:
                                        value_49 = value_50
                                    if not isinstance(value_49, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_49):
                                                pass
                                        except BaseException as value_50:
                                            value_49 = value_50
                                    if value_49 is not None:
                                        raise value_49
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l22881_c75110b566_45.get()
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _storage._read_tag_722c8d56560652(value_69, _roots.operands[-1])
                                    value_71 = value_70 != 4
                                    if value_71:
                                        def value_72():
                                            nonlocal local_t2p_l22876_8278e21a2b_33, local_t2p_l22878_d1c306cb24_36, local_t2p_l22879_cd92348cbb_37
                                            _stmt_stack.append([])
                                            try:
                                                value_73 = fn_t2p_rt_electron_protocol_ts_malformed_22_6e5b10df3f(state)
                                                _stmt_stack[-1].append(value_73)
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
                                        value_72()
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
                                    value_74 = None
                                    try:
                                        try:
                                            def value_76():
                                                nonlocal local_t2p_l22876_8278e21a2b_33, local_t2p_l22878_d1c306cb24_36, local_t2p_l22879_cd92348cbb_37
                                                _stmt_stack.append([])
                                                try:
                                                    value_77 = local_t2p_l22880_260c3ab642_43.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = _storage._copy_722c8d56560652(value_77, False)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = _Cell("privileges")
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    local_t2p_l22882_862906d55b_47.value = _storage._store_722c8d56560652(local_t2p_l22882_862906d55b_47.value, value_81)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_76()
                                        except _Thrown as value_75:
                                            if value_75.type_key == "_exception_722c8d56560652":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l22884_79a4acfcf7_81 = _roots.bind(_Cell(value_75.value))
                                                    try:
                                                        value_83 = local_t2p_l22884_79a4acfcf7_81.get()
                                                        value_84 = _storage._copy_722c8d56560652(value_83, False)
                                                        local_t2p_l22877_69733122f6_35.value = _storage._store_722c8d56560652(local_t2p_l22877_69733122f6_35.value, value_84)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        local_t2p_l22878_d1c306cb24_36 = True
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                            else:
                                                raise
                                    except BaseException as value_75:
                                        value_74 = value_75
                                    if not isinstance(value_74, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_74):
                                                pass
                                        except BaseException as value_75:
                                            value_74 = value_75
                                    if value_74 is not None:
                                        raise value_74
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _storage._copy_722c8d56560652(value_85, False)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("standard")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_87, value_88)
                                    local_t2p_l22885_e79d82892c_89 = value_89
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _storage._copy_722c8d56560652(value_91, False)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("secure")
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_93, value_94)
                                    local_t2p_l22886_37277a5f54_95 = value_95
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _storage._copy_722c8d56560652(value_97, False)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell("bypassCSP")
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_99, value_100)
                                    local_t2p_l22887_defc2a5c43_101 = value_101
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_103 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _storage._copy_722c8d56560652(value_103, False)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("allowServiceWorkers")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_105, value_106)
                                    local_t2p_l22888_e3d62de456_107 = value_107
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _storage._copy_722c8d56560652(value_109, False)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell("supportFetchAPI")
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_111, value_112)
                                    local_t2p_l22889_112fe1114e_113 = value_113
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _storage._copy_722c8d56560652(value_115, False)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("corsEnabled")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_117, value_118)
                                    local_t2p_l22890_958a6823e4_119 = value_119
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_121 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _storage._copy_722c8d56560652(value_121, False)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("stream")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_123, value_124)
                                    local_t2p_l22891_aa7ec6a412_125 = value_125
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l22882_862906d55b_47.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _storage._copy_722c8d56560652(value_127, False)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell("codeCache")
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = fn_t2p_rt_electron_protocol_ts_flag_2652____eed49a323e(state, value_129, value_130)
                                    local_t2p_l22892_269136d4f7_131 = value_131
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l22875_bb71c2004a_28
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    _stmt_stack[-1].append(value_134)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_135 = local_t2p_l22881_c75110b566_45.get()
                                            if value_135.tag != 4:
                                                raise PortableFault(1, None)
                                            value_136 = value_135._read(0)
                                            value_137 = local_t2p_l22885_e79d82892c_89
                                            value_138 = local_t2p_l22886_37277a5f54_95
                                            value_139 = local_t2p_l22887_defc2a5c43_101
                                            value_140 = local_t2p_l22888_e3d62de456_107
                                            value_141 = local_t2p_l22889_112fe1114e_113
                                            value_142 = local_t2p_l22890_958a6823e4_119
                                            value_143 = local_t2p_l22891_aa7ec6a412_125
                                            value_144 = local_t2p_l22892_269136d4f7_131
                                            value_145 = Type_t2p_rt_electron_protocol_ts_JsProtocolSc_e57e302b50(value_136, value_137, value_138, value_139, value_140, value_141, value_142, value_143, value_144)
                                            local_t2p_l22893_2f7e0afa54_145 = _roots.bind(_Cell(value_145))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_147 = _roots.keep(local_t2p_l22893_2f7e0afa54_145)
                                        value_148 = value_147
                                    value_149 = value_134.capacity
                                    try:
                                        value_134.cells.append(_Cell(value_148))
                                        value_150 = len(value_134.cells)
                                        value_134.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                        if value_134.capacity != value_149:
                                            value_134.owner = object()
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
                                value_151 = local_t2p_l22879_cd92348cbb_37
                                value_152 = value_151 + 1.0
                                local_t2p_l22879_cd92348cbb_37 = value_152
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
                    local_t2p_l22894_45ce0d2828_152 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_154 = local_t2p_l22894_45ce0d2828_152
                            value_155 = local_t2p_l22875_bb71c2004a_28
                            if value_155 is None:
                                raise PortableFault(1, None)
                            value_156 = value_155.get()
                            value_157 = len(value_156.cells)
                            value_158 = int(value_157) & ((1 << 64) - 1)
                            value_159 = float(value_158)
                            value_160 = value_154 < value_159
                            value_161 = value_160
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_161:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_162 = local_t2p_l22875_bb71c2004a_28
                                    if value_162 is None:
                                        raise PortableFault(1, None)
                                    value_163 = value_162.get()
                                    value_164 = local_t2p_l22894_45ce0d2828_152
                                    value_165 = value_164
                                    if math.isnan(value_165):
                                        value_165 = 0
                                    elif math.isinf(value_165):
                                        value_165 = ((1 << 64) - 1) if value_165 > 0 else 0
                                    else:
                                        value_165 = int(value_165)
                                    value_166 = int(value_165) & ((1 << 64) - 1)
                                    if value_166 < 0 or value_166 >= len(value_163.cells):
                                        raise PortableFault(1, None)
                                    value_167 = value_163.cells[value_166].get()
                                    local_t2p_l22895_fe3cf3a7a1_167 = _roots.bind(_Cell(value_167))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l22895_fe3cf3a7a1_167.get()
                                    _stmt_stack[-1].append(value_169)
                                    if value_169 is None:
                                        raise PortableFault(1, None)
                                    value_170 = value_169.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = (value_170._fields[0].get() if value_170._addressed & (1 << 0) else value_170._fields[0])
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = fn_t2p_rt_electron_protocol_ts_schemeName_2_6d42f4fc80(state, value_172)
                                    value_174 = not (value_173)
                                    if value_174:
                                        def value_175():
                                            nonlocal local_t2p_l22876_8278e21a2b_33, local_t2p_l22878_d1c306cb24_36, local_t2p_l22894_45ce0d2828_152
                                            with _roots.heap.statement_context:
                                                value_176 = local_t2p_l22895_fe3cf3a7a1_167.get()
                                                _stmt_stack[-1].append(value_176)
                                                if value_176 is None:
                                                    raise PortableFault(1, None)
                                                value_177 = value_176.get()
                                                _stmt_stack[-1].append(value_177)
                                                value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                                                value_179 = "Invalid scheme name '" + value_178
                                                value_180 = value_179 + "'. Scheme names must start with an ASCII letter and contain only ASCII letters, digits, '+', '-', or '.'."
                                                value_181 = _Cell(value_180)
                                                _stmt_stack[-1].append(value_181)
                                                value_182 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_181)
                                                _stmt_stack[-1].append(value_182)
                                                raise _Return(value_182)
                                        value_175()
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
                                    value_183 = local_t2p_l22895_fe3cf3a7a1_167.get()
                                    _stmt_stack[-1].append(value_183)
                                    if value_183 is None:
                                        raise PortableFault(1, None)
                                    value_184 = value_183.get()
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = (value_184._fields[8].get() if value_184._addressed & (1 << 8) else value_184._fields[8])
                                    value_186 = value_185
                                    if value_185:
                                        value_187 = local_t2p_l22895_fe3cf3a7a1_167.get()
                                        _stmt_stack[-1].append(value_187)
                                        if value_187 is None:
                                            raise PortableFault(1, None)
                                        value_188 = value_187.get()
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = (value_188._fields[1].get() if value_188._addressed & (1 << 1) else value_188._fields[1])
                                        value_190 = not (value_189)
                                        value_186 = value_190
                                    if value_186:
                                        def value_191():
                                            nonlocal local_t2p_l22876_8278e21a2b_33, local_t2p_l22878_d1c306cb24_36, local_t2p_l22894_45ce0d2828_152
                                            with _roots.heap.statement_context:
                                                value_192 = _Cell("Code cache can only be enabled when the custom scheme is registered as standard scheme.")
                                                _stmt_stack[-1].append(value_192)
                                                value_193 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_192)
                                                _stmt_stack[-1].append(value_193)
                                                raise _Return(value_193)
                                        value_191()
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
                                value_194 = local_t2p_l22894_45ce0d2828_152
                                value_195 = value_194 + 1.0
                                local_t2p_l22894_45ce0d2828_152 = value_195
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
                        value_196 = _Vector([], 0)
                        local_t2p_l22896_e6106b031a_196 = _roots.bind(_Cell(value_196))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_198 = _roots.keep(local_t2p_l22896_e6106b031a_196)
                    value_199 = value_198
                local_t2p_l22897_5757686c08_199 = value_199
                _roots.scopes[-1].append(local_t2p_l22897_5757686c08_199)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22898_f3eba41ecc_200 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_202 = local_t2p_l22898_f3eba41ecc_200
                            value_203 = local_t2p_l22875_bb71c2004a_28
                            if value_203 is None:
                                raise PortableFault(1, None)
                            value_204 = value_203.get()
                            value_205 = len(value_204.cells)
                            value_206 = int(value_205) & ((1 << 64) - 1)
                            value_207 = float(value_206)
                            value_208 = value_202 < value_207
                            value_209 = value_208
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_209:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_210 = local_t2p_l22875_bb71c2004a_28
                                if value_210 is None:
                                    raise PortableFault(1, None)
                                value_211 = value_210.get()
                                _stmt_stack[-1].append(value_211)
                                value_212 = local_t2p_l22898_f3eba41ecc_200
                                value_213 = value_212
                                if math.isnan(value_213):
                                    value_213 = 0
                                elif math.isinf(value_213):
                                    value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                                else:
                                    value_213 = int(value_213)
                                value_214 = int(value_213) & ((1 << 64) - 1)
                                if value_214 < 0 or value_214 >= len(value_211.cells):
                                    raise PortableFault(1, None)
                                value_215 = value_211.cells[value_214].get()
                                _stmt_stack[-1].append(value_215)
                                if value_215 is None:
                                    raise PortableFault(1, None)
                                value_216 = value_215.get()
                                _stmt_stack[-1].append(value_216)
                                value_217 = (value_216._fields[1].get() if value_216._addressed & (1 << 1) else value_216._fields[1])
                                if value_217:
                                    with _roots.heap.statement_context:
                                        value_218 = local_t2p_l22897_5757686c08_199
                                        if value_218 is None:
                                            raise PortableFault(1, None)
                                        value_219 = value_218.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = local_t2p_l22875_bb71c2004a_28
                                        if value_220 is None:
                                            raise PortableFault(1, None)
                                        value_221 = value_220.get()
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = local_t2p_l22898_f3eba41ecc_200
                                        value_223 = value_222
                                        if math.isnan(value_223):
                                            value_223 = 0
                                        elif math.isinf(value_223):
                                            value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                                        else:
                                            value_223 = int(value_223)
                                        value_224 = int(value_223) & ((1 << 64) - 1)
                                        if value_224 < 0 or value_224 >= len(value_221.cells):
                                            raise PortableFault(1, None)
                                        value_225 = value_221.cells[value_224].get()
                                        _stmt_stack[-1].append(value_225)
                                        if value_225 is None:
                                            raise PortableFault(1, None)
                                        value_226 = value_225.get()
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = (value_226._fields[0].get() if value_226._addressed & (1 << 0) else value_226._fields[0])
                                        value_228 = value_219.capacity
                                        try:
                                            value_219.cells.append(_Cell(value_227))
                                            value_229 = len(value_219.cells)
                                            value_219.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
                                            if value_219.capacity != value_228:
                                                value_219.owner = object()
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
                                value_230 = local_t2p_l22898_f3eba41ecc_200
                                value_231 = value_230 + 1.0
                                local_t2p_l22898_f3eba41ecc_200 = value_231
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
                value_232 = local_t2p_l22871_f4f3530c35_0.get()
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_233)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_235 = local_t2p_l22871_f4f3530c35_0.get()
                _stmt_stack[-1].append(value_235)
                if value_235 is None:
                    raise PortableFault(1, None)
                value_236 = value_235.get()
                _stmt_stack[-1].append(value_236)
                value_237 = (value_236._fields[6].get() if value_236._addressed & (1 << 6) else value_236._fields[6])
                _stmt_stack[-1].append(value_237)
                if value_237 is None:
                    raise PortableFault(1, None)
                value_238 = value_237.get()
                _stmt_stack[-1].append(value_238)
                value_239 = (value_238._fields[1].get() if value_238._addressed & (1 << 1) else value_238._fields[1])
                _stmt_stack[-1].append(value_239)
                value_240 = local_t2p_l22875_bb71c2004a_28
                if value_239 is None:
                    raise PortableFault(1, None)
                value_241 = value_239.invoke(value_240)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_242 = local_t2p_l22871_f4f3530c35_0.get()
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_243)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22899_9973dbffc7_244 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_246 = local_t2p_l22899_9973dbffc7_244
                            value_247 = local_t2p_l22897_5757686c08_199
                            if value_247 is None:
                                raise PortableFault(1, None)
                            value_248 = value_247.get()
                            value_249 = len(value_248.cells)
                            value_250 = int(value_249) & ((1 << 64) - 1)
                            value_251 = float(value_250)
                            value_252 = value_246 < value_251
                            value_253 = value_252
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_253:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_254 = local_t2p_l22871_f4f3530c35_0.get()
                                _stmt_stack[-1].append(value_254)
                                if value_254 is None:
                                    raise PortableFault(1, None)
                                value_255 = value_254.get()
                                _stmt_stack[-1].append(value_255)
                                value_256 = (value_255._fields[8].get() if value_255._addressed & (1 << 8) else value_255._fields[8])
                                _stmt_stack[-1].append(value_256)
                                if value_256 is None:
                                    raise PortableFault(1, None)
                                value_257 = value_256.get()
                                _stmt_stack[-1].append(value_257)
                                value_258 = local_t2p_l22897_5757686c08_199
                                if value_258 is None:
                                    raise PortableFault(1, None)
                                value_259 = value_258.get()
                                _stmt_stack[-1].append(value_259)
                                value_260 = local_t2p_l22899_9973dbffc7_244
                                value_261 = value_260
                                if math.isnan(value_261):
                                    value_261 = 0
                                elif math.isinf(value_261):
                                    value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                else:
                                    value_261 = int(value_261)
                                value_262 = int(value_261) & ((1 << 64) - 1)
                                if value_262 < 0 or value_262 >= len(value_259.cells):
                                    raise PortableFault(1, None)
                                value_263 = value_259.cells[value_262].get()
                                value_264 = value_257.capacity
                                try:
                                    value_257.cells.append(_Cell(value_263))
                                    value_265 = len(value_257.cells)
                                    value_257.capacity = value_264 if value_265 <= value_264 else max(value_265, max(1, value_264 * 2))
                                    if value_257.capacity != value_264:
                                        value_257.owner = object()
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
                                value_266 = local_t2p_l22899_9973dbffc7_244
                                value_267 = value_266 + 1.0
                                local_t2p_l22899_9973dbffc7_244 = value_267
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
                value_268 = local_t2p_l22878_d1c306cb24_36
                if value_268:
                    _stmt_stack.append([])
                    try:
                        value_269 = local_t2p_l22877_69733122f6_35.get()
                        _stmt_stack[-1].append(value_269)
                        value_270 = _storage._copy_722c8d56560652(value_269, False)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_271)
                        _stmt_stack[-1].append(value_272)
                        raise _Return(value_272)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_273)
                raise _Return(value_273)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, local_t2p_l22900_1c45ea69da_0) -> bool:
    "Generated function: fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69"
    global _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69 = True
    with state._heap.frame(state, (local_t2p_l22900_1c45ea69da_0,)) as _roots:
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
                        value_3 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("https")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("file")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _roots.keep(_Vector([value_4, value_7, value_10], 3))
                        local_t2p_l22901_17291eb728_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l22901_17291eb728_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l22902_bb6aee7d43_16 = value_16
                _roots.scopes[-1].append(local_t2p_l22902_bb6aee7d43_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l22902_bb6aee7d43_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("includes")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l22902_bb6aee7d43_16
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l22900_1c45ea69da_0.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        value_29 = _Cell(value_28)
                        value_30 = _Vector([value_29], 1)
                        local_t2p_l22903_0ce0c6bf5b_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l22903_0ce0c6bf5b_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("[\"http\",\"https\",\"file\"].includes")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_26, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38)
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

_linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = False
def fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, local_t2p_l22904_739df2ed88_0, local_t2p_l22905_da5be52014_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c"
    global _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c = True
    with state._heap.frame(state, (local_t2p_l22904_739df2ed88_0, local_t2p_l22905_da5be52014_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22904_739df2ed88_0.get()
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
                    local_t2p_l22906_67a24c8441_5 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l22906_67a24c8441_5
                            value_8 = local_t2p_l22904_739df2ed88_0.get()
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
                                value_17 = local_t2p_l22904_739df2ed88_0.get()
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
                                value_21 = local_t2p_l22906_67a24c8441_5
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
                                value_27 = _storage._copy_722c8d56560652(value_26, False)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l22905_da5be52014_1.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_28, value_31)
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l22904_739df2ed88_0.get()
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = (value_34._fields[9].get() if value_34._addressed & (1 << 9) else value_34._fields[9])
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        value_37 = local_t2p_l22906_67a24c8441_5
                                        value_38 = value_37
                                        if math.isnan(value_38):
                                            value_38 = 0
                                        elif math.isinf(value_38):
                                            value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                        else:
                                            value_38 = int(value_38)
                                        value_39 = int(value_38) & ((1 << 64) - 1)
                                        if value_39 < 0 or value_39 >= len(value_36.cells):
                                            raise PortableFault(1, None)
                                        value_40 = value_36.cells[value_39].get()
                                        _roots.operands[0].append(value_40)
                                        return value_40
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
                                value_41 = local_t2p_l22906_67a24c8441_5
                                value_42 = value_41 + 1.0
                                local_t2p_l22906_67a24c8441_5 = value_42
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
                value_43 = _Cell("Illegal invocation: Function must be called on an object of type Protocol")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_43)
                _stmt_stack[-1].append(value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = _Vector([], 0)
                                local_t2p_l22907_b6bad07bd0_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l22907_b6bad07bd0_46)
                            value_49 = value_48
                        value_50 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_45, value_49))
                        local_t2p_l22908_9545ba6ac7_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l22908_9545ba6ac7_50)
                    value_53 = value_52
                _roots.operands[0].append(value_53)
                return value_53
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, local_t2p_l22909_45078a5be5_0, local_t2p_l22910_8a908983e5_1, local_t2p_l22911_86b0b91c9a_2) -> float:
    "Generated function: fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5"
    with state._heap.frame(state, (local_t2p_l22909_45078a5be5_0, local_t2p_l22910_8a908983e5_1, local_t2p_l22911_86b0b91c9a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l22912_7cab0d2968_3 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_5 = local_t2p_l22912_7cab0d2968_3
                            value_6 = local_t2p_l22909_45078a5be5_0.get()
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
                                    value_15 = local_t2p_l22909_45078a5be5_0.get()
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = local_t2p_l22912_7cab0d2968_3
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
                                    local_t2p_l22913_a0c695437a_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l22913_a0c695437a_22)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l22913_a0c695437a_22
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                    value_27 = local_t2p_l22910_8a908983e5_1.get()
                                    value_28 = value_26 == value_27
                                    value_29 = value_28
                                    if value_28:
                                        value_30 = local_t2p_l22913_a0c695437a_22
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                        value_33 = local_t2p_l22911_86b0b91c9a_2.get()
                                        value_34 = value_32 == value_33
                                        value_29 = value_34
                                    if value_29:
                                        def value_35():
                                            nonlocal local_t2p_l22912_7cab0d2968_3
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l22912_7cab0d2968_3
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
                                value_37 = local_t2p_l22912_7cab0d2968_3
                                value_38 = value_37 + 1.0
                                local_t2p_l22912_7cab0d2968_3 = value_38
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
def fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, local_t2p_l22914_08cdd07e02_0, local_t2p_l22915_13d9a0ba4f_1, local_t2p_l22916_87977ef83e_2, local_t2p_l22917_b6f7c3b0da_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b"
    global _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b, unit_6ec0dbd18efc, unit_8bbb157562b1, unit_978244ecfe9e, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b = True
    with state._heap.frame(state, (local_t2p_l22914_08cdd07e02_0, local_t2p_l22915_13d9a0ba4f_1, local_t2p_l22916_87977ef83e_2, local_t2p_l22917_b6f7c3b0da_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l22915_13d9a0ba4f_1.get()
                value_6 = value_5 == "registerProtocol"
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l22915_13d9a0ba4f_1.get()
                    value_9 = value_8 == "interceptProtocol"
                    value_7 = value_9
                local_t2p_l22918_f40ad25a49_9 = value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_11 = local_t2p_l22915_13d9a0ba4f_1.get()
                value_12 = value_11 == "unregisterProtocol"
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l22915_13d9a0ba4f_1.get()
                    value_15 = value_14 == "uninterceptProtocol"
                    value_13 = value_15
                local_t2p_l22919_096d327ce6_15 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l22915_13d9a0ba4f_1.get()
                value_18 = value_17 == "isProtocolRegistered"
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l22915_13d9a0ba4f_1.get()
                    value_21 = value_20 == "isProtocolIntercepted"
                    value_19 = value_21
                local_t2p_l22920_c382cb6712_21 = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l22918_f40ad25a49_9
                value_24 = not (value_23)
                value_25 = value_24
                if value_24:
                    value_26 = local_t2p_l22919_096d327ce6_15
                    value_27 = not (value_26)
                    value_25 = value_27
                value_28 = value_25
                if value_25:
                    value_29 = local_t2p_l22920_c382cb6712_21
                    value_30 = not (value_29)
                    value_28 = value_30
                value_31 = value_28
                if value_28:
                    value_32 = local_t2p_l22915_13d9a0ba4f_1.get()
                    value_33 = value_32 != "getSource"
                    value_31 = value_33
                value_34 = value_31
                if value_31:
                    value_35 = local_t2p_l22915_13d9a0ba4f_1.get()
                    value_36 = value_35 != "unregisterSource"
                    value_34 = value_36
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l22915_13d9a0ba4f_1.get()
                        value_38 = "t2p: Electron protocol." + value_37
                        value_39 = value_38 + " needs its source/native protocol"
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_40)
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
                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_42)
                local_t2p_l22921_29214bfd82_42 = _roots.bind(_Cell(value_42))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l22918_f40ad25a49_9
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l22917_b6f7c3b0da_3.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(1.0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l22921_29214bfd82_42.value = _storage._store_722c8d56560652(local_t2p_l22921_29214bfd82_42.value, value_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l22921_29214bfd82_42.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsIsCallable_102667____0d48ae38d9(state, value_51)
                        value_53 = not (value_52)
                        if value_53:
                            _stmt_stack.append([])
                            try:
                                value_54 = local_t2p_l22921_29214bfd82_42.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                                value_56 = value_55 == 4
                                if value_56:
                                    value_58 = local_t2p_l22921_29214bfd82_42.get()
                                    _stmt_stack[-1].append(value_58)
                                    if value_58.tag != 4:
                                        raise PortableFault(1, None)
                                    value_59 = value_58._read(0)
                                    value_57 = value_59
                                else:
                                    value_60 = local_t2p_l22921_29214bfd82_42.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _storage._read_tag_722c8d56560652(value_60, _roots.operands[-1])
                                    value_62 = value_61 == 0
                                    if value_62:
                                        value_63 = "undefined"
                                    else:
                                        value_64 = local_t2p_l22921_29214bfd82_42.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _storage._read_tag_722c8d56560652(value_64, _roots.operands[-1])
                                        value_66 = value_65 == 1
                                        if value_66:
                                            value_67 = "null"
                                        else:
                                            value_67 = ""
                                        value_63 = value_67
                                    value_57 = value_63
                                value_68 = "Error processing argument at index 1, conversion failure from " + value_57
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_69)
                                _stmt_stack[-1].append(value_70)
                                _roots.operands[0].append(value_70)
                                return value_70
                            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = local_t2p_l22917_b6f7c3b0da_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(0.0)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(False)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_75, value_76)
                local_t2p_l22922_f42d4d34a3_77 = value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l22914_08cdd07e02_0.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l22916_87977ef83e_2.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _storage._copy_722c8d56560652(value_81, False)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_80, value_83)
                _stmt_stack[-1].append(value_84)
                local_t2p_l22923_bb70c429dc_84 = value_84
                _roots.scopes[-1].append(local_t2p_l22923_bb70c429dc_84)
            except (_Return, _Thrown) as _stmt_error:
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
                value_86 = local_t2p_l22915_13d9a0ba4f_1.get()
                value_87 = value_86 == "interceptProtocol"
                value_88 = value_87
                if not value_87:
                    value_89 = local_t2p_l22915_13d9a0ba4f_1.get()
                    value_90 = value_89 == "isProtocolIntercepted"
                    value_88 = value_90
                value_91 = value_88
                if not value_88:
                    value_92 = local_t2p_l22915_13d9a0ba4f_1.get()
                    value_93 = value_92 == "uninterceptProtocol"
                    value_91 = value_93
                local_t2p_l22924_821aeffa01_93 = value_91
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l22923_bb70c429dc_84
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l22922_f42d4d34a3_77
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l22924_821aeffa01_93
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_96, value_98, value_100)
                local_t2p_l22925_a442577b6f_101 = value_101
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l22915_13d9a0ba4f_1.get()
                value_104 = value_103 == "getSource"
                if value_104:
                    _stmt_stack.append([])
                    try:
                        value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_105)
                        _roots.operands[0].append(value_105)
                        return value_105
                    except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l22915_13d9a0ba4f_1.get()
                value_107 = value_106 == "unregisterSource"
                if value_107:
                    _stmt_stack.append([])
                    try:
                        value_108 = _Cell(False)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_108)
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
                value_110 = local_t2p_l22920_c382cb6712_21
                if value_110:
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l22925_a442577b6f_101
                        value_112 = value_111 >= 0.0
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_113)
                        _stmt_stack[-1].append(value_114)
                        _roots.operands[0].append(value_114)
                        return value_114
                    except (_Return, _Thrown) as _stmt_error:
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
                value_115 = local_t2p_l22918_f40ad25a49_9
                if value_115:
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l22925_a442577b6f_101
                        value_117 = value_116 >= 0.0
                        if value_117:
                            _stmt_stack.append([])
                            try:
                                value_118 = _Cell(False)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_118)
                                _stmt_stack[-1].append(value_119)
                                _roots.operands[0].append(value_119)
                                return value_119
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_120 = local_t2p_l22923_bb70c429dc_84
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                        _stmt_stack[-1].append(value_122)
                        if value_122 is None:
                            raise PortableFault(1, None)
                        value_123 = value_122.get()
                        _stmt_stack[-1].append(value_123)
                        with _roots.heap.scope_context:
                            try:
                                value_124 = local_t2p_l22922_f42d4d34a3_77
                                value_125 = local_t2p_l22924_821aeffa01_93
                                value_126 = local_t2p_l22921_29214bfd82_42.get()
                                value_127 = _storage._copy_722c8d56560652(value_126, False)
                                value_128 = Type_t2p_rt_electron_protocol_ts_Handler_1246_38f2bb8834(value_124, value_125, value_127)
                                local_t2p_l22926_cbbacd20cc_128 = _roots.bind(_Cell(value_128))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_130 = _roots.keep(local_t2p_l22926_cbbacd20cc_128)
                            value_131 = value_130
                        value_132 = value_123.capacity
                        try:
                            value_123.cells.append(_Cell(value_131))
                            value_133 = len(value_123.cells)
                            value_123.capacity = value_132 if value_133 <= value_132 else max(value_133, max(1, value_132 * 2))
                            if value_123.capacity != value_132:
                                value_123.owner = object()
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
                        value_134 = _Cell(True)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        _roots.operands[0].append(value_135)
                        return value_135
                    except (_Return, _Thrown) as _stmt_error:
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
                value_136 = local_t2p_l22925_a442577b6f_101
                value_137 = value_136 < 0.0
                if value_137:
                    _stmt_stack.append([])
                    try:
                        value_138 = _Cell(False)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_138)
                        _stmt_stack[-1].append(value_139)
                        _roots.operands[0].append(value_139)
                        return value_139
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_140 = _Vector([], 0)
                        local_t2p_l22927_e42ddcd115_140 = _roots.bind(_Cell(value_140))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l22927_e42ddcd115_140)
                    value_143 = value_142
                local_t2p_l22928_c02223746d_143 = value_143
                _roots.scopes[-1].append(local_t2p_l22928_c02223746d_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22929_adf0df76bc_144 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_146 = local_t2p_l22929_adf0df76bc_144
                            value_147 = local_t2p_l22923_bb70c429dc_84
                            if value_147 is None:
                                raise PortableFault(1, None)
                            value_148 = value_147.get()
                            value_149 = (value_148._fields[1].get() if value_148._addressed & (1 << 1) else value_148._fields[1])
                            if value_149 is None:
                                raise PortableFault(1, None)
                            value_150 = value_149.get()
                            value_151 = len(value_150.cells)
                            value_152 = int(value_151) & ((1 << 64) - 1)
                            value_153 = float(value_152)
                            value_154 = value_146 < value_153
                            value_155 = value_154
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_155:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_156 = local_t2p_l22929_adf0df76bc_144
                                value_157 = local_t2p_l22925_a442577b6f_101
                                value_158 = value_156 != value_157
                                if value_158:
                                    with _roots.heap.statement_context:
                                        value_159 = local_t2p_l22928_c02223746d_143
                                        if value_159 is None:
                                            raise PortableFault(1, None)
                                        value_160 = value_159.get()
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = local_t2p_l22923_bb70c429dc_84
                                        if value_161 is None:
                                            raise PortableFault(1, None)
                                        value_162 = value_161.get()
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = (value_162._fields[1].get() if value_162._addressed & (1 << 1) else value_162._fields[1])
                                        _stmt_stack[-1].append(value_163)
                                        if value_163 is None:
                                            raise PortableFault(1, None)
                                        value_164 = value_163.get()
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = local_t2p_l22929_adf0df76bc_144
                                        value_166 = value_165
                                        if math.isnan(value_166):
                                            value_166 = 0
                                        elif math.isinf(value_166):
                                            value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                                        else:
                                            value_166 = int(value_166)
                                        value_167 = int(value_166) & ((1 << 64) - 1)
                                        if value_167 < 0 or value_167 >= len(value_164.cells):
                                            raise PortableFault(1, None)
                                        value_168 = value_164.cells[value_167].get()
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = value_160.capacity
                                        try:
                                            value_160.cells.append(_Cell(value_168))
                                            value_170 = len(value_160.cells)
                                            value_160.capacity = value_169 if value_170 <= value_169 else max(value_170, max(1, value_169 * 2))
                                            if value_160.capacity != value_169:
                                                value_160.owner = object()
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
                                value_171 = local_t2p_l22929_adf0df76bc_144
                                value_172 = value_171 + 1.0
                                local_t2p_l22929_adf0df76bc_144 = value_172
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
                value_173 = None
                try:
                    value_175 = local_t2p_l22923_bb70c429dc_84
                    if value_175 is None:
                        raise PortableFault(1, None)
                    value_176 = value_175.get()
                    value_174 = value_176
                except PortableFault as value_177:
                    value_173 = value_177
                    value_174 = None
                value_178 = local_t2p_l22928_c02223746d_143
                if value_173 is not None:
                    raise value_173
                value_174._cell(1).value = value_178
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_179 = _Cell(True)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_179)
                _stmt_stack[-1].append(value_180)
                _roots.operands[0].append(value_180)
                return value_180
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, local_t2p_l22930_ed6d1a4511_0, local_t2p_l22931_e0e20e997b_1, local_t2p_l22932_7f9845c7f1_2, local_t2p_l22933_7d70d890ce_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2"
    global _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2 = True
    with state._heap.frame(state, (local_t2p_l22930_ed6d1a4511_0, local_t2p_l22931_e0e20e997b_1, local_t2p_l22932_7f9845c7f1_2, local_t2p_l22933_7d70d890ce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22930_ed6d1a4511_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22931_e0e20e997b_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l22934_6ee178d498_10 = value_10
                _roots.scopes[-1].append(local_t2p_l22934_6ee178d498_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l22934_6ee178d498_10
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("call")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l22935_6244cae090_16 = value_16
                _roots.scopes[-1].append(local_t2p_l22935_6244cae090_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l22935_6244cae090_16
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l22934_6ee178d498_10
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                with _roots.heap.scope_context:
                    try:
                        value_24 = local_t2p_l22930_ed6d1a4511_0.get()
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        value_26 = _Cell(value_25)
                        value_27 = local_t2p_l22932_7f9845c7f1_2.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        value_29 = _Cell(value_28)
                        value_30 = _Vector([value_26, value_29], 2)
                        local_t2p_l22936_bc6cb48d51_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l22936_bc6cb48d51_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l22933_7d70d890ce_3.get()
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_23, value_34, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, local_t2p_l22937_b616d72d1e_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_resultError__66579973cf"
    global _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf, unit_232313f05355, unit_7b3fe7ddb961, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_electron_protocol_ts_resultError__66579973cf = True
    with state._heap.frame(state, (local_t2p_l22937_b616d72d1e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_2)
                local_t2p_l22938_1d4f179fca_2 = value_2
                _roots.scopes[-1].append(local_t2p_l22938_1d4f179fca_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l22938_1d4f179fca_2
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("error")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22937_b616d72d1e_0.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l22938_1d4f179fca_2
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _roots.operands[0].append(value_14)
                return value_14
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
def fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, local_t2p_l22939_1a427ef743_0, local_t2p_l22940_195fff8325_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723"
    global _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723, unit_51fda80c043a, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723 = True
    with state._heap.frame(state, (local_t2p_l22939_1a427ef743_0, local_t2p_l22940_195fff8325_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Protocol.handler")
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l22939_1a427ef743_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l22940_195fff8325_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                def value_9(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        value_12 = capture1.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, True)
                        value_14 = _Cell(value_13)
                        return value_9(value_11, value_14)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222), (state, capture0, capture1,))
                value_15 = _roots.keep(value_9(value_5, value_8))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_3, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l22941_10bfa4e241_17 = value_17
                _roots.scopes[-1].append(local_t2p_l22941_10bfa4e241_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l22941_10bfa4e241_17
                value_20 = _storage._read_tag_722c8d56560652(value_19, _roots.operands[-1])
                value_21 = value_20 == 7
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = None
                        try:
                            value_24 = local_t2p_l22941_10bfa4e241_17
                            if value_24.tag != 7:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            _stmt_stack[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _stmt_stack[-1].append(value_26)
                            value_23 = value_26
                        except PortableFault as value_27:
                            value_22 = value_27
                            value_23 = None
                        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunctionConstructo_1094242ea3(state)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("prototype")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        if value_22 is not None:
                            raise value_22
                        value_23._cell(0).value = _storage._store_722c8d56560652(value_23._cell(0).value, value_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l22941_10bfa4e241_17
                value_33 = _storage._copy_722c8d56560652(value_32, False)
                _roots.operands[0].append(value_33)
                return value_33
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
def fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, local_t2p_l22942_3bb344dcfc_0, local_t2p_l22943_8066fea902_1, local_t2p_l22944_791b542ab9_2, local_t2p_l22945_47f57be449_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9"
    global _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9 = True
    with state._heap.frame(state, (local_t2p_l22942_3bb344dcfc_0, local_t2p_l22943_8066fea902_1, local_t2p_l22944_791b542ab9_2, local_t2p_l22945_47f57be449_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22942_3bb344dcfc_0.get()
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
                value_8 = local_t2p_l22945_47f57be449_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l22946_3cf5b72e32_11 = value_11
                _roots.scopes[-1].append(local_t2p_l22946_3cf5b72e32_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l22946_3cf5b72e32_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_t2p_rt_electron_protocol_ts_builtIn_4719_c80ee5ad69(state, value_15)
                local_t2p_l22947_9076c66a7d_16 = value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l22943_8066fea902_1.get()
                value_19 = value_18 == "handle"
                if value_19:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l22944_791b542ab9_2.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _storage._copy_722c8d56560652(value_20, False)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l22947_9076c66a7d_16
                            if value_23:
                                value_24 = "interceptProtocol"
                            else:
                                value_24 = "registerProtocol"
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l22948_d48e0c7bd1_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l22948_d48e0c7bd1_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l22948_d48e0c7bd1_26
                            value_29 = _storage._copy_722c8d56560652(value_28, False)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("call")
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            local_t2p_l22949_8caee213cc_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l22949_8caee213cc_32)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l22942_3bb344dcfc_0.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l22945_47f57be449_3.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(1.0)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = fn_t2p_rt_electron_protocol_ts_adapter_7381_949aced723(state, value_35, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l22950_4dbe8a6c37_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l22950_4dbe8a6c37_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l22949_8caee213cc_32
                            value_44 = _storage._copy_722c8d56560652(value_43, False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l22948_d48e0c7bd1_26
                            value_47 = _storage._copy_722c8d56560652(value_46, False)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            with _roots.heap.scope_context:
                                try:
                                    value_49 = local_t2p_l22944_791b542ab9_2.get()
                                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                                    value_51 = _Cell(value_50)
                                    value_52 = local_t2p_l22946_3cf5b72e32_11
                                    value_53 = _storage._copy_722c8d56560652(value_52, False)
                                    value_54 = _Cell(value_53)
                                    value_55 = local_t2p_l22950_4dbe8a6c37_41
                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                    value_57 = _Cell(value_56)
                                    value_58 = _Vector([value_51, value_54, value_57], 3)
                                    local_t2p_l22951_559fc677f0_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = _roots.keep(local_t2p_l22951_559fc677f0_58)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(True)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_45, value_48, value_62, value_63, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66)
                            value_68 = not (value_67)
                            if value_68:
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l22946_3cf5b72e32_11
                                    value_70 = _storage._copy_722c8d56560652(value_69, False)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_71)
                                    value_73 = "Failed to register protocol: " + value_72
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_74)
                                    _stmt_stack[-1].append(value_75)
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
                            value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_76)
                            _roots.operands[0].append(value_76)
                            return value_76
                        except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l22943_8066fea902_1.get()
                value_78 = value_77 == "unhandle"
                if value_78:
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l22944_791b542ab9_2.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _storage._copy_722c8d56560652(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l22947_9076c66a7d_16
                        if value_82:
                            value_83 = "uninterceptProtocol"
                        else:
                            value_83 = "unregisterProtocol"
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l22946_3cf5b72e32_11
                        value_86 = _storage._copy_722c8d56560652(value_85, False)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                        _stmt_stack[-1].append(value_88)
                        value_89 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_81, value_84, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90)
                        value_92 = not (value_91)
                        value_93 = value_92
                        if value_92:
                            value_94 = local_t2p_l22944_791b542ab9_2.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _storage._copy_722c8d56560652(value_94, False)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell("unregisterSource")
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l22944_791b542ab9_2.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _storage._copy_722c8d56560652(value_100, False)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            with _roots.heap.scope_context:
                                try:
                                    value_103 = local_t2p_l22946_3cf5b72e32_11
                                    value_104 = _storage._copy_722c8d56560652(value_103, False)
                                    value_105 = _Cell(value_104)
                                    value_106 = _Vector([value_105], 1)
                                    local_t2p_l22952_631a0da801_106 = _roots.bind(_Cell(value_106))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_108 = _roots.keep(local_t2p_l22952_631a0da801_106)
                                value_109 = value_108
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell("this.unregisterSource")
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(True)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_99, value_102, value_110, value_111, value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_114)
                            value_116 = not (value_115)
                            value_93 = value_116
                        if value_93:
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l22946_3cf5b72e32_11
                                value_118 = _storage._copy_722c8d56560652(value_117, False)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_119)
                                value_121 = "Failed to unhandle protocol: " + value_120
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = fn_t2p_rt_electron_protocol_ts_fail_2024____5014920399(state, value_122)
                                _stmt_stack[-1].append(value_123)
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
                        value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_124)
                        _roots.operands[0].append(value_124)
                        return value_124
                    except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l22944_791b542ab9_2.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _storage._copy_722c8d56560652(value_125, False)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l22947_9076c66a7d_16
                if value_128:
                    value_129 = "isProtocolIntercepted"
                else:
                    value_129 = "isProtocolRegistered"
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l22946_3cf5b72e32_11
                value_132 = _storage._copy_722c8d56560652(value_131, False)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("(intermediate value)(intermediate value)(intermediate value).call")
                _stmt_stack[-1].append(value_134)
                value_135 = fn_t2p_rt_electron_protocol_ts_methodCall_7_809c26f1e2(state, value_127, value_130, value_133, value_134)
                _stmt_stack[-1].append(value_135)
                local_t2p_l22953_9ac6af9712_135 = value_135
                _roots.scopes[-1].append(local_t2p_l22953_9ac6af9712_135)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l22953_9ac6af9712_135
                value_138 = _storage._copy_722c8d56560652(value_137, False)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_139)
                if value_140:
                    value_142 = local_t2p_l22953_9ac6af9712_135
                    value_143 = _storage._copy_722c8d56560652(value_142, False)
                    _stmt_stack[-1].append(value_143)
                    value_141 = value_143
                else:
                    value_144 = local_t2p_l22944_791b542ab9_2.get()
                    _stmt_stack[-1].append(value_144)
                    value_145 = _storage._copy_722c8d56560652(value_144, False)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = _Cell("getSource")
                    _stmt_stack[-1].append(value_147)
                    value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_146, value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l22944_791b542ab9_2.get()
                    _stmt_stack[-1].append(value_150)
                    value_151 = _storage._copy_722c8d56560652(value_150, False)
                    _stmt_stack[-1].append(value_151)
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    with _roots.heap.scope_context:
                        try:
                            value_153 = local_t2p_l22946_3cf5b72e32_11
                            value_154 = _storage._copy_722c8d56560652(value_153, False)
                            value_155 = _Cell(value_154)
                            value_156 = _Vector([value_155], 1)
                            local_t2p_l22954_2d5537f96f_156 = _roots.bind(_Cell(value_156))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_158 = _roots.keep(local_t2p_l22954_2d5537f96f_156)
                        value_159 = value_158
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = _Cell("this.getSource")
                    _stmt_stack[-1].append(value_161)
                    value_162 = _Cell(True)
                    _stmt_stack[-1].append(value_162)
                    value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_149, value_152, value_160, value_161, value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                    _stmt_stack[-1].append(value_165)
                    value_166 = _Cell(value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_164, value_166)
                    value_168 = not (value_167)
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_169)
                    _stmt_stack[-1].append(value_170)
                    value_141 = value_170
                _roots.operands[0].append(value_141)
                return value_141
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, local_t2p_l22955_c444ca017b_0, local_t2p_l22956_4e5caff11d_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a"
    global _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a, unit_1827dcb0993c, unit_6ec0dbd18efc, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a = True
    with state._heap.frame(state, (local_t2p_l22955_c444ca017b_0, local_t2p_l22956_4e5caff11d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_6af1fecb40(state)
                _stmt_stack[-1].append(value_3)
                local_t2p_l22957_da9a893ae1_3 = value_3
                _roots.scopes[-1].append(local_t2p_l22957_da9a893ae1_3)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22958_690778fb13_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l22958_690778fb13_4
                            value_7 = local_t2p_l22957_da9a893ae1_3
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
                                value_14 = local_t2p_l22957_da9a893ae1_3
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l22958_690778fb13_4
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
                                value_22 = local_t2p_l22955_c444ca017b_0.get()
                                value_23 = value_21 == value_22
                                if value_23:
                                    with _roots.heap.statement_context:
                                        value_24 = local_t2p_l22957_da9a893ae1_3
                                        if value_24 is None:
                                            raise PortableFault(1, None)
                                        value_25 = value_24.get()
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = local_t2p_l22958_690778fb13_4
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
                                        value_31 = local_t2p_l22956_4e5caff11d_1.get()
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
                                value_34 = local_t2p_l22958_690778fb13_4
                                value_35 = value_34 + 1.0
                                local_t2p_l22958_690778fb13_4 = value_35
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
                value_36 = local_t2p_l22955_c444ca017b_0.get()
                value_37 = "t2p: protocol native metadata absent: " + value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38)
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
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b(state, local_t2p_l22959_2444fd603f_0, local_t2p_l22960_742a1e4fa3_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b, unit_1827dcb0993c, unit_232313f05355, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_d0555a11aee2, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_metadata_02d49c4d1c as unit_1827dcb0993c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_69e8dc277b = True
    with state._heap.frame(state, (local_t2p_l22959_2444fd603f_0, local_t2p_l22960_742a1e4fa3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l22961_b9f925a7db_11 = value_11
                _roots.scopes[-1].append(local_t2p_l22961_b9f925a7db_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l22961_b9f925a7db_11
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l22962_a1a263b472_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_22)
                local_t2p_l22963_48757445b6_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l22962_a1a263b472_20.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_26, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l22964_88eeb8af40_31 = value_31
                _roots.scopes[-1].append(local_t2p_l22964_88eeb8af40_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_33 = local_t2p_l22963_48757445b6_22.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _storage._copy_722c8d56560652(value_33, False)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l22964_88eeb8af40_31
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l22962_a1a263b472_20.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l22960_742a1e4fa3_1.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l22959_2444fd603f_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = fn_t2p_rt_electron_protocol_ts_absent_1750__ee2b243e54(state)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l22960_742a1e4fa3_1.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        with _roots.heap.scope_context:
                            try:
                                value_48 = _Vector([], 0)
                                local_t2p_l22965_c79d5804e4_48 = _roots.bind(_Cell(value_48))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = _roots.keep(local_t2p_l22965_c79d5804e4_48)
                            value_51 = value_50
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l22964_88eeb8af40_31
                                        value_53 = _storage._copy_722c8d56560652(value_52, False)
                                        _stmt_stack[-1].append(value_53)
                                        def value_54():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_55 = _Vector([], 0)
                                                    local_t2p_l22966_c94438dd9b_55 = _roots.bind(_Cell(value_55))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_57 = _roots.keep(local_t2p_l22966_c94438dd9b_55)
                                                value_58 = value_57
                                            return value_58
                                        value_59 = _roots.keep(value_54())
                                        value_60 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_53, value_59))
                                        local_t2p_l22967_68ae68512e_60 = _roots.bind(_Cell(value_60))
                                    value_62 = _roots.keep(local_t2p_l22967_68ae68512e_60)
                                    value_63 = value_62
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = _roots.keep(_Vector([value_64], 1))
                                local_t2p_l22968_f4bb5b6de7_65 = _roots.bind(_Cell(value_65))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_67 = _roots.keep(local_t2p_l22968_f4bb5b6de7_65)
                            value_68 = value_67
                        value_69 = local_t2p_l22964_88eeb8af40_31
                        value_70 = _storage._copy_722c8d56560652(value_69, False)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        def value_72(capture0):
                            def invoke():
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, capture0)
                            def clone():
                                value_73 = capture0.get()
                                value_74 = _storage._copy_722c8d56560652(value_73, True)
                                value_75 = _Cell(value_74)
                                return value_72(value_75)
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7), (state, capture0,))
                        value_76 = _roots.keep(value_72(value_71))
                        value_77 = _roots.keep(Type_t2p_rt_electron_protocol_ts_JsElectronPr_16f8162889(value_34, value_36, value_38, value_39, value_41, value_42, value_43, value_47, value_51, value_68, value_76, True))
                        local_t2p_l22969_68caa8cb99_77 = _roots.bind(_Cell(value_77))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = _roots.keep(local_t2p_l22969_68caa8cb99_77)
                    value_80 = value_79
                local_t2p_l22970_b883a740a6_80 = _roots.bind(_Cell(value_80))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = None
                try:
                    value_84 = local_t2p_l22970_b883a740a6_80.get()
                    _stmt_stack[-1].append(value_84)
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    _stmt_stack[-1].append(value_85)
                    value_83 = value_85
                except PortableFault as value_86:
                    value_82 = value_86
                    value_83 = None
                value_87 = local_t2p_l22964_88eeb8af40_31
                value_88 = _storage._copy_722c8d56560652(value_87, False)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l22970_b883a740a6_80.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                def value_92(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, capture0, capture1)
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _storage._copy_722c8d56560652(value_93, True)
                        value_95 = _Cell(value_94)
                        value_96 = capture1.get()
                        value_97 = _Cell(value_96)
                        return value_92(value_95, value_97)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3), (state, capture0, capture1,))
                value_98 = _roots.keep(value_92(value_89, value_91))
                if value_82 is not None:
                    raise value_82
                value_83._cell(10).value = value_98
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l22964_88eeb8af40_31
                value_100 = _storage._read_tag_722c8d56560652(value_99, _roots.operands[-1])
                value_101 = value_100 == 7
                if value_101:
                    try:
                        value_102 = None
                        try:
                            value_104 = local_t2p_l22964_88eeb8af40_31
                            if value_104.tag != 7:
                                raise PortableFault(1, None)
                            value_105 = value_104._read(0)
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105.get()
                            value_103 = value_106
                        except PortableFault as value_107:
                            value_102 = value_107
                            value_103 = None
                        if value_102 is not None:
                            raise value_102
                        value_103._cell(10).value = True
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
                value_108 = _Cell("Protocol.base.constructor")
                _stmt_stack[-1].append(value_108)
                def value_109():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_109()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa), (state, ))
                value_110 = _roots.keep(value_109())
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_108, value_111)
                _stmt_stack[-1].append(value_112)
                local_t2p_l22971_a4d9a9424c_112 = value_112
                _roots.scopes[-1].append(local_t2p_l22971_a4d9a9424c_112)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l22961_b9f925a7db_11
                value_115 = _storage._copy_722c8d56560652(value_114, False)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("constructor")
                _stmt_stack[-1].append(value_117)
                value_118 = local_t2p_l22971_a4d9a9424c_112
                value_119 = _storage._copy_722c8d56560652(value_118, False)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(False)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(True)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_116, value_117, value_120, value_121, value_122, value_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = local_t2p_l22971_a4d9a9424c_112
                value_126 = _storage._read_tag_722c8d56560652(value_125, _roots.operands[-1])
                value_127 = value_126 == 7
                if value_127:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l22972_7e20bd8aae_127 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_129 = local_t2p_l22972_7e20bd8aae_127
                                    value_130 = local_t2p_l22971_a4d9a9424c_112
                                    if value_130.tag != 7:
                                        raise PortableFault(1, None)
                                    value_131 = value_130._read(0)
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131.get()
                                    value_133 = (value_132._fields[3].get() if value_132._addressed & (1 << 3) else value_132._fields[3])
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    value_135 = len(value_134.cells)
                                    value_136 = int(value_135) & ((1 << 64) - 1)
                                    value_137 = float(value_136)
                                    value_138 = value_129 < value_137
                                    value_139 = value_138
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_139:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_140 = local_t2p_l22971_a4d9a9424c_112
                                            if value_140.tag != 7:
                                                raise PortableFault(1, None)
                                            value_141 = value_140._read(0)
                                            if value_141 is None:
                                                raise PortableFault(1, None)
                                            value_142 = value_141.get()
                                            value_143 = (value_142._fields[3].get() if value_142._addressed & (1 << 3) else value_142._fields[3])
                                            if value_143 is None:
                                                raise PortableFault(1, None)
                                            value_144 = value_143.get()
                                            value_145 = local_t2p_l22972_7e20bd8aae_127
                                            value_146 = value_145
                                            if math.isnan(value_146):
                                                value_146 = 0
                                            elif math.isinf(value_146):
                                                value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                            else:
                                                value_146 = int(value_146)
                                            value_147 = int(value_146) & ((1 << 64) - 1)
                                            if value_147 < 0 or value_147 >= len(value_144.cells):
                                                raise PortableFault(1, None)
                                            value_148 = value_144.cells[value_147].get()
                                            local_t2p_l22973_14a17267f2_148 = _roots.bind(_Cell(value_148))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_150 = local_t2p_l22973_14a17267f2_148.get()
                                            if value_150 is None:
                                                raise PortableFault(1, None)
                                            value_151 = value_150.get()
                                            value_152 = (value_151._fields[0].get() if value_151._addressed & (1 << 0) else value_151._fields[0])
                                            value_153 = _storage._copy_722c8d56560652(value_152, False)
                                            local_t2p_l22974_2917ab19a5_153 = value_153
                                            _roots.scopes[-1].append(local_t2p_l22974_2917ab19a5_153)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_155 = local_t2p_l22974_2917ab19a5_153
                                            value_156 = _storage._read_tag_722c8d56560652(value_155, _roots.operands[-1])
                                            value_157 = value_156 == 4
                                            value_158 = value_157
                                            if value_157:
                                                value_159 = local_t2p_l22974_2917ab19a5_153
                                                if value_159.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_160 = value_159._read(0)
                                                value_161 = value_160 == "prototype"
                                                value_158 = value_161
                                            if value_158:
                                                def value_162():
                                                    nonlocal local_t2p_l22972_7e20bd8aae_127
                                                    try:
                                                        value_163 = None
                                                        try:
                                                            value_165 = local_t2p_l22973_14a17267f2_148.get()
                                                            if value_165 is None:
                                                                raise PortableFault(1, None)
                                                            value_166 = value_165.get()
                                                            value_164 = value_166
                                                        except PortableFault as value_167:
                                                            value_163 = value_167
                                                            value_164 = None
                                                        if value_163 is not None:
                                                            raise value_163
                                                        value_164._cell(8).value = "native Protocol ancestor prototype needs its template protocol"
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_162()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_168 = local_t2p_l22972_7e20bd8aae_127
                                        value_169 = value_168 + 1.0
                                        local_t2p_l22972_7e20bd8aae_127 = value_169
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
                value_170 = None
                try:
                    value_172 = local_t2p_l22970_b883a740a6_80.get()
                    _stmt_stack[-1].append(value_172)
                    if value_172 is None:
                        raise PortableFault(1, None)
                    value_173 = value_172.get()
                    _stmt_stack[-1].append(value_173)
                    value_171 = value_173
                except PortableFault as value_174:
                    value_170 = value_174
                    value_171 = None
                value_175 = _Cell("Protocol")
                _stmt_stack[-1].append(value_175)
                def value_176():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_176()
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb), (state, ))
                value_177 = _roots.keep(value_176())
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_175, value_178)
                _stmt_stack[-1].append(value_179)
                if value_170 is not None:
                    raise value_170
                value_171._cell(3).value = _storage._store_722c8d56560652(value_171._cell(3).value, value_179)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_180 = local_t2p_l22970_b883a740a6_80.get()
                _stmt_stack[-1].append(value_180)
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180.get()
                _stmt_stack[-1].append(value_181)
                value_182 = (value_181._fields[3].get() if value_181._addressed & (1 << 3) else value_181._fields[3])
                _stmt_stack[-1].append(value_182)
                value_183 = _storage._copy_722c8d56560652(value_182, False)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("prototype")
                _stmt_stack[-1].append(value_185)
                value_186 = local_t2p_l22962_a1a263b472_20.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _storage._copy_722c8d56560652(value_186, False)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(False)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(True)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(False)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_184, value_185, value_188, value_189, value_190, value_191)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_193 = unit_1827dcb0993c.fn_t2p_rt_electron_protocol_metadata_ts_jsP_e9a5763da9(state)
                _stmt_stack[-1].append(value_193)
                local_t2p_l22975_1244b73f8b_193 = value_193
                _roots.scopes[-1].append(local_t2p_l22975_1244b73f8b_193)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l22976_8451bcd3f7_194 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_196 = local_t2p_l22976_8451bcd3f7_194
                            value_197 = local_t2p_l22975_1244b73f8b_193
                            if value_197 is None:
                                raise PortableFault(1, None)
                            value_198 = value_197.get()
                            value_199 = len(value_198.cells)
                            value_200 = int(value_199) & ((1 << 64) - 1)
                            value_201 = float(value_200)
                            value_202 = value_196 < value_201
                            value_203 = value_202
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_203:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_204 = local_t2p_l22975_1244b73f8b_193
                                    if value_204 is None:
                                        raise PortableFault(1, None)
                                    value_205 = value_204.get()
                                    value_206 = local_t2p_l22976_8451bcd3f7_194
                                    value_207 = value_206
                                    if math.isnan(value_207):
                                        value_207 = 0
                                    elif math.isinf(value_207):
                                        value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                                    else:
                                        value_207 = int(value_207)
                                    value_208 = int(value_207) & ((1 << 64) - 1)
                                    if value_208 < 0 or value_208 >= len(value_205.cells):
                                        raise PortableFault(1, None)
                                    value_209 = value_205.cells[value_208].get()
                                    local_t2p_l22977_3087aa5603_209 = _roots.bind(_Cell(value_209))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_211 = local_t2p_l22977_3087aa5603_209.get()
                                    if value_211 is None:
                                        raise PortableFault(1, None)
                                    value_212 = value_211.get()
                                    value_213 = (value_212._fields[1].get() if value_212._addressed & (1 << 1) else value_212._fields[1])
                                    local_t2p_l22978_8a373ad97d_213 = value_213
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_215 = local_t2p_l22977_3087aa5603_209.get()
                                    _stmt_stack[-1].append(value_215)
                                    if value_215 is None:
                                        raise PortableFault(1, None)
                                    value_216 = value_215.get()
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = (value_216._fields[0].get() if value_216._addressed & (1 << 0) else value_216._fields[0])
                                    value_218 = value_217 == "Protocol.prototype"
                                    if value_218:
                                        def value_219():
                                            nonlocal local_t2p_l22976_8451bcd3f7_194, local_t2p_l22978_8a373ad97d_213
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_220 = local_t2p_l22978_8a373ad97d_213
                                                    value_221 = value_220 == "constructor"
                                                    if value_221:
                                                        value_223 = local_t2p_l22970_b883a740a6_80.get()
                                                        _stmt_stack[-1].append(value_223)
                                                        if value_223 is None:
                                                            raise PortableFault(1, None)
                                                        value_224 = value_223.get()
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = (value_224._fields[3].get() if value_224._addressed & (1 << 3) else value_224._fields[3])
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = _storage._copy_722c8d56560652(value_225, False)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_222 = value_226
                                                    else:
                                                        value_227 = local_t2p_l22978_8a373ad97d_213
                                                        value_228 = "Protocol.prototype." + value_227
                                                        value_229 = _Cell(value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = local_t2p_l22970_b883a740a6_80.get()
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell(value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = local_t2p_l22978_8a373ad97d_213
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        def value_234(capture0, capture1):
                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_235 = capture0.get()
                                                                value_236 = _Cell(value_235)
                                                                value_237 = capture1.get()
                                                                value_238 = _Cell(value_237)
                                                                return value_234(value_236, value_238)
                                                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a), (state, capture0, capture1,))
                                                        value_239 = _roots.keep(value_234(value_231, value_233))
                                                        value_240 = _Cell(value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_229, value_240)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_222 = value_241
                                                    local_t2p_l22979_660d369e07_241 = value_222
                                                    _roots.scopes[-1].append(local_t2p_l22979_660d369e07_241)
                                                with _roots.heap.statement_context:
                                                    value_243 = local_t2p_l22962_a1a263b472_20.get()
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = _storage._copy_722c8d56560652(value_243, False)
                                                    _stmt_stack[-1].append(value_244)
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = local_t2p_l22978_8a373ad97d_213
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = local_t2p_l22979_660d369e07_241
                                                    value_249 = _storage._copy_722c8d56560652(value_248, False)
                                                    _stmt_stack[-1].append(value_249)
                                                    value_250 = _Cell(value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = local_t2p_l22977_3087aa5603_209.get()
                                                    _stmt_stack[-1].append(value_251)
                                                    if value_251 is None:
                                                        raise PortableFault(1, None)
                                                    value_252 = value_251.get()
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = (value_252._fields[2].get() if value_252._addressed & (1 << 2) else value_252._fields[2])
                                                    value_254 = _Cell(value_253)
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = local_t2p_l22977_3087aa5603_209.get()
                                                    _stmt_stack[-1].append(value_255)
                                                    if value_255 is None:
                                                        raise PortableFault(1, None)
                                                    value_256 = value_255.get()
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = (value_256._fields[4].get() if value_256._addressed & (1 << 4) else value_256._fields[4])
                                                    value_258 = _Cell(value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = local_t2p_l22977_3087aa5603_209.get()
                                                    _stmt_stack[-1].append(value_259)
                                                    if value_259 is None:
                                                        raise PortableFault(1, None)
                                                    value_260 = value_259.get()
                                                    _stmt_stack[-1].append(value_260)
                                                    value_261 = (value_260._fields[3].get() if value_260._addressed & (1 << 3) else value_260._fields[3])
                                                    value_262 = _Cell(value_261)
                                                    _stmt_stack[-1].append(value_262)
                                                    value_263 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_245, value_247, value_250, value_254, value_258, value_262)
                                        value_219()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_264 = local_t2p_l22977_3087aa5603_209.get()
                                    _stmt_stack[-1].append(value_264)
                                    if value_264 is None:
                                        raise PortableFault(1, None)
                                    value_265 = value_264.get()
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = (value_265._fields[0].get() if value_265._addressed & (1 << 0) else value_265._fields[0])
                                    value_267 = value_266 == "protocol"
                                    if value_267:
                                        def value_268():
                                            nonlocal local_t2p_l22976_8451bcd3f7_194, local_t2p_l22978_8a373ad97d_213
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_269 = local_t2p_l22978_8a373ad97d_213
                                                    value_270 = "protocol." + value_269
                                                    value_271 = _Cell(value_270)
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = local_t2p_l22970_b883a740a6_80.get()
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = _Cell(value_272)
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = local_t2p_l22978_8a373ad97d_213
                                                    value_275 = _Cell(value_274)
                                                    _stmt_stack[-1].append(value_275)
                                                    def value_276(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_277 = capture0.get()
                                                            value_278 = _Cell(value_277)
                                                            value_279 = capture1.get()
                                                            value_280 = _Cell(value_279)
                                                            return value_276(value_278, value_280)
                                                        return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76), (state, capture0, capture1,))
                                                    value_281 = _roots.keep(value_276(value_273, value_275))
                                                    value_282 = _Cell(value_281)
                                                    _stmt_stack[-1].append(value_282)
                                                    value_283 = fn_t2p_rt_electron_protocol_ts_callable_111_2a5e9e456a(state, value_271, value_282)
                                                    _stmt_stack[-1].append(value_283)
                                                    local_t2p_l22980_c415b0fb53_283 = value_283
                                                    _roots.scopes[-1].append(local_t2p_l22980_c415b0fb53_283)
                                                with _roots.heap.statement_context:
                                                    value_285 = local_t2p_l22963_48757445b6_22.get()
                                                    _stmt_stack[-1].append(value_285)
                                                    value_286 = _storage._copy_722c8d56560652(value_285, False)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = _Cell(value_286)
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = local_t2p_l22978_8a373ad97d_213
                                                    value_289 = _Cell(value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = local_t2p_l22980_c415b0fb53_283
                                                    value_291 = _storage._copy_722c8d56560652(value_290, False)
                                                    _stmt_stack[-1].append(value_291)
                                                    value_292 = _Cell(value_291)
                                                    _stmt_stack[-1].append(value_292)
                                                    value_293 = local_t2p_l22977_3087aa5603_209.get()
                                                    _stmt_stack[-1].append(value_293)
                                                    if value_293 is None:
                                                        raise PortableFault(1, None)
                                                    value_294 = value_293.get()
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = (value_294._fields[2].get() if value_294._addressed & (1 << 2) else value_294._fields[2])
                                                    value_296 = _Cell(value_295)
                                                    _stmt_stack[-1].append(value_296)
                                                    value_297 = local_t2p_l22977_3087aa5603_209.get()
                                                    _stmt_stack[-1].append(value_297)
                                                    if value_297 is None:
                                                        raise PortableFault(1, None)
                                                    value_298 = value_297.get()
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = (value_298._fields[4].get() if value_298._addressed & (1 << 4) else value_298._fields[4])
                                                    value_300 = _Cell(value_299)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = local_t2p_l22977_3087aa5603_209.get()
                                                    _stmt_stack[-1].append(value_301)
                                                    if value_301 is None:
                                                        raise PortableFault(1, None)
                                                    value_302 = value_301.get()
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = (value_302._fields[3].get() if value_302._addressed & (1 << 3) else value_302._fields[3])
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_287, value_289, value_292, value_296, value_300, value_304)
                                        value_268()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_306 = local_t2p_l22976_8451bcd3f7_194
                                value_307 = value_306 + 1.0
                                local_t2p_l22976_8451bcd3f7_194 = value_307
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
                value_308 = local_t2p_l22970_b883a740a6_80.get()
                _roots.operands[0].append(value_308)
                return value_308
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

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6(state, local_t2p_l22981_40a30d4218_0, local_t2p_l22982_401d9c3637_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_44e0fca6e6"
    with state._heap.frame(state, (local_t2p_l22981_40a30d4218_0, local_t2p_l22982_401d9c3637_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22981_40a30d4218_0.get()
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
                    value_8 = local_t2p_l22981_40a30d4218_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l22982_401d9c3637_1.get()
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

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c(state, local_t2p_l22983_a63b671bed_0, local_t2p_l22984_196e55bcfc_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_cf55c4503c"
    with state._heap.frame(state, (local_t2p_l22983_a63b671bed_0, local_t2p_l22984_196e55bcfc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22983_a63b671bed_0.get()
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
                    value_8 = local_t2p_l22983_a63b671bed_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l22984_196e55bcfc_1.get()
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

def fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217(state, local_t2p_l22985_2f765b6fdb_0, local_t2p_l22986_4800c53939_1, local_t2p_l22987_b0feaae73d_2, local_t2p_l22988_b91d65652f_3, local_t2p_l22989_4eee1c2984_4):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_fa35893217"
    with state._heap.frame(state, (local_t2p_l22985_2f765b6fdb_0, local_t2p_l22986_4800c53939_1, local_t2p_l22987_b0feaae73d_2, local_t2p_l22988_b91d65652f_3, local_t2p_l22989_4eee1c2984_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l22985_2f765b6fdb_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l22985_2f765b6fdb_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l22986_4800c53939_1.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l22987_b0feaae73d_2.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l22988_b91d65652f_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l22989_4eee1c2984_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, value_7, value_12, value_14, value_16, value_19, value_22)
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

_linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = False
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d(state, local_t2p_l22990_d37aae31cb_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_508150778d = True
    with state._heap.frame(state, (local_t2p_l22990_d37aae31cb_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22990_d37aae31cb_0.get()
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
                value_5 = local_t2p_l22990_d37aae31cb_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l22991_630b675573_14 = value_14
                _roots.scopes[-1].append(local_t2p_l22991_630b675573_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l22991_630b675573_14
                value_17 = _storage._read_tag_722c8d56560652(value_16, _roots.operands[-1])
                value_18 = value_17 == 7
                if value_18:
                    try:
                        value_19 = None
                        try:
                            value_21 = local_t2p_l22991_630b675573_14
                            if value_21.tag != 7:
                                raise PortableFault(1, None)
                            value_22 = value_21._read(0)
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_20 = value_23
                        except PortableFault as value_24:
                            value_19 = value_24
                            value_20 = None
                        if value_19 is not None:
                            raise value_19
                        value_20._cell(10).value = True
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
                value_25 = local_t2p_l22990_d37aae31cb_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[9].get() if value_26._addressed & (1 << 9) else value_26._fields[9])
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l22991_630b675573_14
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = _Vector([], 0)
                                local_t2p_l22992_db7ed3d923_31 = _roots.bind(_Cell(value_31))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_33 = _roots.keep(local_t2p_l22992_db7ed3d923_31)
                            value_34 = value_33
                        value_35 = _roots.keep(Type_t2p_rt_electron_protocol_ts_ProtocolRegi_6ae9cbbd67(value_30, value_34))
                        local_t2p_l22993_ace20eccd7_35 = _roots.bind(_Cell(value_35))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = _roots.keep(local_t2p_l22993_ace20eccd7_35)
                    value_38 = value_37
                value_39 = value_28.capacity
                try:
                    value_28.cells.append(_Cell(value_38))
                    value_40 = len(value_28.cells)
                    value_28.capacity = value_39 if value_40 <= value_39 else max(value_40, max(1, value_39 * 2))
                    if value_28.capacity != value_39:
                        value_28.owner = object()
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
                value_41 = local_t2p_l22991_630b675573_14
                value_42 = _storage._copy_722c8d56560652(value_41, False)
                _roots.operands[0].append(value_42)
                return value_42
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
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab(state, local_t2p_l22994_5253c136f3_0, local_t2p_l22995_6418966f90_1, local_t2p_l22996_2a9484164b_2, local_t2p_l22997_47586f7203_3, local_t2p_l22998_da7ad88f00_4, local_t2p_l22999_dd8bcd21de_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_986b8b7fab = True
    with state._heap.frame(state, (local_t2p_l22994_5253c136f3_0, local_t2p_l22995_6418966f90_1, local_t2p_l22996_2a9484164b_2, local_t2p_l22997_47586f7203_3, local_t2p_l22998_da7ad88f00_4, local_t2p_l22999_dd8bcd21de_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l22994_5253c136f3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l22995_6418966f90_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_electron_protocol_ts_registry_494_a8dd3b1c4c(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l23000_64695a3964_12 = value_12
                _roots.scopes[-1].append(local_t2p_l23000_64695a3964_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l23000_64695a3964_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l22996_2a9484164b_2.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l22997_47586f7203_3.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_rt_electron_protocol_ts_index_5312___1027efd1c5(state, value_15, value_17, value_19)
                local_t2p_l23001_caf113ff03_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l23001_caf113ff03_20
                value_23 = value_22 < 0.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = _Cell("t2p: native protocol request has no selected handler")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_24)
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
                value_26 = local_t2p_l23000_64695a3964_12
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                value_30 = local_t2p_l23001_caf113ff03_20
                value_31 = value_30
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_29.cells):
                    raise PortableFault(1, None)
                value_33 = value_29.cells[value_32].get()
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                value_36 = _storage._copy_722c8d56560652(value_35, False)
                local_t2p_l23002_6a0a8a9681_36 = value_36
                _roots.scopes[-1].append(local_t2p_l23002_6a0a8a9681_36)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l22994_5253c136f3_0.get()
                _stmt_stack[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _stmt_stack[-1].append(value_39)
                value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l22998_da7ad88f00_4.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l22999_dd8bcd21de_5.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l23002_6a0a8a9681_36
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, capture0, capture1, capture2)
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _storage._copy_722c8d56560652(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _storage._copy_722c8d56560652(value_56, True)
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _storage._copy_722c8d56560652(value_59, True)
                        value_61 = _Cell(value_60)
                        return value_52(value_55, value_58, value_61)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631), (state, capture0, capture1, capture2,))
                value_62 = _roots.keep(value_52(value_45, value_48, value_51))
                if value_42 is None:
                    raise PortableFault(1, None)
                value_63 = value_42.invoke(value_62)
                _stmt_stack[-1].append(value_63)
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0(state, local_t2p_l23003_a660c95b18_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0"
    global _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0, unit_d0555a11aee2
    if not _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0:
        from pcc_electron.runtime.units.runtime_source import electron_protocol_fetch_f2cf9a47df as unit_d0555a11aee2
        _linked_fn_t2p_rt_electron_protocol_ts_jsElectronPr_675772b2c0 = True
    with state._heap.frame(state, (local_t2p_l23003_a660c95b18_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23003_a660c95b18_0.get()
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
                    value_10 = local_t2p_l23003_a660c95b18_0.get()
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
                    value_15 = local_t2p_l23003_a660c95b18_0.get()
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
                        local_t2p_l23004_1f101603f1_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l23004_1f101603f1_18)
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
                    value_24 = local_t2p_l23003_a660c95b18_0.get()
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
                value_29 = local_t2p_l23003_a660c95b18_0.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = (value_30._fields[6].get() if value_30._addressed & (1 << 6) else value_30._fields[6])
                local_t2p_l23005_332a5f3f5e_31 = value_31
                _roots.scopes[-1].append(local_t2p_l23005_332a5f3f5e_31)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = None
                try:
                    value_35 = local_t2p_l23003_a660c95b18_0.get()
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
                    value_41 = local_t2p_l23003_a660c95b18_0.get()
                    _stmt_stack[-1].append(value_41)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_40 = value_42
                except PortableFault as value_43:
                    value_39 = value_43
                    value_40 = None
                value_44 = local_t2p_l23003_a660c95b18_0.get()
                _stmt_stack[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                _stmt_stack[-1].append(value_45)
                value_46 = (value_45._fields[4].get() if value_45._addressed & (1 << 4) else value_45._fields[4])
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_d0555a11aee2.fn_t2p_rt_electron_protocol_fetch_ts_jsProt_3c8af823f9(state, value_48)
                _stmt_stack[-1].append(value_49)
                if value_39 is not None:
                    raise value_39
                value_40._cell(7).value = value_49
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l23005_332a5f3f5e_31
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, capture0)
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        return value_52(value_54)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6), (state, capture0,))
                value_55 = _roots.keep(value_52(value_51))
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6(state, local_t2p_l23006_bbcfeb1040_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_93172823b6"
    with state._heap.frame(state, (local_t2p_l23006_bbcfeb1040_0,)) as _roots:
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43(state, local_t2p_l23007_7992bc4ec1_0, local_t2p_l23008_67278794d3_1) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_96c8289d43 = True
    with state._heap.frame(state, (local_t2p_l23007_7992bc4ec1_0, local_t2p_l23008_67278794d3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23007_7992bc4ec1_0.get()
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
                        value_10 = local_t2p_l23008_67278794d3_1.get()
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l23009_36127b1001_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l23009_36127b1001_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_7, value_9, value_17)
                _stmt_stack[-1].append(value_18)
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, local_t2p_l23010_4b4807b6f5_0, local_t2p_l23011_8a77577c25_1, local_t2p_l23012_96eec0ddc8_2, local_t2p_l23013_809b739a0b_3, local_t2p_l23014_e0b1be025d_4) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9 = True
    with state._heap.frame(state, (local_t2p_l23010_4b4807b6f5_0, local_t2p_l23011_8a77577c25_1, local_t2p_l23012_96eec0ddc8_2, local_t2p_l23013_809b739a0b_3, local_t2p_l23014_e0b1be025d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l23010_4b4807b6f5_0.get()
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
                        value_10 = local_t2p_l23013_809b739a0b_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                            value_15 = local_t2p_l23010_4b4807b6f5_0.get()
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
                            value_20 = local_t2p_l23014_e0b1be025d_4.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _storage._copy_722c8d56560652(value_20, False)
                            _stmt_stack[-1].append(value_21)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_22 = value_19.invoke(value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l23010_4b4807b6f5_0.get()
                            _stmt_stack[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = (value_24._fields[11].get() if value_24._addressed & (1 << 11) else value_24._fields[11])
                            if value_25:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l23012_96eec0ddc8_2.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_31 = -(9.0)
                                            value_32 = _Cell(value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = fn_t2p_rt_electron_protocol_ts_resultError__66579973cf(state, value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = _Cell(value_33)
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _roots.keep(_Vector([value_34], 1))
                                            local_t2p_l23015_0f6600d0cb_35 = _roots.bind(_Cell(value_35))
                                        value_37 = _roots.keep(local_t2p_l23015_0f6600d0cb_35)
                                        value_38 = value_37
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_28, value_30, value_39)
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
                            value_41 = local_t2p_l23013_809b739a0b_3.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_42)
                            if value_41 is None:
                                raise PortableFault(1, None)
                            value_43 = value_41.invoke(value_42)
                        except (_Return, _Thrown) as _stmt_error:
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
                        if value_14.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l23016_62dd10376d_43 = _roots.bind(_Cell(value_14.value))
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l23011_8a77577c25_1.get()
                                    _stmt_stack[-1].append(value_45)
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = (value_46._fields[2].get() if value_46._addressed & (1 << 2) else value_46._fields[2])
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _storage._copy_722c8d56560652(value_47, False)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_52 = local_t2p_l23016_62dd10376d_43.get()
                                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                                            value_54 = _Cell(value_53)
                                            value_55 = _Vector([value_54], 1)
                                            local_t2p_l23017_baaab09593_55 = _roots.bind(_Cell(value_55))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_57 = _roots.keep(local_t2p_l23017_baaab09593_55)
                                        value_58 = value_57
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_49, value_51, value_59)
                                    _stmt_stack[-1].append(value_60)
                                except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, local_t2p_l23018_958b51bd23_0, local_t2p_l23019_4517e44ce5_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330"
    with state._heap.frame(state, (local_t2p_l23018_958b51bd23_0, local_t2p_l23019_4517e44ce5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23018_958b51bd23_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[11].get() if value_4._addressed & (1 << 11) else value_4._fields[11])
                if value_5:
                    value_7 = local_t2p_l23018_958b51bd23_0.get()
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
                    value_12 = local_t2p_l23019_4517e44ce5_1.get()
                    _stmt_stack[-1].append(value_12)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_13 = value_11.invoke(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_6 = value_13
                else:
                    value_14 = local_t2p_l23019_4517e44ce5_1.get()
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, local_t2p_l23020_b7d1ba0226_0, local_t2p_l23021_c6ec19de52_1, local_t2p_l23022_33598e03a3_2, local_t2p_l23023_caa25f60ac_3, local_t2p_l23024_fa93235392_4, local_t2p_l23025_3b73fd11e7_5, local_t2p_l23026_4ea3212eb8_6):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d = True
    with state._heap.frame(state, (local_t2p_l23020_b7d1ba0226_0, local_t2p_l23021_c6ec19de52_1, local_t2p_l23022_33598e03a3_2, local_t2p_l23023_caa25f60ac_3, local_t2p_l23024_fa93235392_4, local_t2p_l23025_3b73fd11e7_5, local_t2p_l23026_4ea3212eb8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l23020_b7d1ba0226_0.get()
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
                        value_12 = local_t2p_l23022_33598e03a3_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                                value_18 = local_t2p_l23020_b7d1ba0226_0.get()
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
                                value_23 = local_t2p_l23024_fa93235392_4.get()
                                _stmt_stack[-1].append(value_23)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_22.invoke(value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l23027_d580944b5a_24 = _roots.bind(_Cell(value_24))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l23020_b7d1ba0226_0.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = (value_27._fields[11].get() if value_27._addressed & (1 << 11) else value_27._fields[11])
                                if value_28:
                                    _stmt_stack.append([])
                                    try:
                                        value_29 = local_t2p_l23021_c6ec19de52_1.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        def value_34():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_35 = local_t2p_l23027_d580944b5a_24.get()
                                                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                                                    value_37 = _Cell(value_36)
                                                    value_38 = _Vector([value_37], 1)
                                                    local_t2p_l23028_a78037993d_38 = _roots.bind(_Cell(value_38))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_40 = _roots.keep(local_t2p_l23028_a78037993d_38)
                                                value_41 = value_40
                                            return value_41
                                        value_42 = _roots.keep(value_34())
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_31, value_33, value_43)
                                        _stmt_stack[-1].append(value_44)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_45 = local_t2p_l23022_33598e03a3_2.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_46)
                                if value_45 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_45.invoke(value_46)
                            except (_Return, _Thrown) as _stmt_error:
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
                        if value_17.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l23029_7c770670ad_47 = _roots.bind(_Cell(value_17.value))
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l23023_caa25f60ac_3.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l23029_7c770670ad_47.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                                    _stmt_stack[-1].append(value_51)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_49.invoke(value_51)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_53)
                raise _Return(value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, local_t2p_l23030_cc62015e96_0, local_t2p_l23031_c538c52e4e_1, local_t2p_l23032_46c2b44402_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e = True
    with state._heap.frame(state, (local_t2p_l23030_cc62015e96_0, local_t2p_l23031_c538c52e4e_1, local_t2p_l23032_46c2b44402_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l23030_cc62015e96_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l23032_46c2b44402_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, local_t2p_l23033_c69b00ce24_0, local_t2p_l23034_cc57d4295b_1, local_t2p_l23035_8e48e8b3d5_2, local_t2p_l23036_f3f53d7768_3, local_t2p_l23037_3a6f9375dc_4, local_t2p_l23038_2da6090835_5, local_t2p_l23039_34a276348f_6):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_51fda80c043a, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283 = True
    with state._heap.frame(state, (local_t2p_l23033_c69b00ce24_0, local_t2p_l23034_cc57d4295b_1, local_t2p_l23035_8e48e8b3d5_2, local_t2p_l23036_f3f53d7768_3, local_t2p_l23037_3a6f9375dc_4, local_t2p_l23038_2da6090835_5, local_t2p_l23039_34a276348f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l23033_c69b00ce24_0.get()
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
                        value_12 = local_t2p_l23035_8e48e8b3d5_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                                value_18 = local_t2p_l23033_c69b00ce24_0.get()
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
                                value_23 = local_t2p_l23039_34a276348f_6.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(0.0)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_22.invoke(value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l23040_ea316a8b3b_27 = _roots.bind(_Cell(value_27))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l23033_c69b00ce24_0.get()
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
                                        value_33 = local_t2p_l23035_8e48e8b3d5_2.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                                value_37 = local_t2p_l23040_ea316a8b3b_27.get()
                                _stmt_stack[-1].append(value_37)
                                if value_37 is None:
                                    raise PortableFault(1, None)
                                value_38 = value_37.get()
                                _stmt_stack[-1].append(value_38)
                                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                                value_40 = value_39 == 0.0
                                if value_40:
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l23035_8e48e8b3d5_2.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l23034_cc57d4295b_1.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        def value_47():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_48 = local_t2p_l23040_ea316a8b3b_27.get()
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                                                    value_52 = _Cell(value_51)
                                                    value_53 = _Vector([value_52], 1)
                                                    local_t2p_l23041_1d22f43509_53 = _roots.bind(_Cell(value_53))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_55 = _roots.keep(local_t2p_l23041_1d22f43509_53)
                                                value_56 = value_55
                                            return value_56
                                        value_57 = _roots.keep(value_47())
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_44, value_46, value_58)
                                        _stmt_stack[-1].append(value_59)
                                        if value_41 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_41.invoke(value_59)
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_61)
                                        raise _Return(value_61)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_62 = local_t2p_l23040_ea316a8b3b_27.get()
                                _stmt_stack[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = (value_63._fields[0].get() if value_63._addressed & (1 << 0) else value_63._fields[0])
                                value_65 = value_64 == 1.0
                                if value_65:
                                    with _roots.heap.statement_context:
                                        value_66 = local_t2p_l23034_cc57d4295b_1.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        def value_71():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_72 = local_t2p_l23040_ea316a8b3b_27.get()
                                                    if value_72 is None:
                                                        raise PortableFault(1, None)
                                                    value_73 = value_72.get()
                                                    value_74 = (value_73._fields[1].get() if value_73._addressed & (1 << 1) else value_73._fields[1])
                                                    value_75 = _storage._copy_722c8d56560652(value_74, False)
                                                    value_76 = _Cell(value_75)
                                                    value_77 = _Vector([value_76], 1)
                                                    local_t2p_l23042_800e1ff421_77 = _roots.bind(_Cell(value_77))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_79 = _roots.keep(local_t2p_l23042_800e1ff421_77)
                                                value_80 = value_79
                                            return value_80
                                        value_81 = _roots.keep(value_71())
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_68, value_70, value_82)
                                        _stmt_stack[-1].append(value_83)
                                    _stmt_stack.append([])
                                    try:
                                        value_84 = local_t2p_l23035_8e48e8b3d5_2.get()
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_85)
                                        if value_84 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_84.invoke(value_85)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_87)
                                        raise _Return(value_87)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_88 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                                _stmt_stack[-1].append(value_88)
                                local_t2p_l23043_b625b80cf2_88 = _roots.bind(_Cell(value_88))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_90 = None
                                try:
                                    try:
                                        def value_92():
                                            with _roots.heap.statement_context:
                                                value_93 = local_t2p_l23043_b625b80cf2_88.get()
                                                _stmt_stack[-1].append(value_93)
                                                if value_93 is None:
                                                    raise PortableFault(1, None)
                                                value_94 = value_93.get()
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _storage._copy_722c8d56560652(value_95, False)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = _Cell(value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell(value_98)
                                                _stmt_stack[-1].append(value_99)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l23033_c69b00ce24_0.get()
                                                        _stmt_stack[-1].append(value_100)
                                                        if value_100 is None:
                                                            raise PortableFault(1, None)
                                                        value_101 = value_100.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = (value_101._fields[7].get() if value_101._addressed & (1 << 7) else value_101._fields[7])
                                                        _stmt_stack[-1].append(value_102)
                                                        if value_102 is None:
                                                            raise PortableFault(1, None)
                                                        value_103 = value_102.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = (value_103._fields[2].get() if value_103._addressed & (1 << 2) else value_103._fields[2])
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = local_t2p_l23040_ea316a8b3b_27.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        if value_104 is None:
                                                            raise PortableFault(1, None)
                                                        value_106 = value_104.invoke(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _roots.keep(_Vector([value_107], 1))
                                                        local_t2p_l23044_5877bc033d_108 = _roots.bind(_Cell(value_108))
                                                    value_110 = _roots.keep(local_t2p_l23044_5877bc033d_108)
                                                    value_111 = value_110
                                                value_112 = _Cell(value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_97, value_99, value_112)
                                                _stmt_stack[-1].append(value_113)
                                        value_92()
                                    except _Thrown as value_91:
                                        if value_91.type_key == "_exception_722c8d56560652":
                                            with _roots.heap.scope_context:
                                                local_t2p_l23045_ac7235b9e6_113 = _roots.bind(_Cell(value_91.value))
                                                with _roots.heap.statement_context:
                                                    value_115 = local_t2p_l23043_b625b80cf2_88.get()
                                                    _stmt_stack[-1].append(value_115)
                                                    if value_115 is None:
                                                        raise PortableFault(1, None)
                                                    value_116 = value_115.get()
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = (value_116._fields[2].get() if value_116._addressed & (1 << 2) else value_116._fields[2])
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    def value_122():
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_123 = local_t2p_l23045_ac7235b9e6_113.get()
                                                                value_124 = _storage._copy_722c8d56560652(value_123, False)
                                                                value_125 = _Cell(value_124)
                                                                value_126 = _Vector([value_125], 1)
                                                                local_t2p_l23046_293e44dbc1_126 = _roots.bind(_Cell(value_126))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_128 = _roots.keep(local_t2p_l23046_293e44dbc1_126)
                                                            value_129 = value_128
                                                        return value_129
                                                    value_130 = _roots.keep(value_122())
                                                    value_131 = _Cell(value_130)
                                                    _stmt_stack[-1].append(value_131)
                                                    value_132 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_119, value_121, value_131)
                                                    _stmt_stack[-1].append(value_132)
                                        else:
                                            raise
                                except BaseException as value_91:
                                    value_90 = value_91
                                if not isinstance(value_90, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_90):
                                            pass
                                    except BaseException as value_91:
                                        value_90 = value_91
                                if value_90 is not None:
                                    raise value_90
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l23043_b625b80cf2_88.get()
                                _stmt_stack[-1].append(value_133)
                                if value_133 is None:
                                    raise PortableFault(1, None)
                                value_134 = value_133.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = (value_134._fields[0].get() if value_134._addressed & (1 << 0) else value_134._fields[0])
                                _stmt_stack[-1].append(value_135)
                                value_136 = _storage._copy_722c8d56560652(value_135, False)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell("")
                                _stmt_stack[-1].append(value_138)
                                value_139 = _Cell(1.0)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l23033_c69b00ce24_0.get()
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = local_t2p_l23034_cc57d4295b_1.get()
                                _stmt_stack[-1].append(value_142)
                                value_143 = _storage._copy_722c8d56560652(value_142, False)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l23035_8e48e8b3d5_2.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l23036_f3f53d7768_3.get()
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = local_t2p_l23040_ea316a8b3b_27.get()
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                def value_151(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_152 = capture0.get()
                                        value_153 = _Cell(value_152)
                                        value_154 = capture1.get()
                                        value_155 = _storage._copy_722c8d56560652(value_154, True)
                                        value_156 = _Cell(value_155)
                                        value_157 = capture2.get()
                                        value_158 = value_157.clone() if value_157 is not None else None
                                        value_159 = _Cell(value_158)
                                        value_160 = capture3.get()
                                        value_161 = value_160.clone() if value_160 is not None else None
                                        value_162 = _Cell(value_161)
                                        value_163 = capture4.get()
                                        value_164 = _Cell(value_163)
                                        return value_151(value_153, value_156, value_159, value_162, value_164)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_83fee2b07d), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_165 = _roots.keep(value_151(value_141, value_144, value_146, value_148, value_150))
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_138, value_139, value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell("")
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(1.0)
                                _stmt_stack[-1].append(value_170)
                                value_171 = local_t2p_l23036_f3f53d7768_3.get()
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                def value_173(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_174 = capture0.get()
                                        value_175 = value_174.clone() if value_174 is not None else None
                                        value_176 = _Cell(value_175)
                                        return value_173(value_176)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_79de615a4e), (state, capture0,))
                                value_177 = _roots.keep(value_173(value_172))
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_169, value_170, value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = local_t2p_l23037_3a6f9375dc_4.get()
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, value_137, value_168, value_180, value_182)
                            except (_Return, _Thrown) as _stmt_error:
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
                        if value_17.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l23047_8dd925072c_183 = _roots.bind(_Cell(value_17.value))
                                _stmt_stack.append([])
                                try:
                                    value_185 = local_t2p_l23036_f3f53d7768_3.get()
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l23047_8dd925072c_183.get()
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _storage._copy_722c8d56560652(value_186, False)
                                    _stmt_stack[-1].append(value_187)
                                    if value_185 is None:
                                        raise PortableFault(1, None)
                                    value_188 = value_185.invoke(value_187)
                                except (_Return, _Thrown) as _stmt_error:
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
                value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_189)
                raise _Return(value_189)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, local_t2p_l23048_125f3dd1b7_0, local_t2p_l23049_996f5c206b_1, local_t2p_l23050_54d6e3e69d_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, unit_51fda80c043a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5 = True
    with state._heap.frame(state, (local_t2p_l23048_125f3dd1b7_0, local_t2p_l23049_996f5c206b_1, local_t2p_l23050_54d6e3e69d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l23048_125f3dd1b7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l23050_54d6e3e69d_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, value_7)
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
                value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222(state, local_t2p_l23051_00c9f38c9b_0, local_t2p_l23052_e63ccf03cb_1, local_t2p_l23053_a07af213ce_2, local_t2p_l23054_c44c8aba14_3, local_t2p_l23055_effdb91a8a_4, local_t2p_l23056_054cda3e3e_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222, unit_1939b7e81368, unit_232313f05355, unit_276a81d31fb4, unit_51fda80c043a, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_3c85d9e222 = True
    with state._heap.frame(state, (local_t2p_l23051_00c9f38c9b_0, local_t2p_l23052_e63ccf03cb_1, local_t2p_l23053_a07af213ce_2, local_t2p_l23054_c44c8aba14_3, local_t2p_l23055_effdb91a8a_4, local_t2p_l23056_054cda3e3e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_7)
                local_t2p_l23057_ab0bd274db_7 = value_7
                _roots.scopes[-1].append(local_t2p_l23057_ab0bd274db_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l23056_054cda3e3e_5.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l23058_ec423a0150_12 = value_12
                _roots.scopes[-1].append(local_t2p_l23058_ec423a0150_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l23056_054cda3e3e_5.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(1.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l23059_5caf9e4b69_17 = value_17
                _roots.scopes[-1].append(local_t2p_l23059_5caf9e4b69_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l23057_ab0bd274db_7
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
                local_t2p_l23060_8c5d231d39_24 = value_24
                _roots.scopes[-1].append(local_t2p_l23060_8c5d231d39_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l23051_00c9f38c9b_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l23057_ab0bd274db_7
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l23059_5caf9e4b69_17
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l23060_8c5d231d39_24
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                def value_35(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture1.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _storage._copy_722c8d56560652(value_40, True)
                        value_42 = _Cell(value_41)
                        value_43 = capture3.get()
                        value_44 = value_43.clone() if value_43 is not None else None
                        value_45 = _Cell(value_44)
                        return value_35(value_37, value_39, value_42, value_45)
                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_b0c49bb2a9), (state, capture0, capture1, capture2, capture3,))
                value_46 = _roots.keep(value_35(value_27, value_29, value_32, value_34))
                local_t2p_l23061_cb3b23fde6_46 = value_46
                _roots.scopes[-1].append(local_t2p_l23061_cb3b23fde6_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_48 = local_t2p_l23051_00c9f38c9b_0.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        def value_50(capture0):
                            def invoke(argument1):
                                return fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330(state, capture0, _Cell(argument1))
                            def clone():
                                value_51 = capture0.get()
                                value_52 = _Cell(value_51)
                                return value_50(value_52)
                            return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_62eb22d330), (state, capture0,))
                        value_53 = _roots.keep(value_50(value_49))
                        value_54 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsExecutionScope_2225____50b3a3d4d3(value_53))
                        local_t2p_l23062_979946aaa8_54 = _roots.bind(_Cell(value_54))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = _roots.keep(local_t2p_l23062_979946aaa8_54)
                    value_57 = value_56
                local_t2p_l23063_17a52c5c8a_57 = value_57
                _roots.scopes[-1].append(local_t2p_l23063_17a52c5c8a_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l23051_00c9f38c9b_0.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = fn_t2p_rt_electron_protocol_ts_ensure_1909__02fb321a70(state, value_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l23051_00c9f38c9b_0.get()
                                _stmt_stack[-1].append(value_64)
                                if value_64 is None:
                                    raise PortableFault(1, None)
                                value_65 = value_64.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = (value_65._fields[7].get() if value_65._addressed & (1 << 7) else value_65._fields[7])
                                _stmt_stack[-1].append(value_66)
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _stmt_stack[-1].append(value_67)
                                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                                _stmt_stack[-1].append(value_68)
                                value_69 = local_t2p_l23058_ec423a0150_12
                                value_70 = _storage._copy_722c8d56560652(value_69, False)
                                _stmt_stack[-1].append(value_70)
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_68.invoke(value_70)
                                _stmt_stack[-1].append(value_71)
                                local_t2p_l23064_b6b1589bbb_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l23064_b6b1589bbb_71)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l23051_00c9f38c9b_0.get()
                                _stmt_stack[-1].append(value_73)
                                if value_73 is None:
                                    raise PortableFault(1, None)
                                value_74 = value_73.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = (value_74._fields[11].get() if value_74._addressed & (1 << 11) else value_74._fields[11])
                                value_76 = not (value_75)
                                if value_76:
                                    _stmt_stack.append([])
                                    try:
                                        value_77 = local_t2p_l23060_8c5d231d39_24
                                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                        _stmt_stack[-1].append(value_78)
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_79 = value_77.invoke(value_78)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_80 = local_t2p_l23057_ab0bd274db_7
                                        if value_80 is None:
                                            raise PortableFault(1, None)
                                        value_81 = value_80.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = (value_81._fields[0].get() if value_81._addressed & (1 << 0) else value_81._fields[0])
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _storage._copy_722c8d56560652(value_82, False)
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
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_84 = local_t2p_l23052_e63ccf03cb_1.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = _storage._copy_722c8d56560652(value_84, False)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_89 = local_t2p_l23064_b6b1589bbb_71
                                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                                        value_91 = _Cell(value_90)
                                        value_92 = _Vector([value_91], 1)
                                        local_t2p_l23065_e22cf5d952_92 = _roots.bind(_Cell(value_92))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_94 = _roots.keep(local_t2p_l23065_e22cf5d952_92)
                                    value_95 = value_94
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell("t")
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(True)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_86, value_88, value_96, value_97, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l23066_680acf2865_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l23066_680acf2865_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l23066_680acf2865_99
                                value_102 = _storage._copy_722c8d56560652(value_101, False)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell("")
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(1.0)
                                _stmt_stack[-1].append(value_105)
                                value_106 = local_t2p_l23051_00c9f38c9b_0.get()
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l23059_5caf9e4b69_17
                                value_109 = _storage._copy_722c8d56560652(value_108, False)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l23060_8c5d231d39_24
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l23061_cb3b23fde6_46
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l23063_17a52c5c8a_57
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                def value_117(capture0, capture1, capture2, capture3, capture4):
                                    def invoke(argument5, argument6):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_118 = capture0.get()
                                        value_119 = _Cell(value_118)
                                        value_120 = capture1.get()
                                        value_121 = _storage._copy_722c8d56560652(value_120, True)
                                        value_122 = _Cell(value_121)
                                        value_123 = capture2.get()
                                        value_124 = value_123.clone() if value_123 is not None else None
                                        value_125 = _Cell(value_124)
                                        value_126 = capture3.get()
                                        value_127 = value_126.clone() if value_126 is not None else None
                                        value_128 = _Cell(value_127)
                                        value_129 = capture4.get()
                                        value_130 = _Cell(value_129)
                                        return value_117(value_119, value_122, value_125, value_128, value_130)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_2f56594283), (state, capture0, capture1, capture2, capture3, capture4,))
                                value_131 = _roots.keep(value_117(value_107, value_110, value_112, value_114, value_116))
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_104, value_105, value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("")
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(1.0)
                                _stmt_stack[-1].append(value_136)
                                value_137 = local_t2p_l23061_cb3b23fde6_46
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                def value_139(capture0):
                                    def invoke(argument1, argument2):
                                        return fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5(state, capture0, _Cell(argument1), _Cell(argument2))
                                    def clone():
                                        value_140 = capture0.get()
                                        value_141 = value_140.clone() if value_140 is not None else None
                                        value_142 = _Cell(value_141)
                                        return value_139(value_142)
                                    return _Function(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5, invoke, clone, state._function_code(fn_t2p_rt_electron_protocol_ts_t2p_static_f_0230d5dde5), (state, capture0,))
                                value_143 = _roots.keep(value_139(value_138))
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_135, value_136, value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = local_t2p_l23063_17a52c5c8a_57
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseAwaitInScope__5172de2cd3(state, value_103, value_134, value_146, value_148)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_60:
                        if value_60.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l23067_dbacea57be_149 = _roots.bind(_Cell(value_60.value))
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l23061_cb3b23fde6_46
                                    value_152 = local_t2p_l23067_dbacea57be_149.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _storage._copy_722c8d56560652(value_152, False)
                                    _stmt_stack[-1].append(value_153)
                                    if value_151 is None:
                                        raise PortableFault(1, None)
                                    value_154 = value_151.invoke(value_153)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_60:
                    value_59 = value_60
                if not isinstance(value_59, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_59):
                            pass
                    except BaseException as value_60:
                        value_59 = value_60
                if value_59 is not None:
                    raise value_59
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_155 = local_t2p_l23057_ab0bd274db_7
                if value_155 is None:
                    raise PortableFault(1, None)
                value_156 = value_155.get()
                _stmt_stack[-1].append(value_156)
                value_157 = (value_156._fields[0].get() if value_156._addressed & (1 << 0) else value_156._fields[0])
                _stmt_stack[-1].append(value_157)
                value_158 = _storage._copy_722c8d56560652(value_157, False)
                _stmt_stack[-1].append(value_158)
                raise _Return(value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7(state, local_t2p_l23068_b90f1f8f1f_0):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_9d623948a7"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l23068_b90f1f8f1f_0.get()
            value_3 = _storage._copy_722c8d56560652(value_2, False)
            _leaf_result = value_3
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l23068_b90f1f8f1f_0, _leaf_result))

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3(state, local_t2p_l23069_5e9cdc586a_0, local_t2p_l23070_cd5093d2ef_1):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_77447bc2d3 = True
    with state._heap.frame(state, (local_t2p_l23069_5e9cdc586a_0, local_t2p_l23070_cd5093d2ef_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l23070_cd5093d2ef_1.get()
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
                    value_10 = local_t2p_l23069_5e9cdc586a_0.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._copy_722c8d56560652(value_10, False)
                    _stmt_stack[-1].append(value_11)
                    value_9 = value_11
                else:
                    value_12 = _Cell("Session can only be received when app is ready")
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_12)
                    _stmt_stack[-1].append(value_13)
                    value_9 = value_13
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa(state, local_t2p_l23071_f1dc875c1e_0, local_t2p_l23072_cbb7bf68a1_1, local_t2p_l23073_d74ec86848_2, local_t2p_l23074_b93786960e_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_42a34004fa = True
    with state._heap.frame(state, (local_t2p_l23071_f1dc875c1e_0, local_t2p_l23072_cbb7bf68a1_1, local_t2p_l23073_d74ec86848_2, local_t2p_l23074_b93786960e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: native Protocol ancestor construction needs its template protocol")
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

_linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = False
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb(state, local_t2p_l23075_0db537be90_0, local_t2p_l23076_31a6eb8b17_1, local_t2p_l23077_cfdcb4cb7e_2, local_t2p_l23078_6e335cf8b4_3):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_30df4c18cb = True
    with state._heap.frame(state, (local_t2p_l23075_0db537be90_0, local_t2p_l23076_31a6eb8b17_1, local_t2p_l23077_cfdcb4cb7e_2, local_t2p_l23078_6e335cf8b4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: native Protocol construction needs its session template protocol")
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a(state, local_t2p_l23079_95a760b863_0, local_t2p_l23080_427cbbd47b_1, local_t2p_l23081_08069af8d4_2, local_t2p_l23082_d89c038247_3, local_t2p_l23083_6e180d9bcc_4, local_t2p_l23084_9779bec0af_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_03bbc6fd3a"
    with state._heap.frame(state, (local_t2p_l23079_95a760b863_0, local_t2p_l23080_427cbbd47b_1, local_t2p_l23081_08069af8d4_2, local_t2p_l23082_d89c038247_3, local_t2p_l23083_6e180d9bcc_4, local_t2p_l23084_9779bec0af_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l23080_427cbbd47b_1.get()
                value_8 = value_7 == "handle"
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l23080_427cbbd47b_1.get()
                    value_11 = value_10 == "unhandle"
                    value_9 = value_11
                value_12 = value_9
                if not value_9:
                    value_13 = local_t2p_l23080_427cbbd47b_1.get()
                    value_14 = value_13 == "isProtocolHandled"
                    value_12 = value_14
                if value_12:
                    value_16 = local_t2p_l23079_95a760b863_0.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l23080_427cbbd47b_1.get()
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = local_t2p_l23083_6e180d9bcc_4.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = _storage._copy_722c8d56560652(value_20, False)
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l23084_9779bec0af_5.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = fn_t2p_rt_electron_protocol_ts_wrapper_9896_e84a48f2c9(state, value_17, value_19, value_22, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_15 = value_25
                else:
                    value_26 = local_t2p_l23079_95a760b863_0.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l23080_427cbbd47b_1.get()
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l23083_6e180d9bcc_4.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l23084_9779bec0af_5.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = fn_t2p_rt_electron_protocol_ts_native_5562__b81b69bc6b(state, value_27, value_29, value_32, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_15 = value_35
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76(state, local_t2p_l23085_eb0421f492_0, local_t2p_l23086_cd50a5a16f_1, local_t2p_l23087_696aa2371c_2, local_t2p_l23088_afc8fecfcf_3, local_t2p_l23089_4a10fe3944_4, local_t2p_l23090_ea4b10cd2e_5):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76, unit_51fda80c043a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_a5f88adf76 = True
    with state._heap.frame(state, (local_t2p_l23085_eb0421f492_0, local_t2p_l23086_cd50a5a16f_1, local_t2p_l23087_696aa2371c_2, local_t2p_l23088_afc8fecfcf_3, local_t2p_l23089_4a10fe3944_4, local_t2p_l23090_ea4b10cd2e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l23085_eb0421f492_0.get()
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
                value_10 = local_t2p_l23086_cd50a5a16f_1.get()
                value_11 = value_10 == "registerSchemesAsPrivileged"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l23085_eb0421f492_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l23090_ea4b10cd2e_5.get()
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
                value_17 = local_t2p_l23086_cd50a5a16f_1.get()
                value_18 = value_17 == "getStandardSchemes"
                if value_18:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = _Vector([], 0)
                                    local_t2p_l23091_b2f83c6ad6_19 = _roots.bind(_Cell(value_19))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_21 = _roots.keep(local_t2p_l23091_b2f83c6ad6_19)
                                value_22 = value_21
                            local_t2p_l23092_77a4308083_22 = _roots.bind(_Cell(value_22))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l23093_0bc1654753_23 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_25 = local_t2p_l23093_0bc1654753_23
                                        value_26 = local_t2p_l23085_eb0421f492_0.get()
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
                                            nonlocal local_t2p_l23093_0bc1654753_23
                                            with _roots.heap.statement_context:
                                                value_36 = local_t2p_l23092_77a4308083_22.get()
                                                _stmt_stack[-1].append(value_36)
                                                if value_36 is None:
                                                    raise PortableFault(1, None)
                                                value_37 = value_36.get()
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = local_t2p_l23085_eb0421f492_0.get()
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
                                                value_42 = local_t2p_l23093_0bc1654753_23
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
                                                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_46)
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
                                            nonlocal local_t2p_l23093_0bc1654753_23
                                            try:
                                                value_51 = local_t2p_l23093_0bc1654753_23
                                                value_52 = value_51 + 1.0
                                                local_t2p_l23093_0bc1654753_23 = value_52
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
                            value_53 = local_t2p_l23092_77a4308083_22.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_54)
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
                value_56 = local_t2p_l23090_ea4b10cd2e_5.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_57)
                _stmt_stack[-1].append(value_58)
                local_t2p_l23094_aae26f28c6_58 = value_58
                _roots.scopes[-1].append(local_t2p_l23094_aae26f28c6_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_60 = local_t2p_l23085_eb0421f492_0.get()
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
                local_t2p_l23095_342dc6f26f_63 = value_63
                _roots.scopes[-1].append(local_t2p_l23095_342dc6f26f_63)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = local_t2p_l23095_342dc6f26f_63
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l23086_cd50a5a16f_1.get()
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l23096_ea0ebefe04_70 = value_70
                _roots.scopes[-1].append(local_t2p_l23096_ea0ebefe04_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_72 = _Vector([], 0)
                        local_t2p_l23097_8a7b986726_72 = _roots.bind(_Cell(value_72))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = _roots.keep(local_t2p_l23097_8a7b986726_72)
                    value_75 = value_74
                local_t2p_l23098_68b339aafb_75 = value_75
                _roots.scopes[-1].append(local_t2p_l23098_68b339aafb_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l23098_68b339aafb_75
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l23094_aae26f28c6_58
                value_80 = _storage._copy_722c8d56560652(value_79, False)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_78, value_81)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l23096_ea0ebefe04_70
                value_84 = _storage._copy_722c8d56560652(value_83, False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l23095_342dc6f26f_63
                value_87 = _storage._copy_722c8d56560652(value_86, False)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l23098_68b339aafb_75
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l23086_cd50a5a16f_1.get()
                value_92 = "s.session.defaultSession.protocol." + value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(True)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_85, value_88, value_90, value_93, value_94)
                _stmt_stack[-1].append(value_95)
                _roots.operands[0].append(value_95)
                return value_95
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631(state, local_t2p_l23099_851080d2d8_0, local_t2p_l23100_ca38761bd3_1, local_t2p_l23101_fe54f10352_2):
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631"
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_792a40b631 = True
    with state._heap.frame(state, (local_t2p_l23099_851080d2d8_0, local_t2p_l23100_ca38761bd3_1, local_t2p_l23101_fe54f10352_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l23101_fe54f10352_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l23099_851080d2d8_0.get()
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        value_11 = _Cell(value_10)
                        value_12 = local_t2p_l23100_ca38761bd3_1.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        value_14 = _Cell(value_13)
                        value_15 = _Vector([value_11, value_14], 2)
                        local_t2p_l23102_303b79a805_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l23102_303b79a805_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_6, value_8, value_19)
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
    global _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_protocol_ts_t2p_static_f_e0100f34c1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron protocol owner is retired")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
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

def fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6(state, local_t2p_l23103_6b946ae97f_0) -> None:
    "Generated function: fn_t2p_rt_electron_protocol_ts_t2p_static_f_2a079b50a6"
    with state._heap.frame(state, (local_t2p_l23103_6b946ae97f_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l23103_6b946ae97f_0.get()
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
