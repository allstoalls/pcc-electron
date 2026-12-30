# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_shell_ts_JsShellHost_588_fcbc2d7062(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373336383635366336633566373437335f73346137333533363836353663366334383666373337343566333533383338"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_showItemInFolder_bba44d6876(self):
        return self._cell(0)

    @property
    def _slot_openExternal_9fc1e91154(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_electron_shell_ts_ShellLease_752__5a819c25bc(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373336383635366336633566373437335f7335333638363536633663346336353631373336353566333733353332"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_live_247610f4de(self):
        return self._cell(0)

class Type_t2p_rt_electron_shell_ts_JsElectronShell_41080c8b77(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363536633635363337343732366636653566373336383635366336633566373437335f733461373334353663363536333734373236663665353336383635366336633566333733393335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(1)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(2)

    @property
    def _slot_lease_b544a7686d(self):
        return self._cell(3)

def fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012(state):
    "Generated function: fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012"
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
                            def invoke(argument0):
                                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b(state, _Cell(argument0))
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke(argument0, argument1, argument2):
                                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke():
                                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82(state)
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82), (state, ))
                        value_6 = _roots.keep(value_5())
                        value_7 = _roots.keep(Type_t2p_rt_electron_shell_ts_JsShellHost_588_fcbc2d7062(value_2, value_4, value_6))
                        local_t2p_l22550_aa396f14fa_7 = _roots.bind(_Cell(value_7))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l22550_aa396f14fa_7)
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

def fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, local_t2p_l22551_794f338ebf_0) -> bool:
    "Generated function: fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l22551_794f338ebf_0.get()
            value_3 = value_2 >= 48.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l22551_794f338ebf_0.get()
                value_6 = value_5 <= 57.0
                value_4 = value_6
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l22551_794f338ebf_0, _leaf_result))

def fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, local_t2p_l22552_7ce4c7b070_0) -> bool:
    "Generated function: fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l22552_7ce4c7b070_0.get()
            value_3 = value_2 >= 65.0
            value_4 = value_3
            if value_3:
                value_5 = local_t2p_l22552_7ce4c7b070_0.get()
                value_6 = value_5 <= 90.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l22552_7ce4c7b070_0.get()
                value_9 = value_8 >= 97.0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l22552_7ce4c7b070_0.get()
                    value_12 = value_11 <= 122.0
                    value_10 = value_12
                value_7 = value_10
            _leaf_result = value_7
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l22552_7ce4c7b070_0, _leaf_result))

def fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16(state, local_t2p_l22553_185b6c344e_0) -> bool:
    "Generated function: fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16"
    with state._heap.frame(state, (local_t2p_l22553_185b6c344e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22553_185b6c344e_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_3)
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l22553_185b6c344e_0.get()
                    value_7 = value_6 >= 65.0
                    value_8 = value_7
                    if value_7:
                        value_9 = local_t2p_l22553_185b6c344e_0.get()
                        value_10 = value_9 <= 70.0
                        value_8 = value_10
                    value_5 = value_8
                value_11 = value_5
                if not value_5:
                    value_12 = local_t2p_l22553_185b6c344e_0.get()
                    value_13 = value_12 >= 97.0
                    value_14 = value_13
                    if value_13:
                        value_15 = local_t2p_l22553_185b6c344e_0.get()
                        value_16 = value_15 <= 102.0
                        value_14 = value_16
                    value_11 = value_14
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

_linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67 = False
def fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67"
    global _linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: shell.openExternal needs a wider Chromium GURL and native URL profile")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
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
            try:
                return ""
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

def fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9(state, local_t2p_l22554_94d58a57db_0) -> float:
    "Generated function: fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9"
    with state._heap.frame(state, (local_t2p_l22554_94d58a57db_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22554_94d58a57db_0.get()
                value_3 = value_2 < 10.0
                if value_3:
                    value_5 = local_t2p_l22554_94d58a57db_0.get()
                    value_6 = 48.0 + value_5
                    value_4 = value_6
                else:
                    value_7 = local_t2p_l22554_94d58a57db_0.get()
                    value_8 = 55.0 + value_7
                    value_4 = value_8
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

def fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, local_t2p_l22555_2d60edc22b_0, local_t2p_l22556_3730196e53_1, local_t2p_l22557_da4a2564f2_2, local_t2p_l22558_dffc04def9_3) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286"
    with state._heap.frame(state, (local_t2p_l22555_2d60edc22b_0, local_t2p_l22556_3730196e53_1, local_t2p_l22557_da4a2564f2_2, local_t2p_l22558_dffc04def9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l22559_0cf7ca6465_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l22559_0cf7ca6465_5)
                    value_8 = value_7
                local_t2p_l22560_b441f52da6_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                    value_10 = local_t2p_l22556_3730196e53_1.get()
                    local_t2p_l22561_5f118bef15_10 = value_10
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l22561_5f118bef15_10
                            value_13 = local_t2p_l22557_da4a2564f2_2.get()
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
                            try:
                                value_16 = local_t2p_l22555_2d60edc22b_0.get()
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                value_18 = local_t2p_l22561_5f118bef15_10
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                local_t2p_l22562_18a8854c6a_21 = value_21
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_23 = local_t2p_l22562_18a8854c6a_21
                                value_24 = value_23 == 37.0
                                value_25 = value_24
                                if value_24:
                                    value_26 = local_t2p_l22561_5f118bef15_10
                                    value_27 = value_26 + 2.0
                                    value_28 = local_t2p_l22557_da4a2564f2_2.get()
                                    value_29 = value_27 < value_28
                                    value_25 = value_29
                                value_30 = value_25
                                if value_25:
                                    value_31 = local_t2p_l22555_2d60edc22b_0.get()
                                    _stmt_stack[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l22561_5f118bef15_10
                                    value_34 = value_33 + 1.0
                                    value_35 = value_34
                                    if math.isnan(value_35):
                                        value_35 = 0
                                    elif math.isinf(value_35):
                                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                    else:
                                        value_35 = int(value_35)
                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                    if value_36 < 0 or value_36 >= len(value_32.cells):
                                        raise PortableFault(1, None)
                                    value_37 = value_32.cells[value_36].get()
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16(state, value_38)
                                    value_30 = value_39
                                value_40 = value_30
                                if value_30:
                                    value_41 = local_t2p_l22555_2d60edc22b_0.get()
                                    _stmt_stack[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l22561_5f118bef15_10
                                    value_44 = value_43 + 2.0
                                    value_45 = value_44
                                    if math.isnan(value_45):
                                        value_45 = 0
                                    elif math.isinf(value_45):
                                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                    else:
                                        value_45 = int(value_45)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    if value_46 < 0 or value_46 >= len(value_42.cells):
                                        raise PortableFault(1, None)
                                    value_47 = value_42.cells[value_46].get()
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = fn_t2p_rt_electron_shell_ts_hex_1379____edded02d16(state, value_48)
                                    value_40 = value_49
                                if value_40:
                                    _stmt_stack.append([])
                                    try:
                                        value_50 = local_t2p_l22560_b441f52da6_8.get()
                                        _stmt_stack[-1].append(value_50)
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l22562_18a8854c6a_21
                                        value_53 = value_51.capacity
                                        try:
                                            value_51.cells.append(_Cell(value_52))
                                            value_54 = len(value_51.cells)
                                            value_51.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                                            if value_51.capacity != value_53:
                                                value_51.owner = object()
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
                                        value_55 = local_t2p_l22560_b441f52da6_8.get()
                                        _stmt_stack[-1].append(value_55)
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l22555_2d60edc22b_0.get()
                                        _stmt_stack[-1].append(value_57)
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l22561_5f118bef15_10
                                        value_60 = value_59 + 1.0
                                        value_61 = value_60
                                        if math.isnan(value_61):
                                            value_61 = 0
                                        elif math.isinf(value_61):
                                            value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                        else:
                                            value_61 = int(value_61)
                                        value_62 = int(value_61) & ((1 << 64) - 1)
                                        if value_62 < 0 or value_62 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_63 = value_58.cells[value_62].get()
                                        value_64 = value_56.capacity
                                        try:
                                            value_56.cells.append(_Cell(value_63))
                                            value_65 = len(value_56.cells)
                                            value_56.capacity = value_64 if value_65 <= value_64 else max(value_65, max(1, value_64 * 2))
                                            if value_56.capacity != value_64:
                                                value_56.owner = object()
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
                                        value_66 = local_t2p_l22560_b441f52da6_8.get()
                                        _stmt_stack[-1].append(value_66)
                                        if value_66 is None:
                                            raise PortableFault(1, None)
                                        value_67 = value_66.get()
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l22555_2d60edc22b_0.get()
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = local_t2p_l22561_5f118bef15_10
                                        value_71 = value_70 + 2.0
                                        value_72 = value_71
                                        if math.isnan(value_72):
                                            value_72 = 0
                                        elif math.isinf(value_72):
                                            value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                        else:
                                            value_72 = int(value_72)
                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                        if value_73 < 0 or value_73 >= len(value_69.cells):
                                            raise PortableFault(1, None)
                                        value_74 = value_69.cells[value_73].get()
                                        value_75 = value_67.capacity
                                        try:
                                            value_67.cells.append(_Cell(value_74))
                                            value_76 = len(value_67.cells)
                                            value_67.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                                            if value_67.capacity != value_75:
                                                value_67.owner = object()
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
                                        value_77 = local_t2p_l22561_5f118bef15_10
                                        value_78 = value_77 + 2.0
                                        local_t2p_l22561_5f118bef15_10 = value_78
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l22562_18a8854c6a_21
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, value_80)
                                        value_82 = value_81
                                        if not value_81:
                                            value_83 = local_t2p_l22562_18a8854c6a_21
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_84)
                                            value_82 = value_85
                                        value_86 = value_82
                                        if not value_82:
                                            value_87 = local_t2p_l22562_18a8854c6a_21
                                            value_88 = value_87 == 45.0
                                            value_86 = value_88
                                        value_89 = value_86
                                        if not value_86:
                                            value_90 = local_t2p_l22562_18a8854c6a_21
                                            value_91 = value_90 == 46.0
                                            value_89 = value_91
                                        value_92 = value_89
                                        if not value_89:
                                            value_93 = local_t2p_l22562_18a8854c6a_21
                                            value_94 = value_93 == 95.0
                                            value_92 = value_94
                                        value_95 = value_92
                                        if not value_92:
                                            value_96 = local_t2p_l22562_18a8854c6a_21
                                            value_97 = value_96 == 126.0
                                            value_95 = value_97
                                        value_98 = value_95
                                        if not value_95:
                                            value_99 = local_t2p_l22562_18a8854c6a_21
                                            value_100 = value_99 == 33.0
                                            value_98 = value_100
                                        value_101 = value_98
                                        if not value_98:
                                            value_102 = local_t2p_l22562_18a8854c6a_21
                                            value_103 = value_102 == 36.0
                                            value_101 = value_103
                                        value_104 = value_101
                                        if not value_101:
                                            value_105 = local_t2p_l22562_18a8854c6a_21
                                            value_106 = value_105 == 38.0
                                            value_104 = value_106
                                        value_107 = value_104
                                        if not value_104:
                                            value_108 = local_t2p_l22562_18a8854c6a_21
                                            value_109 = value_108 == 39.0
                                            value_110 = value_109
                                            if value_109:
                                                value_111 = local_t2p_l22558_dffc04def9_3.get()
                                                value_112 = not (value_111)
                                                value_110 = value_112
                                            value_107 = value_110
                                        value_113 = value_107
                                        if not value_107:
                                            value_114 = local_t2p_l22562_18a8854c6a_21
                                            value_115 = value_114 == 40.0
                                            value_113 = value_115
                                        value_116 = value_113
                                        if not value_113:
                                            value_117 = local_t2p_l22562_18a8854c6a_21
                                            value_118 = value_117 == 41.0
                                            value_116 = value_118
                                        value_119 = value_116
                                        if not value_116:
                                            value_120 = local_t2p_l22562_18a8854c6a_21
                                            value_121 = value_120 == 42.0
                                            value_119 = value_121
                                        value_122 = value_119
                                        if not value_119:
                                            value_123 = local_t2p_l22562_18a8854c6a_21
                                            value_124 = value_123 == 43.0
                                            value_122 = value_124
                                        value_125 = value_122
                                        if not value_122:
                                            value_126 = local_t2p_l22562_18a8854c6a_21
                                            value_127 = value_126 == 44.0
                                            value_125 = value_127
                                        value_128 = value_125
                                        if not value_125:
                                            value_129 = local_t2p_l22562_18a8854c6a_21
                                            value_130 = value_129 == 47.0
                                            value_128 = value_130
                                        value_131 = value_128
                                        if not value_128:
                                            value_132 = local_t2p_l22562_18a8854c6a_21
                                            value_133 = value_132 == 58.0
                                            value_131 = value_133
                                        value_134 = value_131
                                        if not value_131:
                                            value_135 = local_t2p_l22562_18a8854c6a_21
                                            value_136 = value_135 == 59.0
                                            value_134 = value_136
                                        value_137 = value_134
                                        if not value_134:
                                            value_138 = local_t2p_l22562_18a8854c6a_21
                                            value_139 = value_138 == 61.0
                                            value_137 = value_139
                                        value_140 = value_137
                                        if not value_137:
                                            value_141 = local_t2p_l22562_18a8854c6a_21
                                            value_142 = value_141 == 63.0
                                            value_140 = value_142
                                        value_143 = value_140
                                        if not value_140:
                                            value_144 = local_t2p_l22562_18a8854c6a_21
                                            value_145 = value_144 == 64.0
                                            value_143 = value_145
                                        if value_143:
                                            def value_146():
                                                nonlocal local_t2p_l22561_5f118bef15_10, local_t2p_l22562_18a8854c6a_21
                                                with _roots.heap.statement_context:
                                                    value_147 = local_t2p_l22560_b441f52da6_8.get()
                                                    _stmt_stack[-1].append(value_147)
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147.get()
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = local_t2p_l22562_18a8854c6a_21
                                                    value_150 = value_148.capacity
                                                    try:
                                                        value_148.cells.append(_Cell(value_149))
                                                        value_151 = len(value_148.cells)
                                                        value_148.capacity = value_150 if value_151 <= value_150 else max(value_151, max(1, value_150 * 2))
                                                        if value_148.capacity != value_150:
                                                            value_148.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_146()
                                        else:
                                            def value_152():
                                                nonlocal local_t2p_l22561_5f118bef15_10, local_t2p_l22562_18a8854c6a_21
                                                with _roots.heap.statement_context:
                                                    value_153 = local_t2p_l22562_18a8854c6a_21
                                                    value_154 = value_153 > 127.0
                                                    if value_154:
                                                        with _roots.heap.statement_context:
                                                            value_155 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                                            return (value_155,)
                                                    else:
                                                        pass
                                                try:
                                                    value_156 = local_t2p_l22562_18a8854c6a_21
                                                    if 16.0 == 0.0:
                                                        value_157 = float('nan')
                                                    else:
                                                        try:
                                                            value_157 = math.fmod(value_156, 16.0)
                                                        except ValueError:
                                                            value_157 = float('nan')
                                                    local_t2p_l22563_862dd8bf91_157 = value_157
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_159 = local_t2p_l22560_b441f52da6_8.get()
                                                    _stmt_stack[-1].append(value_159)
                                                    if value_159 is None:
                                                        raise PortableFault(1, None)
                                                    value_160 = value_159.get()
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = value_160.capacity
                                                    try:
                                                        value_160.cells.append(_Cell(37.0))
                                                        value_162 = len(value_160.cells)
                                                        value_160.capacity = value_161 if value_162 <= value_161 else max(value_162, max(1, value_161 * 2))
                                                        if value_160.capacity != value_161:
                                                            value_160.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_163 = local_t2p_l22560_b441f52da6_8.get()
                                                    _stmt_stack[-1].append(value_163)
                                                    if value_163 is None:
                                                        raise PortableFault(1, None)
                                                    value_164 = value_163.get()
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = local_t2p_l22562_18a8854c6a_21
                                                    value_166 = local_t2p_l22563_862dd8bf91_157
                                                    value_167 = value_165 - value_166
                                                    if 16.0 == 0.0:
                                                        value_168 = float('nan') if value_167 == 0.0 or math.isnan(value_167) else math.copysign(float('inf'), value_167 * math.copysign(1.0, 16.0))
                                                    else:
                                                        value_168 = value_167 / 16.0
                                                    value_169 = _Cell(value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9(state, value_169)
                                                    value_171 = value_164.capacity
                                                    try:
                                                        value_164.cells.append(_Cell(value_170))
                                                        value_172 = len(value_164.cells)
                                                        value_164.capacity = value_171 if value_172 <= value_171 else max(value_172, max(1, value_171 * 2))
                                                        if value_164.capacity != value_171:
                                                            value_164.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_173 = local_t2p_l22560_b441f52da6_8.get()
                                                    _stmt_stack[-1].append(value_173)
                                                    if value_173 is None:
                                                        raise PortableFault(1, None)
                                                    value_174 = value_173.get()
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = local_t2p_l22563_862dd8bf91_157
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = fn_t2p_rt_electron_shell_ts_escapeDigit_160_ad8f2f89a9(state, value_176)
                                                    value_178 = value_174.capacity
                                                    try:
                                                        value_174.cells.append(_Cell(value_177))
                                                        value_179 = len(value_174.cells)
                                                        value_174.capacity = value_178 if value_179 <= value_178 else max(value_179, max(1, value_178 * 2))
                                                        if value_174.capacity != value_178:
                                                            value_174.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            _forwarded = value_152()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_180 = local_t2p_l22561_5f118bef15_10
                                value_181 = value_180 + 1.0
                                local_t2p_l22561_5f118bef15_10 = value_181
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
                value_182 = local_t2p_l22560_b441f52da6_8.get()
                _stmt_stack[-1].append(value_182)
                if value_182 is None:
                    raise PortableFault(1, None)
                value_183 = value_182.get()
                _stmt_stack[-1].append(value_183)
                value_184 = 0.0
                if math.isnan(value_184):
                    value_184 = 0
                elif math.isinf(value_184):
                    value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                else:
                    value_184 = int(value_184)
                value_185 = int(value_184) & ((1 << 64) - 1)
                value_186 = local_t2p_l22560_b441f52da6_8.get()
                _stmt_stack[-1].append(value_186)
                if value_186 is None:
                    raise PortableFault(1, None)
                value_187 = value_186.get()
                _stmt_stack[-1].append(value_187)
                value_188 = len(value_187.cells)
                value_189 = int(value_188) & ((1 << 64) - 1)
                value_190 = float(value_189)
                value_191 = value_190
                if math.isnan(value_191):
                    value_191 = 0
                elif math.isinf(value_191):
                    value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                else:
                    value_191 = int(value_191)
                value_192 = int(value_191) & ((1 << 64) - 1)
                if value_185 < 0 or value_192 < value_185 or value_192 > len(value_183.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_193 = _roots.keep(bytearray())
                for value_194 in range(value_185, value_192):
                    value_195 = _roots.keep(value_183.cells[value_194].get())
                    if not (0 <= value_195 <= 65535) or int(value_195) != value_195:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_196 = int(value_195)
                    value_193.append(value_196 & 255)
                    value_193.append(value_196 >> 8)
                try:
                    value_197 = value_193.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_197
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_shell_ts_dotCount_2573___c31c34a8f2(state, local_t2p_l22564_a0a85df37a_0, local_t2p_l22565_9b7d4a496f_1, local_t2p_l22566_941fb746a4_2) -> float:
    "Generated function: fn_t2p_rt_electron_shell_ts_dotCount_2573___c31c34a8f2"
    with state._heap.frame(state, (local_t2p_l22564_a0a85df37a_0, local_t2p_l22565_9b7d4a496f_1, local_t2p_l22566_941fb746a4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                local_t2p_l22567_4461722312_3 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    value_5 = local_t2p_l22565_9b7d4a496f_1.get()
                    local_t2p_l22568_38d5f12ddd_5 = value_5
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_7 = local_t2p_l22568_38d5f12ddd_5
                            value_8 = local_t2p_l22566_941fb746a4_2.get()
                            value_9 = value_7 < value_8
                            value_10 = value_9
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_10:
                            break
                        try:
                            try:
                                value_11 = local_t2p_l22564_a0a85df37a_0.get()
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                value_13 = local_t2p_l22568_38d5f12ddd_5
                                value_14 = value_13
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                local_t2p_l22569_6111fdb9db_16 = value_16
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l22569_6111fdb9db_16
                                value_19 = value_18 == 46.0
                                if value_19:
                                    try:
                                        value_20 = local_t2p_l22567_4461722312_3
                                        value_21 = value_20 + 1.0
                                        local_t2p_l22567_4461722312_3 = value_21
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    with _roots.heap.statement_context:
                                        value_22 = local_t2p_l22569_6111fdb9db_16
                                        value_23 = value_22 == 37.0
                                        value_24 = value_23
                                        if value_23:
                                            value_25 = local_t2p_l22568_38d5f12ddd_5
                                            value_26 = value_25 + 2.0
                                            value_27 = local_t2p_l22566_941fb746a4_2.get()
                                            value_28 = value_26 < value_27
                                            value_24 = value_28
                                        value_29 = value_24
                                        if value_24:
                                            value_30 = local_t2p_l22564_a0a85df37a_0.get()
                                            _stmt_stack[-1].append(value_30)
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = local_t2p_l22568_38d5f12ddd_5
                                            value_33 = value_32 + 1.0
                                            value_34 = value_33
                                            if math.isnan(value_34):
                                                value_34 = 0
                                            elif math.isinf(value_34):
                                                value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                            else:
                                                value_34 = int(value_34)
                                            value_35 = int(value_34) & ((1 << 64) - 1)
                                            if value_35 < 0 or value_35 >= len(value_31.cells):
                                                raise PortableFault(1, None)
                                            value_36 = value_31.cells[value_35].get()
                                            value_37 = value_36 == 50.0
                                            value_29 = value_37
                                        value_38 = value_29
                                        if value_29:
                                            value_39 = local_t2p_l22564_a0a85df37a_0.get()
                                            _stmt_stack[-1].append(value_39)
                                            if value_39 is None:
                                                raise PortableFault(1, None)
                                            value_40 = value_39.get()
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = local_t2p_l22568_38d5f12ddd_5
                                            value_42 = value_41 + 2.0
                                            value_43 = value_42
                                            if math.isnan(value_43):
                                                value_43 = 0
                                            elif math.isinf(value_43):
                                                value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                            else:
                                                value_43 = int(value_43)
                                            value_44 = int(value_43) & ((1 << 64) - 1)
                                            if value_44 < 0 or value_44 >= len(value_40.cells):
                                                raise PortableFault(1, None)
                                            value_45 = value_40.cells[value_44].get()
                                            value_46 = value_45 == 69.0
                                            value_47 = value_46
                                            if not value_46:
                                                value_48 = local_t2p_l22564_a0a85df37a_0.get()
                                                _stmt_stack[-1].append(value_48)
                                                if value_48 is None:
                                                    raise PortableFault(1, None)
                                                value_49 = value_48.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = local_t2p_l22568_38d5f12ddd_5
                                                value_51 = value_50 + 2.0
                                                value_52 = value_51
                                                if math.isnan(value_52):
                                                    value_52 = 0
                                                elif math.isinf(value_52):
                                                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                                else:
                                                    value_52 = int(value_52)
                                                value_53 = int(value_52) & ((1 << 64) - 1)
                                                if value_53 < 0 or value_53 >= len(value_49.cells):
                                                    raise PortableFault(1, None)
                                                value_54 = value_49.cells[value_53].get()
                                                value_55 = value_54 == 101.0
                                                value_47 = value_55
                                            value_38 = value_47
                                        if value_38:
                                            def value_56():
                                                nonlocal local_t2p_l22567_4461722312_3, local_t2p_l22568_38d5f12ddd_5, local_t2p_l22569_6111fdb9db_16
                                                try:
                                                    value_57 = local_t2p_l22567_4461722312_3
                                                    value_58 = value_57 + 1.0
                                                    local_t2p_l22567_4461722312_3 = value_58
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_59 = local_t2p_l22568_38d5f12ddd_5
                                                    value_60 = value_59 + 2.0
                                                    local_t2p_l22568_38d5f12ddd_5 = value_60
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_56()
                                        else:
                                            def value_61():
                                                nonlocal local_t2p_l22567_4461722312_3, local_t2p_l22568_38d5f12ddd_5, local_t2p_l22569_6111fdb9db_16
                                                with _roots.heap.statement_context:
                                                    return (0.0,)
                                            _forwarded = value_61()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_62 = local_t2p_l22568_38d5f12ddd_5
                                value_63 = value_62 + 1.0
                                local_t2p_l22568_38d5f12ddd_5 = value_63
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
                value_64 = local_t2p_l22567_4461722312_3
                return value_64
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

def fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd(state, local_t2p_l22570_4a1a939463_0, local_t2p_l22571_1c59a3b952_1, local_t2p_l22572_b4c1256db8_2) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd"
    with state._heap.frame(state, (local_t2p_l22570_4a1a939463_0, local_t2p_l22571_1c59a3b952_1, local_t2p_l22572_b4c1256db8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l22571_1c59a3b952_1.get()
                value_5 = local_t2p_l22572_b4c1256db8_2.get()
                value_6 = value_4 == value_5
                if value_6:
                    try:
                        return "/"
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
                with _roots.heap.scope_context:
                    try:
                        value_7 = _Vector([], 0)
                        local_t2p_l22573_b5c71d7c5d_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l22573_b5c71d7c5d_7)
                    value_10 = value_9
                local_t2p_l22574_d7d65e7033_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l22571_1c59a3b952_1.get()
                value_13 = value_12 + 1.0
                local_t2p_l22575_9a792a475d_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    value_15 = local_t2p_l22575_9a792a475d_13
                    local_t2p_l22576_13cc16df39_15 = value_15
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l22576_13cc16df39_15
                            value_18 = local_t2p_l22572_b4c1256db8_2.get()
                            value_19 = value_17 <= value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l22576_13cc16df39_15
                                value_22 = local_t2p_l22572_b4c1256db8_2.get()
                                value_23 = value_21 != value_22
                                value_24 = value_23
                                if value_23:
                                    value_25 = local_t2p_l22570_4a1a939463_0.get()
                                    _stmt_stack[-1].append(value_25)
                                    if value_25 is None:
                                        raise PortableFault(1, None)
                                    value_26 = value_25.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l22576_13cc16df39_15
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
                                    value_31 = value_30 != 47.0
                                    value_24 = value_31
                                if value_24:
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
                                value_32 = local_t2p_l22570_4a1a939463_0.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l22575_9a792a475d_13
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l22576_13cc16df39_15
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = fn_t2p_rt_electron_shell_ts_dotCount_2573___c31c34a8f2(state, value_33, value_35, value_37)
                                local_t2p_l22577_2d1ab382a4_38 = value_38
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_40 = local_t2p_l22577_2d1ab382a4_38
                                value_41 = value_40 == 1.0
                                value_42 = value_41
                                if not value_41:
                                    value_43 = local_t2p_l22577_2d1ab382a4_38
                                    value_44 = value_43 == 2.0
                                    value_42 = value_44
                                if value_42:
                                    with _roots.heap.statement_context:
                                        value_45 = local_t2p_l22577_2d1ab382a4_38
                                        value_46 = value_45 == 2.0
                                        value_47 = value_46
                                        if value_46:
                                            value_48 = local_t2p_l22574_d7d65e7033_10.get()
                                            _stmt_stack[-1].append(value_48)
                                            if value_48 is None:
                                                raise PortableFault(1, None)
                                            value_49 = value_48.get()
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = len(value_49.cells)
                                            value_51 = int(value_50) & ((1 << 64) - 1)
                                            value_52 = float(value_51)
                                            value_53 = value_52 > 0.0
                                            value_47 = value_53
                                        if value_47:
                                            def value_54():
                                                nonlocal local_t2p_l22575_9a792a475d_13, local_t2p_l22576_13cc16df39_15, local_t2p_l22577_2d1ab382a4_38
                                                with _roots.heap.statement_context:
                                                    value_55 = local_t2p_l22574_d7d65e7033_10.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    if value_55 is None:
                                                        raise PortableFault(1, None)
                                                    value_56 = value_55.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = len(value_56.cells)
                                                    value_58 = int(value_57) & ((1 << 64) - 1)
                                                    value_59 = value_58 > 0
                                                    if value_59:
                                                        with _roots.heap.statement_context:
                                                            value_60 = local_t2p_l22574_d7d65e7033_10.get()
                                                            _stmt_stack[-1].append(value_60)
                                                            value_61 = local_t2p_l22574_d7d65e7033_10.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            if value_61 is None:
                                                                raise PortableFault(1, None)
                                                            value_62 = value_61.get()
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = len(value_62.cells)
                                                            value_64 = int(value_63) & ((1 << 64) - 1)
                                                            value_65 = value_64 - 1
                                                            value_66 = int(value_65) & ((1 << 64) - 1)
                                                            if value_60 is None:
                                                                raise PortableFault(1, None)
                                                            value_67 = value_60.get()
                                                            _stmt_stack[-1].append(value_67)
                                                            if value_66 < 0 or value_66 > len(value_67.cells):
                                                                raise PortableFault(1, None)
                                                            for value_68 in value_67.cells[value_66:]:
                                                                value_68.clear()
                                                            del value_67.cells[value_66:]
                                                    else:
                                                        pass
                                            value_54()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l22576_13cc16df39_15
                                        value_70 = local_t2p_l22572_b4c1256db8_2.get()
                                        value_71 = value_69 == value_70
                                        if value_71:
                                            def value_72():
                                                nonlocal local_t2p_l22575_9a792a475d_13, local_t2p_l22576_13cc16df39_15, local_t2p_l22577_2d1ab382a4_38
                                                with _roots.heap.statement_context:
                                                    value_73 = local_t2p_l22574_d7d65e7033_10.get()
                                                    _stmt_stack[-1].append(value_73)
                                                    if value_73 is None:
                                                        raise PortableFault(1, None)
                                                    value_74 = value_73.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = value_74.capacity
                                                    try:
                                                        value_74.cells.append(_Cell(""))
                                                        value_76 = len(value_74.cells)
                                                        value_74.capacity = value_75 if value_76 <= value_75 else max(value_76, max(1, value_75 * 2))
                                                        if value_74.capacity != value_75:
                                                            value_74.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_72()
                                        else:
                                            pass
                                else:
                                    _stmt_stack.append([])
                                    try:
                                        value_77 = local_t2p_l22574_d7d65e7033_10.get()
                                        _stmt_stack[-1].append(value_77)
                                        if value_77 is None:
                                            raise PortableFault(1, None)
                                        value_78 = value_77.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = local_t2p_l22570_4a1a939463_0.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l22575_9a792a475d_13
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l22576_13cc16df39_15
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell(False)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_80, value_82, value_84, value_85)
                                        value_87 = value_78.capacity
                                        try:
                                            value_78.cells.append(_Cell(value_86))
                                            value_88 = len(value_78.cells)
                                            value_78.capacity = value_87 if value_88 <= value_87 else max(value_88, max(1, value_87 * 2))
                                            if value_78.capacity != value_87:
                                                value_78.owner = object()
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
                                value_89 = local_t2p_l22576_13cc16df39_15
                                value_90 = value_89 + 1.0
                                local_t2p_l22575_9a792a475d_13 = value_90
                            finally:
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
                                value_91 = local_t2p_l22576_13cc16df39_15
                                value_92 = value_91 + 1.0
                                local_t2p_l22576_13cc16df39_15 = value_92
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
                local_t2p_l22578_105dd044ef_92 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l22579_bc09b6ccba_93 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_95 = local_t2p_l22579_bc09b6ccba_93
                            value_96 = local_t2p_l22574_d7d65e7033_10.get()
                            if value_96 is None:
                                raise PortableFault(1, None)
                            value_97 = value_96.get()
                            value_98 = len(value_97.cells)
                            value_99 = int(value_98) & ((1 << 64) - 1)
                            value_100 = float(value_99)
                            value_101 = value_95 < value_100
                            value_102 = value_101
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_102:
                            break
                        try:
                            try:
                                value_103 = local_t2p_l22578_105dd044ef_92
                                value_104 = local_t2p_l22574_d7d65e7033_10.get()
                                if value_104 is None:
                                    raise PortableFault(1, None)
                                value_105 = value_104.get()
                                value_106 = local_t2p_l22579_bc09b6ccba_93
                                value_107 = value_106
                                if math.isnan(value_107):
                                    value_107 = 0
                                elif math.isinf(value_107):
                                    value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                else:
                                    value_107 = int(value_107)
                                value_108 = int(value_107) & ((1 << 64) - 1)
                                if value_108 < 0 or value_108 >= len(value_105.cells):
                                    raise PortableFault(1, None)
                                value_109 = value_105.cells[value_108].get()
                                value_110 = "/" + value_109
                                value_111 = value_103 + value_110
                                local_t2p_l22578_105dd044ef_92 = value_111
                            finally:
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
                                value_112 = local_t2p_l22579_bc09b6ccba_93
                                value_113 = value_112 + 1.0
                                local_t2p_l22579_bc09b6ccba_93 = value_113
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
                value_114 = local_t2p_l22578_105dd044ef_92
                return value_114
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

_linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec = False
def fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec(state, local_t2p_l22580_6011d8c756_0) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec"
    global _linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec, unit_124f83b4607b
    if not _linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec:
        from pcc_electron.runtime.units.runtime_source import electron_url_authority_2add285b38 as unit_124f83b4607b
        _linked_fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec = True
    with state._heap.frame(state, (local_t2p_l22580_6011d8c756_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l22580_6011d8c756_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l22581_264ed0c429_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l22581_264ed0c429_5)
                    value_8 = value_7
                local_t2p_l22582_39b4994ad4_8 = value_8
                _roots.scopes[-1].append(local_t2p_l22582_39b4994ad4_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = _Vector([], 0)
                        local_t2p_l22583_464233c923_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l22583_464233c923_10)
                    value_13 = value_12
                local_t2p_l22584_0d65469f3f_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l22585_5c5c5248f0_14 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_16 = local_t2p_l22582_39b4994ad4_8
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = len(value_17.cells)
                value_19 = int(value_18) & ((1 << 64) - 1)
                value_20 = float(value_19)
                local_t2p_l22586_a14da4827f_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_22 = local_t2p_l22585_5c5c5248f0_14
                        value_23 = local_t2p_l22586_a14da4827f_20
                        value_24 = value_22 < value_23
                        value_25 = value_24
                        if value_24:
                            value_26 = local_t2p_l22582_39b4994ad4_8
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = local_t2p_l22585_5c5c5248f0_14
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
                            value_32 = value_31 <= 32.0
                            value_25 = value_32
                        value_33 = value_25
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_33:
                        break
                    try:
                        try:
                            value_34 = local_t2p_l22585_5c5c5248f0_14
                            value_35 = value_34 + 1.0
                            local_t2p_l22585_5c5c5248f0_14 = value_35
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_36 = local_t2p_l22586_a14da4827f_20
                        value_37 = local_t2p_l22585_5c5c5248f0_14
                        value_38 = value_36 > value_37
                        value_39 = value_38
                        if value_38:
                            value_40 = local_t2p_l22582_39b4994ad4_8
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = local_t2p_l22586_a14da4827f_20
                            value_43 = value_42 - 1.0
                            value_44 = value_43
                            if math.isnan(value_44):
                                value_44 = 0
                            elif math.isinf(value_44):
                                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                            else:
                                value_44 = int(value_44)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            if value_45 < 0 or value_45 >= len(value_41.cells):
                                raise PortableFault(1, None)
                            value_46 = value_41.cells[value_45].get()
                            value_47 = value_46 <= 32.0
                            value_39 = value_47
                        value_48 = value_39
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_48:
                        break
                    try:
                        try:
                            value_49 = local_t2p_l22586_a14da4827f_20
                            value_50 = value_49 - 1.0
                            local_t2p_l22586_a14da4827f_20 = value_50
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_51 = local_t2p_l22585_5c5c5248f0_14
                    local_t2p_l22587_bb408a087d_51 = value_51
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_53 = local_t2p_l22587_bb408a087d_51
                            value_54 = local_t2p_l22586_a14da4827f_20
                            value_55 = value_53 < value_54
                            value_56 = value_55
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_56:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l22582_39b4994ad4_8
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l22587_bb408a087d_51
                                value_60 = value_59
                                if math.isnan(value_60):
                                    value_60 = 0
                                elif math.isinf(value_60):
                                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                else:
                                    value_60 = int(value_60)
                                value_61 = int(value_60) & ((1 << 64) - 1)
                                if value_61 < 0 or value_61 >= len(value_58.cells):
                                    raise PortableFault(1, None)
                                value_62 = value_58.cells[value_61].get()
                                value_63 = value_62 != 9.0
                                value_64 = value_63
                                if value_63:
                                    value_65 = local_t2p_l22582_39b4994ad4_8
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l22587_bb408a087d_51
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
                                    value_71 = value_70 != 10.0
                                    value_64 = value_71
                                value_72 = value_64
                                if value_64:
                                    value_73 = local_t2p_l22582_39b4994ad4_8
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l22587_bb408a087d_51
                                    value_76 = value_75
                                    if math.isnan(value_76):
                                        value_76 = 0
                                    elif math.isinf(value_76):
                                        value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                    else:
                                        value_76 = int(value_76)
                                    value_77 = int(value_76) & ((1 << 64) - 1)
                                    if value_77 < 0 or value_77 >= len(value_74.cells):
                                        raise PortableFault(1, None)
                                    value_78 = value_74.cells[value_77].get()
                                    value_79 = value_78 != 13.0
                                    value_72 = value_79
                                if value_72:
                                    with _roots.heap.statement_context:
                                        value_80 = local_t2p_l22584_0d65469f3f_13.get()
                                        _stmt_stack[-1].append(value_80)
                                        if value_80 is None:
                                            raise PortableFault(1, None)
                                        value_81 = value_80.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = local_t2p_l22582_39b4994ad4_8
                                        if value_82 is None:
                                            raise PortableFault(1, None)
                                        value_83 = value_82.get()
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = local_t2p_l22587_bb408a087d_51
                                        value_85 = value_84
                                        if math.isnan(value_85):
                                            value_85 = 0
                                        elif math.isinf(value_85):
                                            value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                        else:
                                            value_85 = int(value_85)
                                        value_86 = int(value_85) & ((1 << 64) - 1)
                                        if value_86 < 0 or value_86 >= len(value_83.cells):
                                            raise PortableFault(1, None)
                                        value_87 = value_83.cells[value_86].get()
                                        value_88 = value_81.capacity
                                        try:
                                            value_81.cells.append(_Cell(value_87))
                                            value_89 = len(value_81.cells)
                                            value_81.capacity = value_88 if value_89 <= value_88 else max(value_89, max(1, value_88 * 2))
                                            if value_81.capacity != value_88:
                                                value_81.owner = object()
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
                                value_90 = local_t2p_l22587_bb408a087d_51
                                value_91 = value_90 + 1.0
                                local_t2p_l22587_bb408a087d_51 = value_91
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
                value_92 = local_t2p_l22584_0d65469f3f_13.get()
                _stmt_stack[-1].append(value_92)
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = len(value_93.cells)
                value_95 = int(value_94) & ((1 << 64) - 1)
                value_96 = float(value_95)
                value_97 = value_96 == 0.0
                value_98 = value_97
                if not value_97:
                    value_99 = local_t2p_l22584_0d65469f3f_13.get()
                    _stmt_stack[-1].append(value_99)
                    if value_99 is None:
                        raise PortableFault(1, None)
                    value_100 = value_99.get()
                    _stmt_stack[-1].append(value_100)
                    value_101 = 0.0
                    if math.isnan(value_101):
                        value_101 = 0
                    elif math.isinf(value_101):
                        value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                    else:
                        value_101 = int(value_101)
                    value_102 = int(value_101) & ((1 << 64) - 1)
                    if value_102 < 0 or value_102 >= len(value_100.cells):
                        raise PortableFault(1, None)
                    value_103 = value_100.cells[value_102].get()
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, value_104)
                    value_106 = not (value_105)
                    value_98 = value_106
                if value_98:
                    _stmt_stack.append([])
                    try:
                        raise _Return("")
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_107 = _Vector([], 0)
                        local_t2p_l22588_f3043420b1_107 = _roots.bind(_Cell(value_107))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_109 = _roots.keep(local_t2p_l22588_f3043420b1_107)
                    value_110 = value_109
                local_t2p_l22589_eedebb566c_110 = value_110
                _roots.scopes[-1].append(local_t2p_l22589_eedebb566c_110)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l22590_ece5736165_111 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_113 = local_t2p_l22590_ece5736165_111
                        value_114 = local_t2p_l22584_0d65469f3f_13.get()
                        if value_114 is None:
                            raise PortableFault(1, None)
                        value_115 = value_114.get()
                        value_116 = len(value_115.cells)
                        value_117 = int(value_116) & ((1 << 64) - 1)
                        value_118 = float(value_117)
                        value_119 = value_113 < value_118
                        value_120 = value_119
                        if value_119:
                            value_121 = local_t2p_l22584_0d65469f3f_13.get()
                            if value_121 is None:
                                raise PortableFault(1, None)
                            value_122 = value_121.get()
                            value_123 = local_t2p_l22590_ece5736165_111
                            value_124 = value_123
                            if math.isnan(value_124):
                                value_124 = 0
                            elif math.isinf(value_124):
                                value_124 = ((1 << 64) - 1) if value_124 > 0 else 0
                            else:
                                value_124 = int(value_124)
                            value_125 = int(value_124) & ((1 << 64) - 1)
                            if value_125 < 0 or value_125 >= len(value_122.cells):
                                raise PortableFault(1, None)
                            value_126 = value_122.cells[value_125].get()
                            value_127 = value_126 != 58.0
                            value_120 = value_127
                        value_128 = value_120
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_128:
                        break
                    try:
                        try:
                            value_129 = local_t2p_l22584_0d65469f3f_13.get()
                            if value_129 is None:
                                raise PortableFault(1, None)
                            value_130 = value_129.get()
                            value_131 = local_t2p_l22590_ece5736165_111
                            value_132 = value_131
                            if math.isnan(value_132):
                                value_132 = 0
                            elif math.isinf(value_132):
                                value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                            else:
                                value_132 = int(value_132)
                            value_133 = int(value_132) & ((1 << 64) - 1)
                            if value_133 < 0 or value_133 >= len(value_130.cells):
                                raise PortableFault(1, None)
                            value_134 = value_130.cells[value_133].get()
                            local_t2p_l22591_29f8fa70db_134 = value_134
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_136 = local_t2p_l22591_29f8fa70db_134
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = fn_t2p_rt_electron_shell_ts_letter_1302____f8c763d2e8(state, value_137)
                            value_139 = not (value_138)
                            value_140 = value_139
                            if value_139:
                                value_141 = local_t2p_l22591_29f8fa70db_134
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_142)
                                value_144 = not (value_143)
                                value_140 = value_144
                            value_145 = value_140
                            if value_140:
                                value_146 = local_t2p_l22591_29f8fa70db_134
                                value_147 = value_146 != 43.0
                                value_145 = value_147
                            value_148 = value_145
                            if value_145:
                                value_149 = local_t2p_l22591_29f8fa70db_134
                                value_150 = value_149 != 45.0
                                value_148 = value_150
                            value_151 = value_148
                            if value_148:
                                value_152 = local_t2p_l22591_29f8fa70db_134
                                value_153 = value_152 != 46.0
                                value_151 = value_153
                            if value_151:
                                _stmt_stack.append([])
                                try:
                                    raise _Return("")
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_154 = local_t2p_l22589_eedebb566c_110
                            if value_154 is None:
                                raise PortableFault(1, None)
                            value_155 = value_154.get()
                            _stmt_stack[-1].append(value_155)
                            value_156 = local_t2p_l22591_29f8fa70db_134
                            value_157 = value_156 >= 65.0
                            value_158 = value_157
                            if value_157:
                                value_159 = local_t2p_l22591_29f8fa70db_134
                                value_160 = value_159 <= 90.0
                                value_158 = value_160
                            if value_158:
                                value_162 = local_t2p_l22591_29f8fa70db_134
                                value_163 = value_162 + 32.0
                                value_161 = value_163
                            else:
                                value_164 = local_t2p_l22591_29f8fa70db_134
                                value_161 = value_164
                            value_165 = value_155.capacity
                            try:
                                value_155.cells.append(_Cell(value_161))
                                value_166 = len(value_155.cells)
                                value_155.capacity = value_165 if value_166 <= value_165 else max(value_166, max(1, value_165 * 2))
                                if value_155.capacity != value_165:
                                    value_155.owner = object()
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
                            value_167 = local_t2p_l22590_ece5736165_111
                            value_168 = value_167 + 1.0
                            local_t2p_l22590_ece5736165_111 = value_168
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_169 = local_t2p_l22590_ece5736165_111
                value_170 = local_t2p_l22584_0d65469f3f_13.get()
                _stmt_stack[-1].append(value_170)
                if value_170 is None:
                    raise PortableFault(1, None)
                value_171 = value_170.get()
                _stmt_stack[-1].append(value_171)
                value_172 = len(value_171.cells)
                value_173 = int(value_172) & ((1 << 64) - 1)
                value_174 = float(value_173)
                value_175 = value_169 == value_174
                if value_175:
                    _stmt_stack.append([])
                    try:
                        raise _Return("")
                    except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l22589_eedebb566c_110
                if value_176 is None:
                    raise PortableFault(1, None)
                value_177 = value_176.get()
                _stmt_stack[-1].append(value_177)
                value_178 = 0.0
                if math.isnan(value_178):
                    value_178 = 0
                elif math.isinf(value_178):
                    value_178 = ((1 << 64) - 1) if value_178 > 0 else 0
                else:
                    value_178 = int(value_178)
                value_179 = int(value_178) & ((1 << 64) - 1)
                value_180 = local_t2p_l22589_eedebb566c_110
                if value_180 is None:
                    raise PortableFault(1, None)
                value_181 = value_180.get()
                _stmt_stack[-1].append(value_181)
                value_182 = len(value_181.cells)
                value_183 = int(value_182) & ((1 << 64) - 1)
                value_184 = float(value_183)
                value_185 = value_184
                if math.isnan(value_185):
                    value_185 = 0
                elif math.isinf(value_185):
                    value_185 = ((1 << 64) - 1) if value_185 > 0 else 0
                else:
                    value_185 = int(value_185)
                value_186 = int(value_185) & ((1 << 64) - 1)
                if value_179 < 0 or value_186 < value_179 or value_186 > len(value_177.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_187 = _roots.keep(bytearray())
                for value_188 in range(value_179, value_186):
                    value_189 = _roots.keep(value_177.cells[value_188].get())
                    if not (0 <= value_189 <= 65535) or int(value_189) != value_189:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_190 = int(value_189)
                    value_187.append(value_190 & 255)
                    value_187.append(value_190 >> 8)
                try:
                    value_191 = value_187.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l22592_7951eb6e8c_191 = value_191
            except (_Return, _Thrown) as _stmt_error:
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
                value_193 = local_t2p_l22592_7951eb6e8c_191
                value_194 = value_193 == "http"
                value_195 = value_194
                if not value_194:
                    value_196 = local_t2p_l22592_7951eb6e8c_191
                    value_197 = value_196 == "https"
                    value_195 = value_197
                local_t2p_l22593_a9c8b6f801_197 = value_195
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_199 = local_t2p_l22590_ece5736165_111
                value_200 = value_199 + 1.0
                local_t2p_l22594_ed7fbdaa4d_200 = value_200
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_202 = local_t2p_l22590_ece5736165_111
                value_203 = value_202 + 1.0
                local_t2p_l22595_0e1a2c420a_203 = value_203
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_205 = local_t2p_l22592_7951eb6e8c_191
                value_206 = value_205 == "mailto"
                if value_206:
                    try:
                        value_207 = local_t2p_l22584_0d65469f3f_13.get()
                        if value_207 is None:
                            raise PortableFault(1, None)
                        value_208 = value_207.get()
                        value_209 = len(value_208.cells)
                        value_210 = int(value_209) & ((1 << 64) - 1)
                        value_211 = float(value_210)
                        local_t2p_l22595_0e1a2c420a_203 = value_211
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_212 = local_t2p_l22595_0e1a2c420a_203
                                value_213 = local_t2p_l22584_0d65469f3f_13.get()
                                if value_213 is None:
                                    raise PortableFault(1, None)
                                value_214 = value_213.get()
                                value_215 = len(value_214.cells)
                                value_216 = int(value_215) & ((1 << 64) - 1)
                                value_217 = float(value_216)
                                value_218 = value_212 < value_217
                                value_219 = value_218
                                if value_218:
                                    value_220 = local_t2p_l22584_0d65469f3f_13.get()
                                    if value_220 is None:
                                        raise PortableFault(1, None)
                                    value_221 = value_220.get()
                                    value_222 = local_t2p_l22595_0e1a2c420a_203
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
                                    value_226 = value_225 != 35.0
                                    value_219 = value_226
                                value_227 = value_219
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_227:
                                break
                            try:
                                try:
                                    value_228 = local_t2p_l22595_0e1a2c420a_203
                                    value_229 = value_228 + 1.0
                                    local_t2p_l22595_0e1a2c420a_203 = value_229
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_230 = local_t2p_l22594_ed7fbdaa4d_200
                        value_231 = local_t2p_l22595_0e1a2c420a_203
                        value_232 = value_230 < value_231
                        value_233 = value_232
                        if value_232:
                            value_234 = local_t2p_l22584_0d65469f3f_13.get()
                            if value_234 is None:
                                raise PortableFault(1, None)
                            value_235 = value_234.get()
                            value_236 = local_t2p_l22594_ed7fbdaa4d_200
                            value_237 = value_236
                            if math.isnan(value_237):
                                value_237 = 0
                            elif math.isinf(value_237):
                                value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
                            else:
                                value_237 = int(value_237)
                            value_238 = int(value_237) & ((1 << 64) - 1)
                            if value_238 < 0 or value_238 >= len(value_235.cells):
                                raise PortableFault(1, None)
                            value_239 = value_235.cells[value_238].get()
                            value_240 = value_239 != 63.0
                            value_233 = value_240
                        value_241 = value_233
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_241:
                        break
                    try:
                        try:
                            value_242 = local_t2p_l22594_ed7fbdaa4d_200
                            value_243 = value_242 + 1.0
                            local_t2p_l22594_ed7fbdaa4d_200 = value_243
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_244 = local_t2p_l22590_ece5736165_111
                    value_245 = value_244 + 1.0
                    local_t2p_l22596_6d767d4d37_245 = value_245
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_247 = local_t2p_l22596_6d767d4d37_245
                            value_248 = local_t2p_l22584_0d65469f3f_13.get()
                            if value_248 is None:
                                raise PortableFault(1, None)
                            value_249 = value_248.get()
                            value_250 = len(value_249.cells)
                            value_251 = int(value_250) & ((1 << 64) - 1)
                            value_252 = float(value_251)
                            value_253 = value_247 < value_252
                            value_254 = value_253
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_254:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_255 = local_t2p_l22584_0d65469f3f_13.get()
                                _stmt_stack[-1].append(value_255)
                                if value_255 is None:
                                    raise PortableFault(1, None)
                                value_256 = value_255.get()
                                _stmt_stack[-1].append(value_256)
                                value_257 = local_t2p_l22596_6d767d4d37_245
                                value_258 = value_257
                                if math.isnan(value_258):
                                    value_258 = 0
                                elif math.isinf(value_258):
                                    value_258 = ((1 << 64) - 1) if value_258 > 0 else 0
                                else:
                                    value_258 = int(value_258)
                                value_259 = int(value_258) & ((1 << 64) - 1)
                                if value_259 < 0 or value_259 >= len(value_256.cells):
                                    raise PortableFault(1, None)
                                value_260 = value_256.cells[value_259].get()
                                value_261 = value_260 > 127.0
                                value_262 = value_261
                                if not value_261:
                                    value_263 = local_t2p_l22584_0d65469f3f_13.get()
                                    _stmt_stack[-1].append(value_263)
                                    if value_263 is None:
                                        raise PortableFault(1, None)
                                    value_264 = value_263.get()
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = local_t2p_l22596_6d767d4d37_245
                                    value_266 = value_265
                                    if math.isnan(value_266):
                                        value_266 = 0
                                    elif math.isinf(value_266):
                                        value_266 = ((1 << 64) - 1) if value_266 > 0 else 0
                                    else:
                                        value_266 = int(value_266)
                                    value_267 = int(value_266) & ((1 << 64) - 1)
                                    if value_267 < 0 or value_267 >= len(value_264.cells):
                                        raise PortableFault(1, None)
                                    value_268 = value_264.cells[value_267].get()
                                    value_269 = value_268 == 92.0
                                    value_262 = value_269
                                if value_262:
                                    with _roots.heap.statement_context:
                                        value_270 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                        raise _Return(value_270)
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
                                value_271 = local_t2p_l22596_6d767d4d37_245
                                value_272 = value_271 + 1.0
                                local_t2p_l22596_6d767d4d37_245 = value_272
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
                value_273 = local_t2p_l22592_7951eb6e8c_191
                value_274 = value_273 + ":"
                local_t2p_l22597_dcfac2d992_274 = value_274
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_276 = local_t2p_l22593_a9c8b6f801_197
                if value_276:
                    _stmt_stack.append([])
                    try:
                        value_277 = local_t2p_l22590_ece5736165_111
                        value_278 = value_277 + 2.0
                        value_279 = local_t2p_l22594_ed7fbdaa4d_200
                        value_280 = value_278 >= value_279
                        value_281 = value_280
                        if not value_280:
                            value_282 = local_t2p_l22584_0d65469f3f_13.get()
                            _stmt_stack[-1].append(value_282)
                            if value_282 is None:
                                raise PortableFault(1, None)
                            value_283 = value_282.get()
                            _stmt_stack[-1].append(value_283)
                            value_284 = local_t2p_l22590_ece5736165_111
                            value_285 = value_284 + 1.0
                            value_286 = value_285
                            if math.isnan(value_286):
                                value_286 = 0
                            elif math.isinf(value_286):
                                value_286 = ((1 << 64) - 1) if value_286 > 0 else 0
                            else:
                                value_286 = int(value_286)
                            value_287 = int(value_286) & ((1 << 64) - 1)
                            if value_287 < 0 or value_287 >= len(value_283.cells):
                                raise PortableFault(1, None)
                            value_288 = value_283.cells[value_287].get()
                            value_289 = value_288 != 47.0
                            value_281 = value_289
                        value_290 = value_281
                        if not value_281:
                            value_291 = local_t2p_l22584_0d65469f3f_13.get()
                            _stmt_stack[-1].append(value_291)
                            if value_291 is None:
                                raise PortableFault(1, None)
                            value_292 = value_291.get()
                            _stmt_stack[-1].append(value_292)
                            value_293 = local_t2p_l22590_ece5736165_111
                            value_294 = value_293 + 2.0
                            value_295 = value_294
                            if math.isnan(value_295):
                                value_295 = 0
                            elif math.isinf(value_295):
                                value_295 = ((1 << 64) - 1) if value_295 > 0 else 0
                            else:
                                value_295 = int(value_295)
                            value_296 = int(value_295) & ((1 << 64) - 1)
                            if value_296 < 0 or value_296 >= len(value_292.cells):
                                raise PortableFault(1, None)
                            value_297 = value_292.cells[value_296].get()
                            value_298 = value_297 != 47.0
                            value_290 = value_298
                        if value_290:
                            _stmt_stack.append([])
                            try:
                                value_299 = local_t2p_l22590_ece5736165_111
                                value_300 = value_299 + 1.0
                                value_301 = local_t2p_l22594_ed7fbdaa4d_200
                                value_302 = value_300 == value_301
                                if value_302:
                                    _stmt_stack.append([])
                                    try:
                                        raise _Return("")
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_303 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                raise _Return(value_303)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_304 = local_t2p_l22590_ece5736165_111
                        value_305 = value_304 + 3.0
                        local_t2p_l22598_b62644e2f9_305 = value_305
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_307 = local_t2p_l22598_b62644e2f9_305
                                value_308 = local_t2p_l22594_ed7fbdaa4d_200
                                value_309 = value_307 < value_308
                                value_310 = value_309
                                if value_309:
                                    value_311 = local_t2p_l22584_0d65469f3f_13.get()
                                    if value_311 is None:
                                        raise PortableFault(1, None)
                                    value_312 = value_311.get()
                                    value_313 = local_t2p_l22598_b62644e2f9_305
                                    value_314 = value_313
                                    if math.isnan(value_314):
                                        value_314 = 0
                                    elif math.isinf(value_314):
                                        value_314 = ((1 << 64) - 1) if value_314 > 0 else 0
                                    else:
                                        value_314 = int(value_314)
                                    value_315 = int(value_314) & ((1 << 64) - 1)
                                    if value_315 < 0 or value_315 >= len(value_312.cells):
                                        raise PortableFault(1, None)
                                    value_316 = value_312.cells[value_315].get()
                                    value_317 = value_316 == 47.0
                                    value_310 = value_317
                                value_318 = value_310
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_318:
                                break
                            try:
                                try:
                                    value_319 = local_t2p_l22598_b62644e2f9_305
                                    value_320 = value_319 + 1.0
                                    local_t2p_l22598_b62644e2f9_305 = value_320
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_321 = local_t2p_l22598_b62644e2f9_305
                        local_t2p_l22599_65b94ec14e_321 = value_321
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_323 = local_t2p_l22599_65b94ec14e_321
                                value_324 = local_t2p_l22594_ed7fbdaa4d_200
                                value_325 = value_323 < value_324
                                value_326 = value_325
                                if value_325:
                                    value_327 = local_t2p_l22584_0d65469f3f_13.get()
                                    if value_327 is None:
                                        raise PortableFault(1, None)
                                    value_328 = value_327.get()
                                    value_329 = local_t2p_l22599_65b94ec14e_321
                                    value_330 = value_329
                                    if math.isnan(value_330):
                                        value_330 = 0
                                    elif math.isinf(value_330):
                                        value_330 = ((1 << 64) - 1) if value_330 > 0 else 0
                                    else:
                                        value_330 = int(value_330)
                                    value_331 = int(value_330) & ((1 << 64) - 1)
                                    if value_331 < 0 or value_331 >= len(value_328.cells):
                                        raise PortableFault(1, None)
                                    value_332 = value_328.cells[value_331].get()
                                    value_333 = value_332 != 47.0
                                    value_326 = value_333
                                value_334 = value_326
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_334:
                                break
                            try:
                                try:
                                    value_335 = local_t2p_l22599_65b94ec14e_321
                                    value_336 = value_335 + 1.0
                                    local_t2p_l22599_65b94ec14e_321 = value_336
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_337 = local_t2p_l22599_65b94ec14e_321
                        value_338 = local_t2p_l22598_b62644e2f9_305
                        value_339 = value_337 == value_338
                        if value_339:
                            _stmt_stack.append([])
                            try:
                                raise _Return("")
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_340 = local_t2p_l22592_7951eb6e8c_191
                        value_341 = value_340 + "://"
                        value_342 = local_t2p_l22584_0d65469f3f_13.get()
                        _stmt_stack[-1].append(value_342)
                        if value_342 is None:
                            raise PortableFault(1, None)
                        value_343 = value_342.get()
                        _stmt_stack[-1].append(value_343)
                        value_344 = local_t2p_l22598_b62644e2f9_305
                        value_345 = value_344
                        if math.isnan(value_345):
                            value_345 = 0
                        elif math.isinf(value_345):
                            value_345 = ((1 << 64) - 1) if value_345 > 0 else 0
                        else:
                            value_345 = int(value_345)
                        value_346 = int(value_345) & ((1 << 64) - 1)
                        value_347 = local_t2p_l22599_65b94ec14e_321
                        value_348 = value_347
                        if math.isnan(value_348):
                            value_348 = 0
                        elif math.isinf(value_348):
                            value_348 = ((1 << 64) - 1) if value_348 > 0 else 0
                        else:
                            value_348 = int(value_348)
                        value_349 = int(value_348) & ((1 << 64) - 1)
                        if value_346 < 0 or value_349 < value_346 or value_349 > len(value_343.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_350 = _roots.keep(bytearray())
                        for value_351 in range(value_346, value_349):
                            value_352 = _roots.keep(value_343.cells[value_351].get())
                            if not (0 <= value_352 <= 65535) or int(value_352) != value_352:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_353 = int(value_352)
                            value_350.append(value_353 & 255)
                            value_350.append(value_353 >> 8)
                        try:
                            value_354 = value_350.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_355 = value_341 + value_354
                        local_t2p_l22600_a9b222fc13_355 = value_355
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l22601_40602c4cb9_356 = ""
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_358 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_360 = local_t2p_l22600_a9b222fc13_355
                                    value_361 = _Cell(value_360)
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, value_361)
                                    _stmt_stack[-1].append(value_362)
                                    if value_362 is None:
                                        raise PortableFault(1, None)
                                    value_363 = value_362.get()
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = (value_363._fields[2].get() if value_363._addressed & (1 << 2) else value_363._fields[2])
                                    local_t2p_l22601_40602c4cb9_356 = value_364
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_359:
                                if value_359.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l22602_832cbc3651_364 = _roots.bind(_Cell(value_359.value))
                                        _stmt_stack.append([])
                                        try:
                                            raise _Return("")
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_359:
                            value_358 = value_359
                        if not isinstance(value_358, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_358):
                                    pass
                            except BaseException as value_359:
                                value_358 = value_359
                        if value_358 is not None:
                            raise value_358
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_366 = local_t2p_l22597_dcfac2d992_274
                        value_367 = local_t2p_l22601_40602c4cb9_356
                        value_368 = "//" + value_367
                        value_369 = local_t2p_l22584_0d65469f3f_13.get()
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = local_t2p_l22599_65b94ec14e_321
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = local_t2p_l22594_ed7fbdaa4d_200
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd(state, value_370, value_372, value_374)
                        value_376 = value_368 + value_375
                        value_377 = value_366 + value_376
                        local_t2p_l22597_dcfac2d992_274 = value_377
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_378 = local_t2p_l22592_7951eb6e8c_191
                        value_379 = value_378 == "mailto"
                        if value_379:
                            _stmt_stack.append([])
                            try:
                                value_380 = local_t2p_l22590_ece5736165_111
                                value_381 = value_380 + 1.0
                                value_382 = local_t2p_l22594_ed7fbdaa4d_200
                                value_383 = value_381 == value_382
                                value_384 = value_383
                                if not value_383:
                                    value_385 = local_t2p_l22584_0d65469f3f_13.get()
                                    _stmt_stack[-1].append(value_385)
                                    if value_385 is None:
                                        raise PortableFault(1, None)
                                    value_386 = value_385.get()
                                    _stmt_stack[-1].append(value_386)
                                    value_387 = local_t2p_l22590_ece5736165_111
                                    value_388 = value_387 + 1.0
                                    value_389 = value_388
                                    if math.isnan(value_389):
                                        value_389 = 0
                                    elif math.isinf(value_389):
                                        value_389 = ((1 << 64) - 1) if value_389 > 0 else 0
                                    else:
                                        value_389 = int(value_389)
                                    value_390 = int(value_389) & ((1 << 64) - 1)
                                    if value_390 < 0 or value_390 >= len(value_386.cells):
                                        raise PortableFault(1, None)
                                    value_391 = value_386.cells[value_390].get()
                                    value_392 = value_391 == 47.0
                                    value_384 = value_392
                                if value_384:
                                    _stmt_stack.append([])
                                    try:
                                        value_393 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                        raise _Return(value_393)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    value_394 = local_t2p_l22590_ece5736165_111
                                    value_395 = value_394 + 1.0
                                    local_t2p_l22603_cf0a566eb1_395 = value_395
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_397 = local_t2p_l22603_cf0a566eb1_395
                                            value_398 = local_t2p_l22584_0d65469f3f_13.get()
                                            if value_398 is None:
                                                raise PortableFault(1, None)
                                            value_399 = value_398.get()
                                            value_400 = len(value_399.cells)
                                            value_401 = int(value_400) & ((1 << 64) - 1)
                                            value_402 = float(value_401)
                                            value_403 = value_397 < value_402
                                            value_404 = value_403
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_404:
                                            break
                                        try:
                                            def value_405():
                                                nonlocal local_t2p_l22585_5c5c5248f0_14, local_t2p_l22586_a14da4827f_20, local_t2p_l22590_ece5736165_111, local_t2p_l22592_7951eb6e8c_191, local_t2p_l22593_a9c8b6f801_197, local_t2p_l22594_ed7fbdaa4d_200, local_t2p_l22595_0e1a2c420a_203, local_t2p_l22597_dcfac2d992_274, local_t2p_l22603_cf0a566eb1_395
                                                with _roots.heap.statement_context:
                                                    value_406 = local_t2p_l22584_0d65469f3f_13.get()
                                                    _stmt_stack[-1].append(value_406)
                                                    if value_406 is None:
                                                        raise PortableFault(1, None)
                                                    value_407 = value_406.get()
                                                    _stmt_stack[-1].append(value_407)
                                                    value_408 = local_t2p_l22603_cf0a566eb1_395
                                                    value_409 = value_408
                                                    if math.isnan(value_409):
                                                        value_409 = 0
                                                    elif math.isinf(value_409):
                                                        value_409 = ((1 << 64) - 1) if value_409 > 0 else 0
                                                    else:
                                                        value_409 = int(value_409)
                                                    value_410 = int(value_409) & ((1 << 64) - 1)
                                                    if value_410 < 0 or value_410 >= len(value_407.cells):
                                                        raise PortableFault(1, None)
                                                    value_411 = value_407.cells[value_410].get()
                                                    value_412 = value_411 == 39.0
                                                    if value_412:
                                                        with _roots.heap.statement_context:
                                                            value_413 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                                            raise _Return(value_413)
                                                    else:
                                                        pass
                                            value_405()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_414():
                                                nonlocal local_t2p_l22585_5c5c5248f0_14, local_t2p_l22586_a14da4827f_20, local_t2p_l22590_ece5736165_111, local_t2p_l22592_7951eb6e8c_191, local_t2p_l22593_a9c8b6f801_197, local_t2p_l22594_ed7fbdaa4d_200, local_t2p_l22595_0e1a2c420a_203, local_t2p_l22597_dcfac2d992_274, local_t2p_l22603_cf0a566eb1_395
                                                try:
                                                    value_415 = local_t2p_l22603_cf0a566eb1_395
                                                    value_416 = value_415 + 1.0
                                                    local_t2p_l22603_cf0a566eb1_395 = value_416
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_414()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_417 = local_t2p_l22597_dcfac2d992_274
                                value_418 = local_t2p_l22584_0d65469f3f_13.get()
                                _stmt_stack[-1].append(value_418)
                                value_419 = _Cell(value_418)
                                _stmt_stack[-1].append(value_419)
                                value_420 = local_t2p_l22590_ece5736165_111
                                value_421 = value_420 + 1.0
                                value_422 = _Cell(value_421)
                                _stmt_stack[-1].append(value_422)
                                value_423 = local_t2p_l22594_ed7fbdaa4d_200
                                value_424 = _Cell(value_423)
                                _stmt_stack[-1].append(value_424)
                                value_425 = _Cell(False)
                                _stmt_stack[-1].append(value_425)
                                value_426 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_419, value_422, value_424, value_425)
                                value_427 = value_417 + value_426
                                local_t2p_l22597_dcfac2d992_274 = value_427
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_428 = local_t2p_l22592_7951eb6e8c_191
                                value_429 = value_428 == "file"
                                value_430 = value_429
                                if not value_429:
                                    value_431 = local_t2p_l22592_7951eb6e8c_191
                                    value_432 = value_431 == "ftp"
                                    value_430 = value_432
                                value_433 = value_430
                                if not value_430:
                                    value_434 = local_t2p_l22592_7951eb6e8c_191
                                    value_435 = value_434 == "ws"
                                    value_433 = value_435
                                value_436 = value_433
                                if not value_433:
                                    value_437 = local_t2p_l22592_7951eb6e8c_191
                                    value_438 = value_437 == "wss"
                                    value_436 = value_438
                                value_439 = value_436
                                if not value_436:
                                    value_440 = local_t2p_l22592_7951eb6e8c_191
                                    value_441 = value_440 == "filesystem"
                                    value_439 = value_441
                                value_442 = value_439
                                if not value_439:
                                    value_443 = local_t2p_l22592_7951eb6e8c_191
                                    value_444 = value_443 == "blob"
                                    value_442 = value_444
                                value_445 = value_442
                                if not value_442:
                                    value_446 = local_t2p_l22592_7951eb6e8c_191
                                    value_447 = value_446 == "data"
                                    value_445 = value_447
                                value_448 = value_445
                                if not value_445:
                                    value_449 = local_t2p_l22592_7951eb6e8c_191
                                    value_450 = value_449 == "javascript"
                                    value_448 = value_450
                                value_451 = value_448
                                if not value_448:
                                    value_452 = local_t2p_l22592_7951eb6e8c_191
                                    value_453 = value_452 == "about"
                                    value_451 = value_453
                                value_454 = value_451
                                if not value_451:
                                    value_455 = local_t2p_l22592_7951eb6e8c_191
                                    value_456 = value_455 == "chrome"
                                    value_454 = value_456
                                if value_454:
                                    _stmt_stack.append([])
                                    try:
                                        value_457 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                        raise _Return(value_457)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_458 = local_t2p_l22590_ece5736165_111
                                value_459 = value_458 + 2.0
                                value_460 = local_t2p_l22594_ed7fbdaa4d_200
                                value_461 = value_459 >= value_460
                                value_462 = value_461
                                if not value_461:
                                    value_463 = local_t2p_l22584_0d65469f3f_13.get()
                                    _stmt_stack[-1].append(value_463)
                                    if value_463 is None:
                                        raise PortableFault(1, None)
                                    value_464 = value_463.get()
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = local_t2p_l22590_ece5736165_111
                                    value_466 = value_465 + 1.0
                                    value_467 = value_466
                                    if math.isnan(value_467):
                                        value_467 = 0
                                    elif math.isinf(value_467):
                                        value_467 = ((1 << 64) - 1) if value_467 > 0 else 0
                                    else:
                                        value_467 = int(value_467)
                                    value_468 = int(value_467) & ((1 << 64) - 1)
                                    if value_468 < 0 or value_468 >= len(value_464.cells):
                                        raise PortableFault(1, None)
                                    value_469 = value_464.cells[value_468].get()
                                    value_470 = value_469 != 47.0
                                    value_462 = value_470
                                value_471 = value_462
                                if not value_462:
                                    value_472 = local_t2p_l22584_0d65469f3f_13.get()
                                    _stmt_stack[-1].append(value_472)
                                    if value_472 is None:
                                        raise PortableFault(1, None)
                                    value_473 = value_472.get()
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = local_t2p_l22590_ece5736165_111
                                    value_475 = value_474 + 2.0
                                    value_476 = value_475
                                    if math.isnan(value_476):
                                        value_476 = 0
                                    elif math.isinf(value_476):
                                        value_476 = ((1 << 64) - 1) if value_476 > 0 else 0
                                    else:
                                        value_476 = int(value_476)
                                    value_477 = int(value_476) & ((1 << 64) - 1)
                                    if value_477 < 0 or value_477 >= len(value_473.cells):
                                        raise PortableFault(1, None)
                                    value_478 = value_473.cells[value_477].get()
                                    value_479 = value_478 != 47.0
                                    value_471 = value_479
                                if value_471:
                                    _stmt_stack.append([])
                                    try:
                                        value_480 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                        raise _Return(value_480)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_481 = local_t2p_l22590_ece5736165_111
                                value_482 = value_481 + 3.0
                                local_t2p_l22604_50d8d8bf6a_482 = value_482
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_484 = local_t2p_l22604_50d8d8bf6a_482
                                        value_485 = local_t2p_l22594_ed7fbdaa4d_200
                                        value_486 = value_484 < value_485
                                        value_487 = value_486
                                        if value_486:
                                            value_488 = local_t2p_l22584_0d65469f3f_13.get()
                                            if value_488 is None:
                                                raise PortableFault(1, None)
                                            value_489 = value_488.get()
                                            value_490 = local_t2p_l22604_50d8d8bf6a_482
                                            value_491 = value_490
                                            if math.isnan(value_491):
                                                value_491 = 0
                                            elif math.isinf(value_491):
                                                value_491 = ((1 << 64) - 1) if value_491 > 0 else 0
                                            else:
                                                value_491 = int(value_491)
                                            value_492 = int(value_491) & ((1 << 64) - 1)
                                            if value_492 < 0 or value_492 >= len(value_489.cells):
                                                raise PortableFault(1, None)
                                            value_493 = value_489.cells[value_492].get()
                                            value_494 = value_493 != 47.0
                                            value_487 = value_494
                                        value_495 = value_487
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_495:
                                        break
                                    try:
                                        def value_496():
                                            nonlocal local_t2p_l22585_5c5c5248f0_14, local_t2p_l22586_a14da4827f_20, local_t2p_l22590_ece5736165_111, local_t2p_l22592_7951eb6e8c_191, local_t2p_l22593_a9c8b6f801_197, local_t2p_l22594_ed7fbdaa4d_200, local_t2p_l22595_0e1a2c420a_203, local_t2p_l22597_dcfac2d992_274, local_t2p_l22604_50d8d8bf6a_482
                                            try:
                                                value_497 = local_t2p_l22584_0d65469f3f_13.get()
                                                if value_497 is None:
                                                    raise PortableFault(1, None)
                                                value_498 = value_497.get()
                                                value_499 = local_t2p_l22604_50d8d8bf6a_482
                                                value_500 = value_499
                                                if math.isnan(value_500):
                                                    value_500 = 0
                                                elif math.isinf(value_500):
                                                    value_500 = ((1 << 64) - 1) if value_500 > 0 else 0
                                                else:
                                                    value_500 = int(value_500)
                                                value_501 = int(value_500) & ((1 << 64) - 1)
                                                if value_501 < 0 or value_501 >= len(value_498.cells):
                                                    raise PortableFault(1, None)
                                                value_502 = value_498.cells[value_501].get()
                                                local_t2p_l22605_0053327cad_502 = value_502
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_504 = local_t2p_l22605_0053327cad_502
                                                value_505 = value_504 >= 97.0
                                                value_506 = value_505
                                                if value_505:
                                                    value_507 = local_t2p_l22605_0053327cad_502
                                                    value_508 = value_507 <= 122.0
                                                    value_506 = value_508
                                                value_509 = value_506
                                                if not value_506:
                                                    value_510 = local_t2p_l22605_0053327cad_502
                                                    value_511 = _Cell(value_510)
                                                    _stmt_stack[-1].append(value_511)
                                                    value_512 = fn_t2p_rt_electron_shell_ts_digit_1245____b03ca5dc89(state, value_511)
                                                    value_509 = value_512
                                                value_513 = value_509
                                                if not value_509:
                                                    value_514 = local_t2p_l22605_0053327cad_502
                                                    value_515 = value_514 == 45.0
                                                    value_513 = value_515
                                                value_516 = value_513
                                                if not value_513:
                                                    value_517 = local_t2p_l22605_0053327cad_502
                                                    value_518 = value_517 == 46.0
                                                    value_516 = value_518
                                                value_519 = not (value_516)
                                                if value_519:
                                                    with _roots.heap.statement_context:
                                                        value_520 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                                        raise _Return(value_520)
                                                else:
                                                    pass
                                            try:
                                                value_521 = local_t2p_l22604_50d8d8bf6a_482
                                                value_522 = value_521 + 1.0
                                                local_t2p_l22604_50d8d8bf6a_482 = value_522
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_496()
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
                            _stmt_stack.append([])
                            try:
                                value_523 = local_t2p_l22604_50d8d8bf6a_482
                                value_524 = local_t2p_l22590_ece5736165_111
                                value_525 = value_524 + 3.0
                                value_526 = value_523 == value_525
                                value_527 = value_526
                                if not value_526:
                                    value_528 = local_t2p_l22604_50d8d8bf6a_482
                                    value_529 = local_t2p_l22594_ed7fbdaa4d_200
                                    value_530 = value_528 == value_529
                                    value_527 = value_530
                                if value_527:
                                    _stmt_stack.append([])
                                    try:
                                        value_531 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                        raise _Return(value_531)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_532 = local_t2p_l22584_0d65469f3f_13.get()
                                _stmt_stack[-1].append(value_532)
                                if value_532 is None:
                                    raise PortableFault(1, None)
                                value_533 = value_532.get()
                                _stmt_stack[-1].append(value_533)
                                value_534 = local_t2p_l22590_ece5736165_111
                                value_535 = value_534 + 3.0
                                value_536 = value_535
                                if math.isnan(value_536):
                                    value_536 = 0
                                elif math.isinf(value_536):
                                    value_536 = ((1 << 64) - 1) if value_536 > 0 else 0
                                else:
                                    value_536 = int(value_536)
                                value_537 = int(value_536) & ((1 << 64) - 1)
                                value_538 = local_t2p_l22604_50d8d8bf6a_482
                                value_539 = value_538
                                if math.isnan(value_539):
                                    value_539 = 0
                                elif math.isinf(value_539):
                                    value_539 = ((1 << 64) - 1) if value_539 > 0 else 0
                                else:
                                    value_539 = int(value_539)
                                value_540 = int(value_539) & ((1 << 64) - 1)
                                if value_537 < 0 or value_540 < value_537 or value_540 > len(value_533.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_541 = _roots.keep(bytearray())
                                for value_542 in range(value_537, value_540):
                                    value_543 = _roots.keep(value_533.cells[value_542].get())
                                    if not (0 <= value_543 <= 65535) or int(value_543) != value_543:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_544 = int(value_543)
                                    value_541.append(value_544 & 255)
                                    value_541.append(value_544 >> 8)
                                try:
                                    value_545 = value_541.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                local_t2p_l22606_88a0361d5a_545 = value_545
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_547 = local_t2p_l22606_88a0361d5a_545
                                value_548 = "http://" + value_547
                                value_549 = _Cell(value_548)
                                _stmt_stack[-1].append(value_549)
                                value_550 = unit_124f83b4607b.fn_t2p_rt_electron_url_authority_ts_jsMainA_08ac763fb3(state, value_549)
                                _stmt_stack[-1].append(value_550)
                                if value_550 is None:
                                    raise PortableFault(1, None)
                                value_551 = value_550.get()
                                _stmt_stack[-1].append(value_551)
                                value_552 = (value_551._fields[1].get() if value_551._addressed & (1 << 1) else value_551._fields[1])
                                value_553 = local_t2p_l22606_88a0361d5a_545
                                value_554 = value_552 != value_553
                                if value_554:
                                    _stmt_stack.append([])
                                    try:
                                        value_555 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                        raise _Return(value_555)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_556 = local_t2p_l22584_0d65469f3f_13.get()
                                _stmt_stack[-1].append(value_556)
                                if value_556 is None:
                                    raise PortableFault(1, None)
                                value_557 = value_556.get()
                                _stmt_stack[-1].append(value_557)
                                value_558 = local_t2p_l22604_50d8d8bf6a_482
                                value_559 = value_558
                                if math.isnan(value_559):
                                    value_559 = 0
                                elif math.isinf(value_559):
                                    value_559 = ((1 << 64) - 1) if value_559 > 0 else 0
                                else:
                                    value_559 = int(value_559)
                                value_560 = int(value_559) & ((1 << 64) - 1)
                                value_561 = local_t2p_l22594_ed7fbdaa4d_200
                                value_562 = value_561
                                if math.isnan(value_562):
                                    value_562 = 0
                                elif math.isinf(value_562):
                                    value_562 = ((1 << 64) - 1) if value_562 > 0 else 0
                                else:
                                    value_562 = int(value_562)
                                value_563 = int(value_562) & ((1 << 64) - 1)
                                if value_560 < 0 or value_563 < value_560 or value_563 > len(value_557.cells):
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_564 = _roots.keep(bytearray())
                                for value_565 in range(value_560, value_563):
                                    value_566 = _roots.keep(value_557.cells[value_565].get())
                                    if not (0 <= value_566 <= 65535) or int(value_566) != value_566:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_567 = int(value_566)
                                    value_564.append(value_567 & 255)
                                    value_564.append(value_567 >> 8)
                                try:
                                    value_568 = value_564.decode('utf-16-le')
                                except UnicodeDecodeError:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                local_t2p_l22607_68207c64c5_568 = value_568
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_570 = local_t2p_l22584_0d65469f3f_13.get()
                                _stmt_stack[-1].append(value_570)
                                value_571 = _Cell(value_570)
                                _stmt_stack[-1].append(value_571)
                                value_572 = local_t2p_l22604_50d8d8bf6a_482
                                value_573 = _Cell(value_572)
                                _stmt_stack[-1].append(value_573)
                                value_574 = local_t2p_l22594_ed7fbdaa4d_200
                                value_575 = _Cell(value_574)
                                _stmt_stack[-1].append(value_575)
                                value_576 = fn_t2p_rt_electron_shell_ts_webPath_2868____60a6d36efd(state, value_571, value_573, value_575)
                                value_577 = local_t2p_l22607_68207c64c5_568
                                value_578 = value_576 != value_577
                                if value_578:
                                    _stmt_stack.append([])
                                    try:
                                        value_579 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                        raise _Return(value_579)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                    value_580 = local_t2p_l22594_ed7fbdaa4d_200
                                    local_t2p_l22608_1a2c32c21e_580 = value_580
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_582 = local_t2p_l22608_1a2c32c21e_580
                                            value_583 = local_t2p_l22595_0e1a2c420a_203
                                            value_584 = value_582 < value_583
                                            value_585 = value_584
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_585:
                                            break
                                        try:
                                            def value_586():
                                                nonlocal local_t2p_l22585_5c5c5248f0_14, local_t2p_l22586_a14da4827f_20, local_t2p_l22590_ece5736165_111, local_t2p_l22592_7951eb6e8c_191, local_t2p_l22593_a9c8b6f801_197, local_t2p_l22594_ed7fbdaa4d_200, local_t2p_l22595_0e1a2c420a_203, local_t2p_l22597_dcfac2d992_274, local_t2p_l22604_50d8d8bf6a_482, local_t2p_l22606_88a0361d5a_545, local_t2p_l22607_68207c64c5_568, local_t2p_l22608_1a2c32c21e_580
                                                with _roots.heap.statement_context:
                                                    value_587 = local_t2p_l22584_0d65469f3f_13.get()
                                                    _stmt_stack[-1].append(value_587)
                                                    if value_587 is None:
                                                        raise PortableFault(1, None)
                                                    value_588 = value_587.get()
                                                    _stmt_stack[-1].append(value_588)
                                                    value_589 = local_t2p_l22608_1a2c32c21e_580
                                                    value_590 = value_589
                                                    if math.isnan(value_590):
                                                        value_590 = 0
                                                    elif math.isinf(value_590):
                                                        value_590 = ((1 << 64) - 1) if value_590 > 0 else 0
                                                    else:
                                                        value_590 = int(value_590)
                                                    value_591 = int(value_590) & ((1 << 64) - 1)
                                                    if value_591 < 0 or value_591 >= len(value_588.cells):
                                                        raise PortableFault(1, None)
                                                    value_592 = value_588.cells[value_591].get()
                                                    value_593 = value_592 == 39.0
                                                    if value_593:
                                                        with _roots.heap.statement_context:
                                                            value_594 = fn_t2p_rt_electron_shell_ts_unsupportedUrl__0de7ceee67(state)
                                                            raise _Return(value_594)
                                                    else:
                                                        pass
                                            value_586()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_595():
                                                nonlocal local_t2p_l22585_5c5c5248f0_14, local_t2p_l22586_a14da4827f_20, local_t2p_l22590_ece5736165_111, local_t2p_l22592_7951eb6e8c_191, local_t2p_l22593_a9c8b6f801_197, local_t2p_l22594_ed7fbdaa4d_200, local_t2p_l22595_0e1a2c420a_203, local_t2p_l22597_dcfac2d992_274, local_t2p_l22604_50d8d8bf6a_482, local_t2p_l22606_88a0361d5a_545, local_t2p_l22607_68207c64c5_568, local_t2p_l22608_1a2c32c21e_580
                                                try:
                                                    value_596 = local_t2p_l22608_1a2c32c21e_580
                                                    value_597 = value_596 + 1.0
                                                    local_t2p_l22608_1a2c32c21e_580 = value_597
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_595()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                value_598 = local_t2p_l22597_dcfac2d992_274
                                value_599 = local_t2p_l22606_88a0361d5a_545
                                value_600 = "//" + value_599
                                value_601 = local_t2p_l22607_68207c64c5_568
                                value_602 = value_600 + value_601
                                value_603 = value_598 + value_602
                                local_t2p_l22597_dcfac2d992_274 = value_603
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_604 = local_t2p_l22594_ed7fbdaa4d_200
                value_605 = local_t2p_l22595_0e1a2c420a_203
                value_606 = value_604 < value_605
                if value_606:
                    _stmt_stack.append([])
                    try:
                        value_607 = local_t2p_l22597_dcfac2d992_274
                        value_608 = local_t2p_l22584_0d65469f3f_13.get()
                        _stmt_stack[-1].append(value_608)
                        value_609 = _Cell(value_608)
                        _stmt_stack[-1].append(value_609)
                        value_610 = local_t2p_l22594_ed7fbdaa4d_200
                        value_611 = value_610 + 1.0
                        value_612 = _Cell(value_611)
                        _stmt_stack[-1].append(value_612)
                        value_613 = local_t2p_l22595_0e1a2c420a_203
                        value_614 = _Cell(value_613)
                        _stmt_stack[-1].append(value_614)
                        value_615 = local_t2p_l22593_a9c8b6f801_197
                        value_616 = _Cell(value_615)
                        _stmt_stack[-1].append(value_616)
                        value_617 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_609, value_612, value_614, value_616)
                        value_618 = "?" + value_617
                        value_619 = value_607 + value_618
                        local_t2p_l22597_dcfac2d992_274 = value_619
                    except (_Return, _Thrown) as _stmt_error:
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
                value_620 = local_t2p_l22595_0e1a2c420a_203
                value_621 = local_t2p_l22584_0d65469f3f_13.get()
                _stmt_stack[-1].append(value_621)
                if value_621 is None:
                    raise PortableFault(1, None)
                value_622 = value_621.get()
                _stmt_stack[-1].append(value_622)
                value_623 = len(value_622.cells)
                value_624 = int(value_623) & ((1 << 64) - 1)
                value_625 = float(value_624)
                value_626 = value_620 < value_625
                if value_626:
                    _stmt_stack.append([])
                    try:
                        value_627 = local_t2p_l22597_dcfac2d992_274
                        value_628 = local_t2p_l22584_0d65469f3f_13.get()
                        _stmt_stack[-1].append(value_628)
                        value_629 = _Cell(value_628)
                        _stmt_stack[-1].append(value_629)
                        value_630 = local_t2p_l22595_0e1a2c420a_203
                        value_631 = value_630 + 1.0
                        value_632 = _Cell(value_631)
                        _stmt_stack[-1].append(value_632)
                        value_633 = local_t2p_l22584_0d65469f3f_13.get()
                        _stmt_stack[-1].append(value_633)
                        if value_633 is None:
                            raise PortableFault(1, None)
                        value_634 = value_633.get()
                        _stmt_stack[-1].append(value_634)
                        value_635 = len(value_634.cells)
                        value_636 = int(value_635) & ((1 << 64) - 1)
                        value_637 = float(value_636)
                        value_638 = _Cell(value_637)
                        _stmt_stack[-1].append(value_638)
                        value_639 = _Cell(False)
                        _stmt_stack[-1].append(value_639)
                        value_640 = fn_t2p_rt_electron_shell_ts_escaped_1843____af9f837286(state, value_629, value_632, value_638, value_639)
                        value_641 = "#" + value_640
                        value_642 = value_627 + value_641
                        local_t2p_l22597_dcfac2d992_274 = value_642
                    except (_Return, _Thrown) as _stmt_error:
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
                value_643 = local_t2p_l22597_dcfac2d992_274
                raise _Return(value_643)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4 = False
def fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4(state, local_t2p_l22609_eadf4dcca2_0) -> str:
    "Generated function: fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4"
    global _linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4, unit_6ec0dbd18efc, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4 = True
    with state._heap.frame(state, (local_t2p_l22609_eadf4dcca2_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22609_eadf4dcca2_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_4, value_5)
                local_t2p_l22610_5ecdb5db38_6 = value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_8 = local_t2p_l22610_5ecdb5db38_6
                        value_9 = value_8.encode('utf-16-le')
                        def value_10(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_11 = value_10(value_9)
                        local_t2p_l22611_5b05e3dec4_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l22611_5b05e3dec4_11)
                    value_14 = value_13
                local_t2p_l22612_5bd9fb3eb7_14 = value_14
                _roots.scopes[-1].append(local_t2p_l22612_5bd9fb3eb7_14)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l22613_9041fc0591_15 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_17 = local_t2p_l22612_5bd9fb3eb7_14
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                local_t2p_l22614_e3d207ae77_21 = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l22615_b250695bd2_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_24 = local_t2p_l22615_b250695bd2_22
                            value_25 = local_t2p_l22612_5bd9fb3eb7_14
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = len(value_26.cells)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            value_29 = float(value_28)
                            value_30 = value_24 < value_29
                            value_31 = value_30
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_31:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l22612_5bd9fb3eb7_14
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l22615_b250695bd2_22
                                value_35 = value_34
                                if math.isnan(value_35):
                                    value_35 = 0
                                elif math.isinf(value_35):
                                    value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                else:
                                    value_35 = int(value_35)
                                value_36 = int(value_35) & ((1 << 64) - 1)
                                if value_36 < 0 or value_36 >= len(value_33.cells):
                                    raise PortableFault(1, None)
                                value_37 = value_33.cells[value_36].get()
                                value_38 = value_37 < 32.0
                                if value_38:
                                    try:
                                        local_t2p_l22613_9041fc0591_15 = False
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
                                value_39 = local_t2p_l22612_5bd9fb3eb7_14
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l22615_b250695bd2_22
                                value_42 = value_41
                                if math.isnan(value_42):
                                    value_42 = 0
                                elif math.isinf(value_42):
                                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                                else:
                                    value_42 = int(value_42)
                                value_43 = int(value_42) & ((1 << 64) - 1)
                                if value_43 < 0 or value_43 >= len(value_40.cells):
                                    raise PortableFault(1, None)
                                value_44 = value_40.cells[value_43].get()
                                value_45 = value_44 == 0.0
                                if value_45:
                                    try:
                                        value_46 = local_t2p_l22615_b250695bd2_22
                                        local_t2p_l22614_e3d207ae77_21 = value_46
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        raise _Break()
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
                                value_47 = local_t2p_l22615_b250695bd2_22
                                value_48 = value_47 + 1.0
                                local_t2p_l22615_b250695bd2_22 = value_48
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
                value_49 = local_t2p_l22613_9041fc0591_15
                value_50 = not (value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l22612_5bd9fb3eb7_14
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = 0.0
                        if math.isnan(value_53):
                            value_53 = 0
                        elif math.isinf(value_53):
                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                        else:
                            value_53 = int(value_53)
                        value_54 = int(value_53) & ((1 << 64) - 1)
                        value_55 = local_t2p_l22614_e3d207ae77_21
                        value_56 = value_55
                        if math.isnan(value_56):
                            value_56 = 0
                        elif math.isinf(value_56):
                            value_56 = ((1 << 64) - 1) if value_56 > 0 else 0
                        else:
                            value_56 = int(value_56)
                        value_57 = int(value_56) & ((1 << 64) - 1)
                        if value_54 < 0 or value_57 < value_54 or value_57 > len(value_52.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_58 = _roots.keep(bytearray())
                        for value_59 in range(value_54, value_57):
                            value_60 = _roots.keep(value_52.cells[value_59].get())
                            if not (0 <= value_60 <= 65535) or int(value_60) != value_60:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_61 = int(value_60)
                            value_58.append(value_61 & 255)
                            value_58.append(value_61 >> 8)
                        try:
                            value_62 = value_58.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_63 = "Error processing argument at index 0, conversion failure from " + value_62
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_64)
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
                value_66 = local_t2p_l22610_5ecdb5db38_6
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

_linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e = False
def fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e(state, local_t2p_l22616_30c9723f0a_0, local_t2p_l22617_2ab4c6ce3f_1):
    "Generated function: fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e"
    global _linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e, unit_276a81d31fb4, unit_51fda80c043a, unit_6ec0dbd18efc, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e = True
    with state._heap.frame(state, (local_t2p_l22616_30c9723f0a_0, local_t2p_l22617_2ab4c6ce3f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22617_2ab4c6ce3f_1.get()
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
                local_t2p_l22618_84d9e85a00_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l22618_84d9e85a00_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_electron_shell_ts_canonicalUrl_35_0c423faeec(state, value_12)
                local_t2p_l22619_1efeb57857_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l22616_30c9723f0a_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                local_t2p_l22620_4346617d17_17 = value_17
                _roots.scopes[-1].append(local_t2p_l22620_4346617d17_17)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseCapability_13_96d7833b7b(state)
                _stmt_stack[-1].append(value_19)
                local_t2p_l22621_6e31034787_19 = value_19
                _roots.scopes[-1].append(local_t2p_l22621_6e31034787_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l22617_2ab4c6ce3f_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l22622_77ed9cb94b_24 = _roots.bind(_Cell(value_24))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l22623_be1d888e42_25 = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l22624_98c778d3d5_26 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_28)
                local_t2p_l22625_f35f87c05d_28 = _roots.bind(_Cell(value_28))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l22622_77ed9cb94b_24.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                value_32 = value_31 == 7
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l22622_77ed9cb94b_24.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("activate")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsHasProperty_116014____000246410b(state, value_37, value_38)
                                    if value_39:
                                        def value_40():
                                            nonlocal local_t2p_l22618_84d9e85a00_9, local_t2p_l22619_1efeb57857_13, local_t2p_l22623_be1d888e42_25, local_t2p_l22624_98c778d3d5_26
                                            with _roots.heap.statement_context:
                                                value_41 = local_t2p_l22622_77ed9cb94b_24.get()
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _storage._copy_722c8d56560652(value_41, False)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = _Cell(value_42)
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = _Cell("activate")
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46)
                                                local_t2p_l22623_be1d888e42_25 = value_47
                                        value_40()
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
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l22626_6fa001ba8b_47 = _roots.bind(_Cell(value_34.value))
                                else:
                                    raise
                        except BaseException as value_34:
                            value_33 = value_34
                        if not isinstance(value_33, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_33):
                                    pass
                            except BaseException as value_34:
                                value_33 = value_34
                        if value_33 is not None:
                            raise value_33
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l22622_77ed9cb94b_24.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("workingDirectory")
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, value_54)
                                    _stmt_stack[-1].append(value_55)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_50:
                                if value_50.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l22627_da136a022c_55 = _roots.bind(_Cell(value_50.value))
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l22622_77ed9cb94b_24.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _storage._copy_722c8d56560652(value_59, False)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("logUsage")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, value_62)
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
                            except _Thrown as value_58:
                                if value_58.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l22628_42a599f4e8_63 = _roots.bind(_Cell(value_58.value))
                                        try:
                                            local_t2p_l22624_98c778d3d5_26 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_65 = local_t2p_l22628_42a599f4e8_63.get()
                                            value_66 = _storage._copy_722c8d56560652(value_65, False)
                                            local_t2p_l22625_f35f87c05d_28.value = _storage._store_722c8d56560652(local_t2p_l22625_f35f87c05d_28.value, value_66)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_58:
                            value_57 = value_58
                        if not isinstance(value_57, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_57):
                                    pass
                            except BaseException as value_58:
                                value_57 = value_58
                        if value_57 is not None:
                            raise value_57
                    except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l22620_4346617d17_17
                if value_67 is None:
                    raise PortableFault(1, None)
                value_68 = value_67.get()
                _stmt_stack[-1].append(value_68)
                value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                value_70 = not (value_69)
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_71 = _Cell("t2p: Electron shell owner retired")
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        raise _Return(value_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l22629_3f0b7ad5a4_72 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l22620_4346617d17_17
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l22621_6e31034787_19
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _roots.keep(local_t2p_l22629_3f0b7ad5a4_72)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                def value_80(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_81 = capture0.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture1.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture2.get()
                        value_86 = _Cell(value_85)
                        return value_80(value_82, value_84, value_86)
                    return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af), (state, capture0, capture1, capture2,))
                value_87 = _roots.keep(value_80(value_75, value_77, value_79))
                local_t2p_l22630_638fdecb5f_87 = value_87
                _roots.scopes[-1].append(local_t2p_l22630_638fdecb5f_87)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l22619_1efeb57857_13
                value_90 = value_89 == ""
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l22630_638fdecb5f_87
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.invoke("Invalid URL")
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l22616_30c9723f0a_0.get()
                        _stmt_stack[-1].append(value_93)
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _stmt_stack[-1].append(value_94)
                        value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                        _stmt_stack[-1].append(value_95)
                        if value_95 is None:
                            raise PortableFault(1, None)
                        value_96 = value_95.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = (value_96._fields[1].get() if value_96._addressed & (1 << 1) else value_96._fields[1])
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l22619_1efeb57857_13
                        value_99 = local_t2p_l22623_be1d888e42_25
                        value_100 = local_t2p_l22630_638fdecb5f_87
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_101 = value_97.invoke(value_98, value_99, value_100)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l22624_98c778d3d5_26
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l22625_f35f87c05d_28.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _storage._copy_722c8d56560652(value_103, False)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsThrow_114905____9407e54ea4(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        raise _Return(value_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l22621_6e31034787_19
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _stmt_stack[-1].append(value_108)
                value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                _stmt_stack[-1].append(value_109)
                value_110 = _storage._copy_722c8d56560652(value_109, False)
                _stmt_stack[-1].append(value_110)
                raise _Return(value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff = False
def fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff(state):
    "Generated function: fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff"
    global _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff, unit_232313f05355, unit_7b3fe7ddb961, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_797dd606ff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                _stmt_stack[-1].append(value_1)
                local_t2p_l22631_028eea8b77_1 = value_1
                _roots.scopes[-1].append(local_t2p_l22631_028eea8b77_1)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_3 = local_t2p_l22631_028eea8b77_1
                        value_4 = _storage._copy_722c8d56560652(value_3, False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012(state)
                        _stmt_stack[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_electron_shell_ts_ShellLease_752__5a819c25bc(True)
                                local_t2p_l22632_3377e74c1c_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_8 = _roots.keep(local_t2p_l22632_3377e74c1c_6)
                            value_9 = value_8
                        value_10 = _roots.keep(Type_t2p_rt_electron_shell_ts_JsElectronShell_41080c8b77(value_4, value_5, True, value_9))
                        local_t2p_l22633_9620999ce5_10 = _roots.bind(_Cell(value_10))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l22633_9620999ce5_10)
                    value_13 = value_12
                local_t2p_l22634_512aaa85fc_13 = value_13
                _roots.scopes[-1].append(local_t2p_l22634_512aaa85fc_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = [_Cell(item) for item in ("showItemInFolder", "openPath", "openExternal", "trashItem", "beep",)]
                        value_16 = _Vector(value_15, 5)
                        local_t2p_l22635_627d4a8126_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l22635_627d4a8126_16)
                    value_19 = value_18
                local_t2p_l22636_de5e2f8c11_19 = value_19
                _roots.scopes[-1].append(local_t2p_l22636_de5e2f8c11_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l22637_44efd0cf18_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_22 = local_t2p_l22637_44efd0cf18_20
                            value_23 = local_t2p_l22636_de5e2f8c11_19
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            try:
                                value_30 = local_t2p_l22636_de5e2f8c11_19
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                value_32 = local_t2p_l22637_44efd0cf18_20
                                value_33 = value_32
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                local_t2p_l22638_5358503308_35 = value_35
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l22631_028eea8b77_1
                                value_38 = _storage._copy_722c8d56560652(value_37, False)
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l22638_5358503308_35
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell("")
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(0.0)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("function () { [native code] }")
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(True)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(True)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l22634_512aaa85fc_13
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l22638_5358503308_35
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                def value_51(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_52 = capture0.get()
                                        value_53 = _Cell(value_52)
                                        value_54 = capture1.get()
                                        value_55 = _Cell(value_54)
                                        return value_51(value_53, value_55)
                                    return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac), (state, capture0, capture1,))
                                value_56 = _roots.keep(value_51(value_48, value_50))
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_42, value_43, value_44, value_45, value_46, value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_39, value_41, value_59)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_61 = local_t2p_l22637_44efd0cf18_20
                                value_62 = value_61 + 1.0
                                local_t2p_l22637_44efd0cf18_20 = value_62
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
                value_63 = local_t2p_l22634_512aaa85fc_13
                _roots.operands[0].append(value_63)
                return value_63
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

_linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48 = False
def fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48(state, local_t2p_l22639_e398000679_0, local_t2p_l22640_50fb737b61_1) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48"
    global _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_jsElectronShell_5fb28c1b48 = True
    with state._heap.frame(state, (local_t2p_l22639_e398000679_0, local_t2p_l22640_50fb737b61_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l22639_e398000679_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                value_6 = not (value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("t2p: cannot bind a retired Electron shell")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_7)
                        _stmt_stack[-1].append(value_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
            try:
                value_9 = local_t2p_l22639_e398000679_0.get()
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                local_t2p_l22641_576143c494_11 = value_11
                _roots.scopes[-1].append(local_t2p_l22641_576143c494_11)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l22639_e398000679_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_14 = value_18
                except PortableFault as value_19:
                    value_13 = value_19
                    value_14 = None
                if value_13 is not None:
                    raise value_13
                value_14._cell(0).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = None
                try:
                    value_22 = local_t2p_l22639_e398000679_0.get()
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                value_25 = local_t2p_l22640_50fb737b61_1.get()
                if value_20 is not None:
                    raise value_20
                value_21._cell(1).value = value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = None
                try:
                    value_28 = local_t2p_l22639_e398000679_0.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_27 = value_29
                except PortableFault as value_30:
                    value_26 = value_30
                    value_27 = None
                with _roots.heap.scope_context:
                    try:
                        value_31 = Type_t2p_rt_electron_shell_ts_ShellLease_752__5a819c25bc(True)
                        local_t2p_l22642_35436a2c2c_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l22642_35436a2c2c_31)
                    value_34 = value_33
                if value_26 is not None:
                    raise value_26
                value_27._cell(3).value = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l22641_576143c494_11
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                _stmt_stack[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.invoke()
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_shell_ts_jsElectronShell_eb294747f4(state, local_t2p_l22643_773dcae3cd_0):
    "Generated function: fn_t2p_rt_electron_shell_ts_jsElectronShell_eb294747f4"
    with state._heap.frame(state, (local_t2p_l22643_773dcae3cd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22643_773dcae3cd_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b), (state, ))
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
                    value_10 = local_t2p_l22643_773dcae3cd_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(2).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = None
                try:
                    value_15 = local_t2p_l22643_773dcae3cd_0.get()
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_14 = value_18
                except PortableFault as value_19:
                    value_13 = value_19
                    value_14 = None
                if value_13 is not None:
                    raise value_13
                value_14._cell(0).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_20 = local_t2p_l22643_773dcae3cd_0.get()
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                local_t2p_l22644_e050650768_22 = value_22
                _roots.scopes[-1].append(local_t2p_l22644_e050650768_22)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = None
                try:
                    value_26 = local_t2p_l22643_773dcae3cd_0.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_25 = value_27
                except PortableFault as value_28:
                    value_24 = value_28
                    value_25 = None
                value_29 = fn_t2p_rt_electron_shell_ts_absent_884____856b4b0012(state)
                _stmt_stack[-1].append(value_29)
                if value_24 is not None:
                    raise value_24
                value_25._cell(1).value = value_29
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l22644_e050650768_22
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a(state, capture0)
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        return value_32(value_34)
                    return _Function(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a, invoke, clone, state._function_code(fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a), (state, capture0,))
                value_35 = _roots.keep(value_32(value_31))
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

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b(state, local_t2p_l22645_e0388e2d4d_0) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b"
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_f0c1a1498b = True
    with state._heap.frame(state, (local_t2p_l22645_e0388e2d4d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _Cell("t2p: shell.showItemInFolder requires its desktop reveal provider")
                _stmt_stack[-1].append(value_2)
                value_3 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514 = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514(state, local_t2p_l22646_fb21f4dde0_0, local_t2p_l22647_f55ffd948a_1, local_t2p_l22648_8dd09c7a70_2) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514"
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_63b747b514 = True
    with state._heap.frame(state, (local_t2p_l22646_fb21f4dde0_0, local_t2p_l22647_f55ffd948a_1, local_t2p_l22648_8dd09c7a70_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("t2p: shell.openExternal requires its desktop URL provider")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_4)
                _stmt_stack[-1].append(value_5)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82(state) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_4a98f36a82"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af(state, local_t2p_l22649_c67646edf1_0, local_t2p_l22650_79fbde613b_1, local_t2p_l22651_82877ebecd_2, local_t2p_l22652_3d3d5f7836_3) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af"
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af, unit_4d89f1d7a209, unit_8bbb157562b1, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_8_dd87c8f1af = True
    with state._heap.frame(state, (local_t2p_l22649_c67646edf1_0, local_t2p_l22650_79fbde613b_1, local_t2p_l22651_82877ebecd_2, local_t2p_l22652_3d3d5f7836_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22649_c67646edf1_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                value_8 = not (value_7)
                value_9 = value_8
                if not value_8:
                    value_10 = local_t2p_l22651_82877ebecd_2.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                if value_9:
                    try:
                        return None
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
                value_12 = local_t2p_l22651_82877ebecd_2.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_12.value = True
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l22652_3d3d5f7836_3.get()
                value_14 = value_13 == ""
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l22650_79fbde613b_1.get()
                        _stmt_stack[-1].append(value_15)
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                        _stmt_stack[-1].append(value_17)
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _roots.keep(_Vector([value_23], 1))
                                local_t2p_l22653_0c00a3d5fd_24 = _roots.bind(_Cell(value_24))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l22653_0c00a3d5fd_24)
                            value_27 = value_26
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_19, value_21, value_28)
                        _stmt_stack[-1].append(value_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l22650_79fbde613b_1.get()
                        _stmt_stack[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l22652_3d3d5f7836_3.get()
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorNew_115037____9e954d1948(state, value_38, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _roots.keep(_Vector([value_42], 1))
                                local_t2p_l22654_63ae1b273f_43 = _roots.bind(_Cell(value_43))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = _roots.keep(local_t2p_l22654_63ae1b273f_43)
                            value_46 = value_45
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_34, value_36, value_47)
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac = False
def fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac(state, local_t2p_l22655_cfa95f027f_0, local_t2p_l22656_5d156591c9_1, local_t2p_l22657_b7bdb7a4f1_2, local_t2p_l22658_1c9ab5fe09_3, local_t2p_l22659_6e41dc4e26_4, local_t2p_l22660_718ac7a2e4_5):
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac"
    global _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_bd2d71c4ac = True
    with state._heap.frame(state, (local_t2p_l22655_cfa95f027f_0, local_t2p_l22656_5d156591c9_1, local_t2p_l22657_b7bdb7a4f1_2, local_t2p_l22658_1c9ab5fe09_3, local_t2p_l22659_6e41dc4e26_4, local_t2p_l22660_718ac7a2e4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l22656_5d156591c9_1.get()
                value_8 = value_7 == "openExternal"
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l22655_cfa95f027f_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l22660_718ac7a2e4_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = fn_t2p_rt_electron_shell_ts_openExternal_72_d94f662a7e(state, value_10, value_12)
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
                value_14 = local_t2p_l22656_5d156591c9_1.get()
                value_15 = value_14 == "showItemInFolder"
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l22660_718ac7a2e4_5.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(0.0)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = fn_t2p_rt_electron_shell_ts_filePath_6869___e7237657f4(state, value_20)
                        local_t2p_l22661_a75c7108c0_21 = value_21
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l22655_cfa95f027f_0.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                        value_26 = not (value_25)
                        if value_26:
                            _stmt_stack.append([])
                            try:
                                value_27 = _Cell("t2p: Electron shell owner retired")
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_27)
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
                        value_29 = local_t2p_l22655_cfa95f027f_0.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                        _stmt_stack[-1].append(value_31)
                        if value_31 is None:
                            raise PortableFault(1, None)
                        value_32 = value_31.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l22661_a75c7108c0_21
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
                        _roots.operands[0].append(value_36)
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
                value_37 = local_t2p_l22656_5d156591c9_1.get()
                value_38 = "t2p: shell." + value_37
                value_39 = value_38 + " requires its native operation"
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

def fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b(state) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_9_c2823cc27b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a(state, local_t2p_l22662_d391ca20f9_0) -> None:
    "Generated function: fn_t2p_rt_electron_shell_ts_t2p_static_fn_1_a8bd903a1a"
    with state._heap.frame(state, (local_t2p_l22662_d391ca20f9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l22662_d391ca20f9_0.get()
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
