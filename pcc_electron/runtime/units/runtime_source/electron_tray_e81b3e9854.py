# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_tray_ts_JsTrayHost_1070__813d8d73bf(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637343732363137393566373437335f73346137333534373236313739343836663733373435663331333033373330"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_ready_b24d6d3373(self):
        return self._cell(0)

    @property
    def _slot_create_fa8847b0c3(self):
        return self._cell(1)

    @property
    def _slot_invoke_e77f5b9f69(self):
        return self._cell(2)

    @property
    def _slot_destroy_6f61ec5c7a(self):
        return self._cell(3)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(4)

class Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637343732363137393566373437335f73346137333534373236313739353336633666373435663331333233333339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_handle_c2a116aa91(self):
        return self._cell(1)

    @property
    def _slot_destroyed_9cff331d66(self):
        return self._cell(2)

    @property
    def _slot_menu_398991009d(self):
        return self._cell(3)

class Type_t2p_rt_electron_tray_ts_JsElectronTray_1_8f2cac13c2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636353663363536333734373236663665356637343732363137393566373437335f733461373334353663363536333734373236663665353437323631373935663331333333323339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_prototype_b34563e2eb(self):
        return self._cell(1)

    @property
    def _slot_images_21b2eed1e3(self):
        return self._cell(2)

    @property
    def _slot_menus_9045d6f05c(self):
        return self._cell(3)

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(4)

    @property
    def _slot_brands_388c1058bd(self):
        return self._cell(5)

    @property
    def _slot_host_4740ae6347(self):
        return self._cell(6)

    @property
    def _slot_world_486ea46224(self):
        return self._cell(7)

    @property
    def _slot_live_247610f4de(self):
        return self._cell(8)

_linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7 = False
def fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state):
    "Generated function: fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7"
    global _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron Tray requires its native status-item host")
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

def fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56(state):
    "Generated function: fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56"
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
                                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d(state)
                            def clone():
                                return value_1()
                            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d), (state, ))
                        value_2 = _roots.keep(value_1())
                        def value_3():
                            def invoke():
                                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2(state)
                            def clone():
                                return value_3()
                            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2), (state, ))
                        value_4 = _roots.keep(value_3())
                        def value_5():
                            def invoke(argument0, argument1, argument2):
                                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2))
                            def clone():
                                return value_5()
                            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb), (state, ))
                        value_6 = _roots.keep(value_5())
                        def value_7():
                            def invoke(argument0):
                                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91), (state, ))
                        value_8 = _roots.keep(value_7())
                        def value_9():
                            def invoke():
                                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092(state)
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsTrayHost_1070__813d8d73bf(value_2, value_4, value_6, value_8, value_10))
                        local_t2p_l24618_caf61873e2_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l24618_caf61873e2_11)
                    value_14 = value_13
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

_linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7 = False
def fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, local_t2p_l24619_4f08a98a0b_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7"
    global _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7 = True
    with state._heap.frame(state, (local_t2p_l24619_4f08a98a0b_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24619_4f08a98a0b_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[8].get() if value_3._addressed & (1 << 8) else value_3._fields[8])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Electron Tray owner has retired")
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

_linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786 = False
def fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, local_t2p_l24620_76665f5dc1_0):
    "Generated function: fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786"
    global _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786, unit_4d89f1d7a209, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786 = True
    with state._heap.frame(state, (local_t2p_l24620_76665f5dc1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsErrorClass_110514____b571b2d3f8(state)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l24620_76665f5dc1_0.get()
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

_linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47 = False
def fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47(state, local_t2p_l24621_19cd13a182_0, local_t2p_l24622_942d6bc5a5_1):
    "Generated function: fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47"
    global _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47 = True
    with state._heap.frame(state, (local_t2p_l24621_19cd13a182_0, local_t2p_l24622_942d6bc5a5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24621_19cd13a182_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24622_942d6bc5a5_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._read_tag_722c8d56560652(value_6, _roots.operands[-1])
                value_8 = value_7 == 7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l24621_19cd13a182_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l24622_942d6bc5a5_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_15 = id(value_14) in value_12.entries
                    value_9 = value_15
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l24621_19cd13a182_0.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l24622_942d6bc5a5_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 7:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_21, value_22, True, value_23))
                                local_t2p_l24623_1850075abb_24 = _roots.bind(_Cell(value_24))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l24623_1850075abb_24)
                            value_27 = value_26
                        if not isinstance(value_18, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_18.check(state._heap, value_20, 1, "t2p: invalid weak-table handle")
                        value_28 = _roots.keep(value_18.entries.get(id(value_20)))
                        if value_28 is None:
                            value_29 = value_27
                        else:
                            value_29 = value_28[1]
                        value_30 = _roots.keep(value_29)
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
                value_31 = _Cell("Illegal invocation: Function must be called on an object of type Tray")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_31)
                _stmt_stack[-1].append(value_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_33, value_34, True, value_35))
                        local_t2p_l24624_70b3e2c954_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l24624_70b3e2c954_36)
                    value_39 = value_38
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

_linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987 = False
def fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987(state, local_t2p_l24625_2f9f85af20_0, local_t2p_l24626_2dff46597a_1, local_t2p_l24627_d11262c82d_2, local_t2p_l24628_70fa5ce0f8_3):
    "Generated function: fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987"
    global _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987, unit_6ec0dbd18efc, unit_8a4da01f0481, unit_94fcf8ebe408, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987 = True
    with state._heap.frame(state, (local_t2p_l24625_2f9f85af20_0, local_t2p_l24626_2dff46597a_1, local_t2p_l24627_d11262c82d_2, local_t2p_l24628_70fa5ce0f8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24625_2f9f85af20_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24626_2dff46597a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l24629_b29545a047_10 = value_10
                _roots.scopes[-1].append(local_t2p_l24629_b29545a047_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l24627_d11262c82d_2.get()
                value_13 = value_12 == "isDestroyed"
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l24629_b29545a047_10
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_17)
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
                value_19 = local_t2p_l24627_d11262c82d_2.get()
                value_20 = value_19 == "destroy"
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = local_t2p_l24629_b29545a047_10
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = (value_22._fields[2].get() if value_22._addressed & (1 << 2) else value_22._fields[2])
                        value_24 = not (value_23)
                        if value_24:
                            try:
                                value_25 = None
                                try:
                                    value_27 = local_t2p_l24629_b29545a047_10
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_26 = value_28
                                except PortableFault as value_29:
                                    value_25 = value_29
                                    value_26 = None
                                if value_25 is not None:
                                    raise value_25
                                value_26._cell(2).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = None
                                try:
                                    value_32 = local_t2p_l24629_b29545a047_10
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_31 = value_33
                                except PortableFault as value_34:
                                    value_30 = value_34
                                    value_31 = None
                                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                _stmt_stack[-1].append(value_35)
                                if value_30 is not None:
                                    raise value_30
                                value_31._cell(3).value = _storage._store_722c8d56560652(value_31._cell(3).value, value_35)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l24630_5e891f29ab_35 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_37 = local_t2p_l24630_5e891f29ab_35
                                            value_38 = local_t2p_l24625_2f9f85af20_0.get()
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                                            if value_40 is None:
                                                raise PortableFault(1, None)
                                            value_41 = value_40.get()
                                            value_42 = len(value_41.cells)
                                            value_43 = int(value_42) & ((1 << 64) - 1)
                                            value_44 = float(value_43)
                                            value_45 = value_37 < value_44
                                            value_46 = value_45
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_46:
                                            break
                                        try:
                                            def value_47():
                                                nonlocal local_t2p_l24630_5e891f29ab_35
                                                with _roots.heap.statement_context:
                                                    value_48 = local_t2p_l24625_2f9f85af20_0.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    if value_48 is None:
                                                        raise PortableFault(1, None)
                                                    value_49 = value_48.get()
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = (value_49._fields[4].get() if value_49._addressed & (1 << 4) else value_49._fields[4])
                                                    _stmt_stack[-1].append(value_50)
                                                    if value_50 is None:
                                                        raise PortableFault(1, None)
                                                    value_51 = value_50.get()
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = local_t2p_l24630_5e891f29ab_35
                                                    value_53 = value_52
                                                    if math.isnan(value_53):
                                                        value_53 = 0
                                                    elif math.isinf(value_53):
                                                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                                    else:
                                                        value_53 = int(value_53)
                                                    value_54 = int(value_53) & ((1 << 64) - 1)
                                                    if value_54 < 0 or value_54 >= len(value_51.cells):
                                                        raise PortableFault(1, None)
                                                    value_55 = value_51.cells[value_54].get()
                                                    _stmt_stack[-1].append(value_55)
                                                    if value_55 is None:
                                                        raise PortableFault(1, None)
                                                    value_56 = value_55.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = local_t2p_l24626_2dff46597a_1.get()
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _Cell(value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_59, value_62)
                                                    if value_63:
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                value_64 = local_t2p_l24630_5e891f29ab_35
                                                                local_t2p_l24631_d5bcbd3710_64 = value_64
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_66 = local_t2p_l24631_d5bcbd3710_64
                                                                        value_67 = value_66 + 1.0
                                                                        value_68 = local_t2p_l24625_2f9f85af20_0.get()
                                                                        if value_68 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_69 = value_68.get()
                                                                        value_70 = (value_69._fields[4].get() if value_69._addressed & (1 << 4) else value_69._fields[4])
                                                                        if value_70 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_71 = value_70.get()
                                                                        value_72 = len(value_71.cells)
                                                                        value_73 = int(value_72) & ((1 << 64) - 1)
                                                                        value_74 = float(value_73)
                                                                        value_75 = value_67 < value_74
                                                                        value_76 = value_75
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_76:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_77 = None
                                                                            try:
                                                                                value_79 = local_t2p_l24625_2f9f85af20_0.get()
                                                                                if value_79 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_80 = value_79.get()
                                                                                value_81 = (value_80._fields[4].get() if value_80._addressed & (1 << 4) else value_80._fields[4])
                                                                                if value_81 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_82 = value_81.get()
                                                                                value_78 = value_82
                                                                            except PortableFault as value_83:
                                                                                value_77 = value_83
                                                                                value_78 = None
                                                                            value_84 = local_t2p_l24631_d5bcbd3710_64
                                                                            value_85 = value_84
                                                                            if math.isnan(value_85):
                                                                                value_85 = 0
                                                                            elif math.isinf(value_85):
                                                                                value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                                                                            else:
                                                                                value_85 = int(value_85)
                                                                            value_86 = int(value_85) & ((1 << 64) - 1)
                                                                            value_87 = local_t2p_l24625_2f9f85af20_0.get()
                                                                            if value_87 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_88 = value_87.get()
                                                                            value_89 = (value_88._fields[4].get() if value_88._addressed & (1 << 4) else value_88._fields[4])
                                                                            if value_89 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_90 = value_89.get()
                                                                            value_91 = local_t2p_l24631_d5bcbd3710_64
                                                                            value_92 = value_91 + 1.0
                                                                            value_93 = value_92
                                                                            if math.isnan(value_93):
                                                                                value_93 = 0
                                                                            elif math.isinf(value_93):
                                                                                value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                                                            else:
                                                                                value_93 = int(value_93)
                                                                            value_94 = int(value_93) & ((1 << 64) - 1)
                                                                            if value_94 < 0 or value_94 >= len(value_90.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_95 = value_90.cells[value_94].get()
                                                                            if value_77 is not None:
                                                                                raise value_77
                                                                            if value_86 < 0 or value_86 >= len(value_78.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_78.cells[value_86].value = value_95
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
                                                                            value_96 = local_t2p_l24631_d5bcbd3710_64
                                                                            value_97 = value_96 + 1.0
                                                                            local_t2p_l24631_d5bcbd3710_64 = value_97
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    except _Continue:
                                                                        continue
                                                                    except _Break:
                                                                        break
                                                        with _roots.heap.statement_context:
                                                            value_98 = local_t2p_l24625_2f9f85af20_0.get()
                                                            _stmt_stack[-1].append(value_98)
                                                            if value_98 is None:
                                                                raise PortableFault(1, None)
                                                            value_99 = value_98.get()
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = (value_99._fields[4].get() if value_99._addressed & (1 << 4) else value_99._fields[4])
                                                            _stmt_stack[-1].append(value_100)
                                                            if value_100 is None:
                                                                raise PortableFault(1, None)
                                                            value_101 = value_100.get()
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = len(value_101.cells)
                                                            value_103 = int(value_102) & ((1 << 64) - 1)
                                                            value_104 = value_103 > 0
                                                            if value_104:
                                                                with _roots.heap.statement_context:
                                                                    value_105 = local_t2p_l24625_2f9f85af20_0.get()
                                                                    _stmt_stack[-1].append(value_105)
                                                                    if value_105 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_106 = value_105.get()
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = (value_106._fields[4].get() if value_106._addressed & (1 << 4) else value_106._fields[4])
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = local_t2p_l24625_2f9f85af20_0.get()
                                                                    _stmt_stack[-1].append(value_108)
                                                                    if value_108 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_109 = value_108.get()
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = (value_109._fields[4].get() if value_109._addressed & (1 << 4) else value_109._fields[4])
                                                                    _stmt_stack[-1].append(value_110)
                                                                    if value_110 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_111 = value_110.get()
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = len(value_111.cells)
                                                                    value_113 = int(value_112) & ((1 << 64) - 1)
                                                                    value_114 = value_113 - 1
                                                                    value_115 = int(value_114) & ((1 << 64) - 1)
                                                                    if value_107 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_116 = value_107.get()
                                                                    _stmt_stack[-1].append(value_116)
                                                                    if value_115 < 0 or value_115 > len(value_116.cells):
                                                                        raise PortableFault(1, None)
                                                                    for value_117 in value_116.cells[value_115:]:
                                                                        value_117.clear()
                                                                    del value_116.cells[value_115:]
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_47()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_118():
                                                nonlocal local_t2p_l24630_5e891f29ab_35
                                                try:
                                                    value_119 = local_t2p_l24630_5e891f29ab_35
                                                    value_120 = value_119 + 1.0
                                                    local_t2p_l24630_5e891f29ab_35 = value_120
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_118()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l24625_2f9f85af20_0.get()
                                _stmt_stack[-1].append(value_121)
                                if value_121 is None:
                                    raise PortableFault(1, None)
                                value_122 = value_121.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = (value_122._fields[6].get() if value_122._addressed & (1 << 6) else value_122._fields[6])
                                _stmt_stack[-1].append(value_123)
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = (value_124._fields[3].get() if value_124._addressed & (1 << 3) else value_124._fields[3])
                                _stmt_stack[-1].append(value_125)
                                value_126 = local_t2p_l24629_b29545a047_10
                                if value_126 is None:
                                    raise PortableFault(1, None)
                                value_127 = value_126.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = (value_127._fields[1].get() if value_127._addressed & (1 << 1) else value_127._fields[1])
                                _stmt_stack[-1].append(value_128)
                                value_129 = _storage._copy_722c8d56560652(value_128, False)
                                _stmt_stack[-1].append(value_129)
                                if value_125 is None:
                                    raise PortableFault(1, None)
                                value_130 = value_125.invoke(value_129)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_131)
                        _roots.operands[0].append(value_131)
                        return value_131
                    except (_Return, _Thrown) as _stmt_error:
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
                value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_132)
                local_t2p_l24632_3881e9a739_132 = _roots.bind(_Cell(value_132))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l24627_d11262c82d_2.get()
                value_135 = value_134 == "setToolTip"
                if value_135:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l24628_70fa5ce0f8_3.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(0.0)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_137, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(False)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_140, value_141)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_143)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l24632_3881e9a739_132.value = _storage._store_722c8d56560652(local_t2p_l24632_3881e9a739_132.value, value_144)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_145 = local_t2p_l24627_d11262c82d_2.get()
                        value_146 = value_145 == "setImage"
                        value_147 = value_146
                        if not value_146:
                            value_148 = local_t2p_l24627_d11262c82d_2.get()
                            value_149 = value_148 == "setContextMenu"
                            value_147 = value_149
                        if value_147:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l24628_70fa5ce0f8_3.get()
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(0.0)
                                _stmt_stack[-1].append(value_152)
                                value_153 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_151, value_152)
                                _stmt_stack[-1].append(value_153)
                                local_t2p_l24632_3881e9a739_132.value = _storage._store_722c8d56560652(local_t2p_l24632_3881e9a739_132.value, value_153)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_154 = local_t2p_l24629_b29545a047_10
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154.get()
                _stmt_stack[-1].append(value_155)
                value_156 = (value_155._fields[2].get() if value_155._addressed & (1 << 2) else value_155._fields[2])
                if value_156:
                    _stmt_stack.append([])
                    try:
                        value_157 = _Cell("Tray is destroyed")
                        _stmt_stack[-1].append(value_157)
                        value_158 = fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, value_157)
                        _stmt_stack[-1].append(value_158)
                        _roots.operands[0].append(value_158)
                        return value_158
                    except (_Return, _Thrown) as _stmt_error:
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
                value_159 = local_t2p_l24627_d11262c82d_2.get()
                value_160 = value_159 == "setImage"
                if value_160:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_161 = local_t2p_l24625_2f9f85af20_0.get()
                            _stmt_stack[-1].append(value_161)
                            if value_161 is None:
                                raise PortableFault(1, None)
                            value_162 = value_161.get()
                            _stmt_stack[-1].append(value_162)
                            value_163 = (value_162._fields[2].get() if value_162._addressed & (1 << 2) else value_162._fields[2])
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = local_t2p_l24632_3881e9a739_132.get()
                            _stmt_stack[-1].append(value_165)
                            value_166 = _storage._copy_722c8d56560652(value_165, False)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, value_164, value_167)
                            _stmt_stack[-1].append(value_168)
                            local_t2p_l24633_3f2ac012dc_168 = value_168
                            _roots.scopes[-1].append(local_t2p_l24633_3f2ac012dc_168)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_170 = local_t2p_l24625_2f9f85af20_0.get()
                            _stmt_stack[-1].append(value_170)
                            if value_170 is None:
                                raise PortableFault(1, None)
                            value_171 = value_170.get()
                            _stmt_stack[-1].append(value_171)
                            value_172 = (value_171._fields[6].get() if value_171._addressed & (1 << 6) else value_171._fields[6])
                            _stmt_stack[-1].append(value_172)
                            if value_172 is None:
                                raise PortableFault(1, None)
                            value_173 = value_172.get()
                            _stmt_stack[-1].append(value_173)
                            value_174 = (value_173._fields[2].get() if value_173._addressed & (1 << 2) else value_173._fields[2])
                            _stmt_stack[-1].append(value_174)
                            value_175 = local_t2p_l24627_d11262c82d_2.get()
                            value_176 = local_t2p_l24629_b29545a047_10
                            if value_176 is None:
                                raise PortableFault(1, None)
                            value_177 = value_176.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = (value_177._fields[1].get() if value_177._addressed & (1 << 1) else value_177._fields[1])
                            _stmt_stack[-1].append(value_178)
                            value_179 = _storage._copy_722c8d56560652(value_178, False)
                            _stmt_stack[-1].append(value_179)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_180 = local_t2p_l24625_2f9f85af20_0.get()
                                    _stmt_stack[-1].append(value_180)
                                    if value_180 is None:
                                        raise PortableFault(1, None)
                                    value_181 = value_180.get()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = (value_181._fields[2].get() if value_181._addressed & (1 << 2) else value_181._fields[2])
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = local_t2p_l24633_3f2ac012dc_168
                                    value_185 = _storage._copy_722c8d56560652(value_184, False)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_183, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _roots.keep(_Vector([value_188], 1))
                                    local_t2p_l24634_1fb29e2e05_189 = _roots.bind(_Cell(value_189))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_191 = _roots.keep(local_t2p_l24634_1fb29e2e05_189)
                                value_192 = value_191
                            if value_174 is None:
                                raise PortableFault(1, None)
                            value_193 = value_174.invoke(value_175, value_179, value_192)
                            _stmt_stack[-1].append(value_193)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_194)
                            _roots.operands[0].append(value_194)
                            return value_194
                        except (_Return, _Thrown) as _stmt_error:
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
                value_195 = local_t2p_l24627_d11262c82d_2.get()
                value_196 = value_195 == "setToolTip"
                if value_196:
                    _stmt_stack.append([])
                    try:
                        value_197 = local_t2p_l24625_2f9f85af20_0.get()
                        _stmt_stack[-1].append(value_197)
                        if value_197 is None:
                            raise PortableFault(1, None)
                        value_198 = value_197.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = (value_198._fields[6].get() if value_198._addressed & (1 << 6) else value_198._fields[6])
                        _stmt_stack[-1].append(value_199)
                        if value_199 is None:
                            raise PortableFault(1, None)
                        value_200 = value_199.get()
                        _stmt_stack[-1].append(value_200)
                        value_201 = (value_200._fields[2].get() if value_200._addressed & (1 << 2) else value_200._fields[2])
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l24627_d11262c82d_2.get()
                        value_203 = local_t2p_l24629_b29545a047_10
                        if value_203 is None:
                            raise PortableFault(1, None)
                        value_204 = value_203.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = (value_204._fields[1].get() if value_204._addressed & (1 << 1) else value_204._fields[1])
                        _stmt_stack[-1].append(value_205)
                        value_206 = _storage._copy_722c8d56560652(value_205, False)
                        _stmt_stack[-1].append(value_206)
                        with _roots.heap.scope_context:
                            try:
                                value_207 = local_t2p_l24632_3881e9a739_132.get()
                                value_208 = _storage._copy_722c8d56560652(value_207, False)
                                value_209 = _Cell(value_208)
                                value_210 = _Vector([value_209], 1)
                                local_t2p_l24635_99d39efb96_210 = _roots.bind(_Cell(value_210))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_212 = _roots.keep(local_t2p_l24635_99d39efb96_210)
                            value_213 = value_212
                        if value_201 is None:
                            raise PortableFault(1, None)
                        value_214 = value_201.invoke(value_202, value_206, value_213)
                        _stmt_stack[-1].append(value_214)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_215)
                        _roots.operands[0].append(value_215)
                        return value_215
                    except (_Return, _Thrown) as _stmt_error:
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
                value_216 = local_t2p_l24627_d11262c82d_2.get()
                value_217 = value_216 == "setContextMenu"
                if value_217:
                    _stmt_stack.append([])
                    try:
                        value_218 = local_t2p_l24632_3881e9a739_132.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _storage._read_tag_722c8d56560652(value_218, _roots.operands[-1])
                        value_220 = value_219 != 1
                        value_221 = value_220
                        if value_220:
                            value_222 = local_t2p_l24625_2f9f85af20_0.get()
                            _stmt_stack[-1].append(value_222)
                            if value_222 is None:
                                raise PortableFault(1, None)
                            value_223 = value_222.get()
                            _stmt_stack[-1].append(value_223)
                            value_224 = (value_223._fields[3].get() if value_223._addressed & (1 << 3) else value_223._fields[3])
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l24632_3881e9a739_132.get()
                            _stmt_stack[-1].append(value_226)
                            value_227 = _storage._copy_722c8d56560652(value_226, False)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993(state, value_225, value_228)
                            value_230 = not (value_229)
                            value_221 = value_230
                        if value_221:
                            _stmt_stack.append([])
                            try:
                                value_231 = _Cell("Must pass Menu or null")
                                _stmt_stack[-1].append(value_231)
                                value_232 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_231)
                                _stmt_stack[-1].append(value_232)
                                _roots.operands[0].append(value_232)
                                return value_232
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_233 = local_t2p_l24625_2f9f85af20_0.get()
                        _stmt_stack[-1].append(value_233)
                        if value_233 is None:
                            raise PortableFault(1, None)
                        value_234 = value_233.get()
                        _stmt_stack[-1].append(value_234)
                        value_235 = (value_234._fields[6].get() if value_234._addressed & (1 << 6) else value_234._fields[6])
                        _stmt_stack[-1].append(value_235)
                        if value_235 is None:
                            raise PortableFault(1, None)
                        value_236 = value_235.get()
                        _stmt_stack[-1].append(value_236)
                        value_237 = (value_236._fields[2].get() if value_236._addressed & (1 << 2) else value_236._fields[2])
                        _stmt_stack[-1].append(value_237)
                        value_238 = local_t2p_l24627_d11262c82d_2.get()
                        value_239 = local_t2p_l24629_b29545a047_10
                        if value_239 is None:
                            raise PortableFault(1, None)
                        value_240 = value_239.get()
                        _stmt_stack[-1].append(value_240)
                        value_241 = (value_240._fields[1].get() if value_240._addressed & (1 << 1) else value_240._fields[1])
                        _stmt_stack[-1].append(value_241)
                        value_242 = _storage._copy_722c8d56560652(value_241, False)
                        _stmt_stack[-1].append(value_242)
                        with _roots.heap.scope_context:
                            try:
                                value_243 = local_t2p_l24632_3881e9a739_132.get()
                                value_244 = _storage._copy_722c8d56560652(value_243, False)
                                value_245 = _Cell(value_244)
                                value_246 = _Vector([value_245], 1)
                                local_t2p_l24636_40f590530f_246 = _roots.bind(_Cell(value_246))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = _roots.keep(local_t2p_l24636_40f590530f_246)
                            value_249 = value_248
                        if value_237 is None:
                            raise PortableFault(1, None)
                        value_250 = value_237.invoke(value_238, value_242, value_249)
                        _stmt_stack[-1].append(value_250)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_251 = None
                        try:
                            value_253 = local_t2p_l24629_b29545a047_10
                            if value_253 is None:
                                raise PortableFault(1, None)
                            value_254 = value_253.get()
                            value_252 = value_254
                        except PortableFault as value_255:
                            value_251 = value_255
                            value_252 = None
                        value_256 = local_t2p_l24632_3881e9a739_132.get()
                        value_257 = _storage._copy_722c8d56560652(value_256, False)
                        if value_251 is not None:
                            raise value_251
                        value_252._cell(3).value = _storage._store_722c8d56560652(value_252._cell(3).value, value_257)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_258)
                        _roots.operands[0].append(value_258)
                        return value_258
                    except (_Return, _Thrown) as _stmt_error:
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
                value_259 = local_t2p_l24627_d11262c82d_2.get()
                value_260 = value_259 == "getBounds"
                if value_260:
                    _stmt_stack.append([])
                    try:
                        value_261 = local_t2p_l24625_2f9f85af20_0.get()
                        _stmt_stack[-1].append(value_261)
                        if value_261 is None:
                            raise PortableFault(1, None)
                        value_262 = value_261.get()
                        _stmt_stack[-1].append(value_262)
                        value_263 = (value_262._fields[6].get() if value_262._addressed & (1 << 6) else value_262._fields[6])
                        _stmt_stack[-1].append(value_263)
                        if value_263 is None:
                            raise PortableFault(1, None)
                        value_264 = value_263.get()
                        _stmt_stack[-1].append(value_264)
                        value_265 = (value_264._fields[2].get() if value_264._addressed & (1 << 2) else value_264._fields[2])
                        _stmt_stack[-1].append(value_265)
                        value_266 = local_t2p_l24627_d11262c82d_2.get()
                        value_267 = local_t2p_l24629_b29545a047_10
                        if value_267 is None:
                            raise PortableFault(1, None)
                        value_268 = value_267.get()
                        _stmt_stack[-1].append(value_268)
                        value_269 = (value_268._fields[1].get() if value_268._addressed & (1 << 1) else value_268._fields[1])
                        _stmt_stack[-1].append(value_269)
                        value_270 = _storage._copy_722c8d56560652(value_269, False)
                        _stmt_stack[-1].append(value_270)
                        with _roots.heap.scope_context:
                            try:
                                value_271 = _Vector([], 0)
                                local_t2p_l24637_c52f588e7e_271 = _roots.bind(_Cell(value_271))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_273 = _roots.keep(local_t2p_l24637_c52f588e7e_271)
                            value_274 = value_273
                        if value_265 is None:
                            raise PortableFault(1, None)
                        value_275 = value_265.invoke(value_266, value_270, value_274)
                        _stmt_stack[-1].append(value_275)
                        _roots.operands[0].append(value_275)
                        return value_275
                    except (_Return, _Thrown) as _stmt_error:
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
                value_276 = local_t2p_l24627_d11262c82d_2.get()
                value_277 = value_276 == "getGUID"
                if value_277:
                    _stmt_stack.append([])
                    try:
                        value_278 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                        _stmt_stack[-1].append(value_278)
                        _roots.operands[0].append(value_278)
                        return value_278
                    except (_Return, _Thrown) as _stmt_error:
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
                value_279 = local_t2p_l24627_d11262c82d_2.get()
                value_280 = "t2p: Tray." + value_279
                value_281 = value_280 + " requires its original native value protocol"
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_282)
                _stmt_stack[-1].append(value_283)
                _roots.operands[0].append(value_283)
                return value_283
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c = False
def fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c(state, local_t2p_l24638_577663d162_0, local_t2p_l24639_b4a92b52ac_1, local_t2p_l24640_af58a4f344_2, local_t2p_l24641_0a23adce64_3):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c"
    global _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c, unit_6ec0dbd18efc, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c = True
    with state._heap.frame(state, (local_t2p_l24638_577663d162_0, local_t2p_l24639_b4a92b52ac_1, local_t2p_l24640_af58a4f344_2, local_t2p_l24641_0a23adce64_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24640_af58a4f344_2.get()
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
                local_t2p_l24642_0bbeb6ed5e_12 = value_12
                _roots.scopes[-1].append(local_t2p_l24642_0bbeb6ed5e_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l24642_0bbeb6ed5e_12
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l24638_577663d162_0.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l24639_b4a92b52ac_1.get()
                        _stmt_stack[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = _Vector([], 0)
                                local_t2p_l24643_7aa65d296d_19 = _roots.bind(_Cell(value_19))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = _roots.keep(local_t2p_l24643_7aa65d296d_19)
                            value_22 = value_21
                        value_23 = _roots.keep(_WeakMap(state._heap))
                        value_24 = fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56(state)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l24641_0a23adce64_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsElectronTray_1_8f2cac13c2(value_14, value_16, value_17, value_18, value_22, value_23, value_24, value_25, True))
                        local_t2p_l24644_0656d0a6e3_26 = _roots.bind(_Cell(value_26))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l24644_0656d0a6e3_26)
                    value_29 = value_28
                local_t2p_l24645_d87b870923_29 = value_29
                _roots.scopes[-1].append(local_t2p_l24645_d87b870923_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = None
                try:
                    value_33 = local_t2p_l24645_d87b870923_29
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                value_36 = _Cell("Tray")
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l24638_577663d162_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l24642_0bbeb6ed5e_12
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l24645_d87b870923_29
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _storage._copy_722c8d56560652(value_47, True)
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        return value_44(value_46, value_49, value_51)
                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03), (state, capture0, capture1, capture2,))
                value_52 = _roots.keep(value_44(value_38, value_41, value_43))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_36, value_53)
                _stmt_stack[-1].append(value_54)
                if value_31 is not None:
                    raise value_31
                value_32._cell(0).value = _storage._store_722c8d56560652(value_32._cell(0).value, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l24645_d87b870923_29
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _stmt_stack[-1].append(value_56)
                value_57 = (value_56._fields[0].get() if value_56._addressed & (1 << 0) else value_56._fields[0])
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("prototype")
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l24642_0bbeb6ed5e_12
                value_62 = _storage._copy_722c8d56560652(value_61, False)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_59, value_60, value_63, value_64, value_65, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l24642_0bbeb6ed5e_12
                value_69 = _storage._copy_722c8d56560652(value_68, False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("Tray.prototype")
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l24645_d87b870923_29
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144(state, capture0, _Cell(argument1))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        return value_74(value_76)
                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144), (state, capture0,))
                value_77 = _roots.keep(value_74(value_73))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_70, value_71, value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l24645_d87b870923_29
                _roots.operands[0].append(value_80)
                return value_80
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

def fn_t2p_rt_electron_tray_ts_jsElectronTrayBi_73024a6e88(state, local_t2p_l24646_00263479d1_0, local_t2p_l24647_dded76c3c4_1) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayBi_73024a6e88"
    with state._heap.frame(state, (local_t2p_l24646_00263479d1_0, local_t2p_l24647_dded76c3c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24646_00263479d1_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, value_4)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_8 = local_t2p_l24646_00263479d1_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l24647_dded76c3c4_1.get()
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

_linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e = False
def fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e(state, local_t2p_l24648_acde306b37_0, local_t2p_l24649_ecedf7c077_1, local_t2p_l24650_75e7636027_2):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e"
    global _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e, unit_ac2a4879f67a, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e = True
    with state._heap.frame(state, (local_t2p_l24648_acde306b37_0, local_t2p_l24649_ecedf7c077_1, local_t2p_l24650_75e7636027_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l24648_acde306b37_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[8].get() if value_5._addressed & (1 << 8) else value_5._fields[8])
                value_7 = not (value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l24651_b0e3cfb8c4_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l24651_b0e3cfb8c4_8
                            value_11 = local_t2p_l24648_acde306b37_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = (value_12._fields[4].get() if value_12._addressed & (1 << 4) else value_12._fields[4])
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_10 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l24648_acde306b37_0.get()
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = local_t2p_l24651_b0e3cfb8c4_8
                                    value_25 = value_24
                                    if math.isnan(value_25):
                                        value_25 = 0
                                    elif math.isinf(value_25):
                                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                    else:
                                        value_25 = int(value_25)
                                    value_26 = int(value_25) & ((1 << 64) - 1)
                                    if value_26 < 0 or value_26 >= len(value_23.cells):
                                        raise PortableFault(1, None)
                                    value_27 = value_23.cells[value_26].get()
                                    local_t2p_l24652_aea743266b_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_29 = local_t2p_l24652_aea743266b_27.get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l24649_ecedf7c077_1.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_33, value_36)
                                    value_38 = value_37
                                    if value_37:
                                        value_39 = local_t2p_l24652_aea743266b_27.get()
                                        _stmt_stack[-1].append(value_39)
                                        if value_39 is None:
                                            raise PortableFault(1, None)
                                        value_40 = value_39.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                        value_42 = not (value_41)
                                        value_38 = value_42
                                    if value_38:
                                        def value_43():
                                            nonlocal local_t2p_l24651_b0e3cfb8c4_8
                                            with _roots.heap.statement_context:
                                                value_44 = local_t2p_l24648_acde306b37_0.get()
                                                _stmt_stack[-1].append(value_44)
                                                if value_44 is None:
                                                    raise PortableFault(1, None)
                                                value_45 = value_44.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = (value_45._fields[7].get() if value_45._addressed & (1 << 7) else value_45._fields[7])
                                                _stmt_stack[-1].append(value_46)
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l24650_75e7636027_2.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = local_t2p_l24652_aea743266b_27.get()
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                def value_53(capture0, capture1):
                                                    def invoke():
                                                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc(state, capture0, capture1)
                                                    def clone():
                                                        value_54 = capture0.get()
                                                        value_55 = _Cell(value_54)
                                                        value_56 = capture1.get()
                                                        value_57 = _Cell(value_56)
                                                        return value_53(value_55, value_57)
                                                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc), (state, capture0, capture1,))
                                                value_58 = _roots.keep(value_53(value_50, value_52))
                                                if value_48 is None:
                                                    raise PortableFault(1, None)
                                                value_59 = value_48.invoke(value_58)
                                                _stmt_stack[-1].append(value_59)
                                                raise _Return(value_59)
                                        value_43()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_60 = local_t2p_l24651_b0e3cfb8c4_8
                                value_61 = value_60 + 1.0
                                local_t2p_l24651_b0e3cfb8c4_8 = value_61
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
                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, local_t2p_l24653_859cb6b469_0):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4"
    with state._heap.frame(state, (local_t2p_l24653_859cb6b469_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24653_859cb6b469_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[8].get() if value_3._addressed & (1 << 8) else value_3._fields[8])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        def value_6():
                            def invoke():
                                return fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3(state)
                            def clone():
                                return value_6()
                            return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3), (state, ))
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
                    value_10 = local_t2p_l24653_859cb6b469_0.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(8).value = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l24653_859cb6b469_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                local_t2p_l24654_a0c5385f51_15 = value_15
                _roots.scopes[-1].append(local_t2p_l24654_a0c5385f51_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l24653_859cb6b469_0.get()
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_18 = value_20
                except PortableFault as value_21:
                    value_17 = value_21
                    value_18 = None
                value_22 = fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56(state)
                _stmt_stack[-1].append(value_22)
                if value_17 is not None:
                    raise value_17
                value_18._cell(6).value = value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    value_25 = local_t2p_l24653_859cb6b469_0.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_24 = value_26
                except PortableFault as value_27:
                    value_23 = value_27
                    value_24 = None
                with _roots.heap.scope_context:
                    try:
                        value_28 = _Vector([], 0)
                        local_t2p_l24655_2fec2443c2_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l24655_2fec2443c2_28)
                    value_31 = value_30
                if value_23 is not None:
                    raise value_23
                value_24._cell(4).value = value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = None
                try:
                    value_34 = local_t2p_l24653_859cb6b469_0.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_33 = value_35
                except PortableFault as value_36:
                    value_32 = value_36
                    value_33 = None
                value_37 = _roots.keep(_WeakMap(state._heap))
                if value_32 is not None:
                    raise value_32
                value_33._cell(5).value = value_37
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l24654_a0c5385f51_15
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5(state, capture0)
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        return value_40(value_42)
                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5), (state, capture0,))
                value_43 = _roots.keep(value_40(value_39))
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_tray_ts_jsElectronTrayRe_fb55d53d53(state, local_t2p_l24656_9963ffa2d0_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayRe_fb55d53d53"
    with state._heap.frame(state, (local_t2p_l24656_9963ffa2d0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24656_9963ffa2d0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l24657_53f979048b_4 = value_4
                _roots.scopes[-1].append(local_t2p_l24657_53f979048b_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24657_53f979048b_4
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d(state) -> bool:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_16_f3c8464e2d"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2(state):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_7df0d50ba2"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb(state, local_t2p_l24658_99ff02dc1e_0, local_t2p_l24659_24275b5a2c_1, local_t2p_l24660_51c63cdccd_2):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb"
    with state._heap.frame(state, (local_t2p_l24658_99ff02dc1e_0, local_t2p_l24659_24275b5a2c_1, local_t2p_l24660_51c63cdccd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91(state, local_t2p_l24661_e1241d87bd_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91"
    with state._heap.frame(state, (local_t2p_l24661_e1241d87bd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7(state)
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092(state) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_027af4a092"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03 = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03(state, local_t2p_l24662_0144e6083d_0, local_t2p_l24663_ad57f8fefd_1, local_t2p_l24664_fcfb971025_2, local_t2p_l24665_55849fb400_3, local_t2p_l24666_45d4f1cc16_4):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03"
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03, unit_6ec0dbd18efc, unit_8a4da01f0481, unit_978244ecfe9e, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03 = True
    with state._heap.frame(state, (local_t2p_l24662_0144e6083d_0, local_t2p_l24663_ad57f8fefd_1, local_t2p_l24664_fcfb971025_2, local_t2p_l24665_55849fb400_3, local_t2p_l24666_45d4f1cc16_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l24664_fcfb971025_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l24666_45d4f1cc16_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l24667_75b24aa901_12 = value_12
                _roots.scopes[-1].append(local_t2p_l24667_75b24aa901_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l24664_fcfb971025_2.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.invoke()
                value_20 = not (value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Cannot create Tray before app is ready")
                        _stmt_stack[-1].append(value_21)
                        value_22 = fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        raise _Return(value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l24666_45d4f1cc16_4.get()
                _stmt_stack[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = len(value_24.cells)
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = value_27 > 1.0
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("t2p: Tray GUID construction needs its original GUID protocol")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        raise _Return(value_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l24664_fcfb971025_2.get()
                _stmt_stack[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.invoke()
                _stmt_stack[-1].append(value_36)
                local_t2p_l24668_27ded22529_36 = value_36
                _roots.scopes[-1].append(local_t2p_l24668_27ded22529_36)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l24669_e0b7b33d8c_37 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l24662_0144e6083d_0.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l24667_75b24aa901_12
                                value_44 = _storage._copy_722c8d56560652(value_43, False)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, value_42, value_45)
                                _stmt_stack[-1].append(value_46)
                                local_t2p_l24670_0cd6f51fae_46 = value_46
                                _roots.scopes[-1].append(local_t2p_l24670_0cd6f51fae_46)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l24664_fcfb971025_2.get()
                                _stmt_stack[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _stmt_stack[-1].append(value_49)
                                value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                                _stmt_stack[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l24668_27ded22529_36
                                value_54 = _storage._copy_722c8d56560652(value_53, False)
                                _stmt_stack[-1].append(value_54)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_55 = local_t2p_l24662_0144e6083d_0.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l24670_0cd6f51fae_46
                                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_56, value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _roots.keep(_Vector([value_61], 1))
                                        local_t2p_l24671_b2d1641a48_62 = _roots.bind(_Cell(value_62))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_64 = _roots.keep(local_t2p_l24671_b2d1641a48_62)
                                    value_65 = value_64
                                if value_52 is None:
                                    raise PortableFault(1, None)
                                value_66 = value_52.invoke("setImage", value_54, value_65)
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
                            _stmt_stack.append([])
                            try:
                                value_67 = local_t2p_l24663_ad57f8fefd_1.get()
                                _stmt_stack[-1].append(value_67)
                                value_68 = _storage._copy_722c8d56560652(value_67, False)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_69, value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_73)
                                _stmt_stack[-1].append(value_74)
                                local_t2p_l24672_01c674a5f2_74 = value_74
                                _roots.scopes[-1].append(local_t2p_l24672_01c674a5f2_74)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l24672_01c674a5f2_74
                                value_77 = _storage._read_tag_722c8d56560652(value_76, _roots.operands[-1])
                                value_78 = value_77 == 7
                                if value_78:
                                    try:
                                        value_79 = None
                                        try:
                                            value_81 = local_t2p_l24672_01c674a5f2_74
                                            if value_81.tag != 7:
                                                raise PortableFault(1, None)
                                            value_82 = value_81._read(0)
                                            if value_82 is None:
                                                raise PortableFault(1, None)
                                            value_83 = value_82.get()
                                            value_80 = value_83
                                        except PortableFault as value_84:
                                            value_79 = value_84
                                            value_80 = None
                                        if value_79 is not None:
                                            raise value_79
                                        value_80._cell(10).value = True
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
                                    _stmt_stack.append([])
                                    try:
                                        value_85 = local_t2p_l24672_01c674a5f2_74
                                        value_86 = _storage._copy_722c8d56560652(value_85, False)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = local_t2p_l24668_27ded22529_36
                                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_86, value_88, False, value_89))
                                        local_t2p_l24673_e51c42bc33_90 = _roots.bind(_Cell(value_90))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_92 = _roots.keep(local_t2p_l24673_e51c42bc33_90)
                                    value_93 = value_92
                                local_t2p_l24674_6748101881_93 = value_93
                                _roots.scopes[-1].append(local_t2p_l24674_6748101881_93)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l24664_fcfb971025_2.get()
                                _stmt_stack[-1].append(value_95)
                                if value_95 is None:
                                    raise PortableFault(1, None)
                                value_96 = value_95.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = (value_96._fields[4].get() if value_96._addressed & (1 << 4) else value_96._fields[4])
                                _stmt_stack[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = local_t2p_l24674_6748101881_93
                                value_100 = value_98.capacity
                                try:
                                    value_98.cells.append(_Cell(value_99))
                                    value_101 = len(value_98.cells)
                                    value_98.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                    if value_98.capacity != value_100:
                                        value_98.owner = object()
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
                                value_102 = local_t2p_l24672_01c674a5f2_74
                                value_103 = _storage._read_tag_722c8d56560652(value_102, _roots.operands[-1])
                                value_104 = value_103 == 7
                                if value_104:
                                    _stmt_stack.append([])
                                    try:
                                        value_105 = local_t2p_l24664_fcfb971025_2.get()
                                        _stmt_stack[-1].append(value_105)
                                        if value_105 is None:
                                            raise PortableFault(1, None)
                                        value_106 = value_105.get()
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = (value_106._fields[5].get() if value_106._addressed & (1 << 5) else value_106._fields[5])
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = local_t2p_l24672_01c674a5f2_74
                                        if value_108.tag != 7:
                                            raise PortableFault(1, None)
                                        value_109 = value_108._read(0)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = local_t2p_l24674_6748101881_93
                                        if not isinstance(value_107, _WeakMap):
                                            raise PortableFault(1, "t2p: invalid weak-table handle")
                                        value_107.check(state._heap, value_109, 1, "t2p: invalid weak-table handle")
                                        value_107.set_entry(value_109, value_110)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l24669_e0b7b33d8c_37 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_111 = local_t2p_l24672_01c674a5f2_74
                                value_112 = _storage._copy_722c8d56560652(value_111, False)
                                _stmt_stack[-1].append(value_112)
                                raise _Return(value_112)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_40:
                        raise
                except BaseException as value_40:
                    value_39 = value_40
                if not isinstance(value_39, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_39):
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l24669_e0b7b33d8c_37
                                value_114 = not (value_113)
                                if value_114:
                                    _stmt_stack.append([])
                                    try:
                                        value_115 = local_t2p_l24664_fcfb971025_2.get()
                                        _stmt_stack[-1].append(value_115)
                                        if value_115 is None:
                                            raise PortableFault(1, None)
                                        value_116 = value_115.get()
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = (value_116._fields[6].get() if value_116._addressed & (1 << 6) else value_116._fields[6])
                                        _stmt_stack[-1].append(value_117)
                                        if value_117 is None:
                                            raise PortableFault(1, None)
                                        value_118 = value_117.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = (value_118._fields[3].get() if value_118._addressed & (1 << 3) else value_118._fields[3])
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = local_t2p_l24668_27ded22529_36
                                        value_121 = _storage._copy_722c8d56560652(value_120, False)
                                        _stmt_stack[-1].append(value_121)
                                        if value_119 is None:
                                            raise PortableFault(1, None)
                                        value_122 = value_119.invoke(value_121)
                                    except (_Return, _Thrown) as _stmt_error:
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
                    except BaseException as value_40:
                        value_39 = value_40
                if value_39 is not None:
                    raise value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1(state, local_t2p_l24675_0df1754d5c_0, local_t2p_l24676_88e8ad36b0_1, local_t2p_l24677_8929aca2df_2, local_t2p_l24678_bdac44391e_3):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1"
    with state._heap.frame(state, (local_t2p_l24675_0df1754d5c_0, local_t2p_l24676_88e8ad36b0_1, local_t2p_l24677_8929aca2df_2, local_t2p_l24678_bdac44391e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l24675_0df1754d5c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l24677_8929aca2df_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l24676_88e8ad36b0_1.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l24678_bdac44391e_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987(state, value_6, value_9, value_11, value_13)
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

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144 = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144(state, local_t2p_l24679_71c58495a4_0, local_t2p_l24680_9c1a3e3317_1):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144"
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144 = True
    with state._heap.frame(state, (local_t2p_l24679_71c58495a4_0, local_t2p_l24680_9c1a3e3317_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24680_9c1a3e3317_1.get()
                value_4 = value_3 == "constructor"
                if value_4:
                    value_6 = local_t2p_l24679_71c58495a4_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._copy_722c8d56560652(value_8, False)
                    _stmt_stack[-1].append(value_9)
                    value_5 = value_9
                else:
                    value_10 = local_t2p_l24680_9c1a3e3317_1.get()
                    value_11 = "Tray.prototype." + value_10
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l24679_71c58495a4_0.get()
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l24680_9c1a3e3317_1.get()
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    def value_17(capture0, capture1):
                        def invoke(argument2, argument3):
                            return fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                        def clone():
                            value_18 = capture0.get()
                            value_19 = _Cell(value_18)
                            value_20 = capture1.get()
                            value_21 = _Cell(value_20)
                            return value_17(value_19, value_21)
                        return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1), (state, capture0, capture1,))
                    value_22 = _roots.keep(value_17(value_14, value_16))
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_12, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_5 = value_24
                _roots.operands[0].append(value_5)
                return value_5
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df(state, local_t2p_l24681_f589a1c746_0):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l24681_f589a1c746_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l24681_f589a1c746_0, _leaf_result))

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc(state, local_t2p_l24682_250975ade9_0, local_t2p_l24683_17fb121a41_1):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc"
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc = True
    with state._heap.frame(state, (local_t2p_l24682_250975ade9_0, local_t2p_l24683_17fb121a41_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l24683_17fb121a41_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("emit")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24682_250975ade9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df(state, capture0)
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("native tray.emit")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_7, value_8, value_15, value_16)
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3(state) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5(state, local_t2p_l24684_770e4f4ccd_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5"
    with state._heap.frame(state, (local_t2p_l24684_770e4f4ccd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l24684_770e4f4ccd_0.get()
                _stmt_stack[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _stmt_stack[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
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
