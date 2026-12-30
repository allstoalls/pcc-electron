# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_electron.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_electron.runtime import _values as _storage
class Type_t2p_rt_electron_tray_ts_JsTrayHost_1070__813d8d73bf(_RecordFields):
    "Source record: t2p_u7432705f72745f656c656374726f6e5f747261795f7473_s4a7354726179486f73745f31303730"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f747261795f7473_s4a7354726179536c6f745f31323339"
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
    "Source record: t2p_u7432705f72745f656c656374726f6e5f747261795f7473_s4a73456c656374726f6e547261795f31333239"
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
    global _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_tray_ts_missing_1541____98f403b2a7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: Electron Tray requires its native status-item host")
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
                        local_t2p_l0_f2d30b3280_11 = _roots.bind(_Cell(value_11))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l0_f2d30b3280_11)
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
def fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7(state, local_t2p_l1_135d58562b_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7"
    global _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_electron_tray_ts_ensure_1888____31c68a46a7 = True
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
                value_4 = (value_3._fields[8].get() if value_3._addressed & (1 << 8) else value_3._fields[8])
                value_5 = not (value_4)
                if value_5:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("t2p: Electron Tray owner has retired")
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

_linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786 = False
def fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, local_t2p_l2_2f5406a576_0):
    "Generated function: fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786"
    global _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786, unit_232313f05355, unit_8bbb157562b1, unit_de618a50001c
    if not _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786 = True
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

_linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47 = False
def fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1):
    "Generated function: fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47"
    global _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47 = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l3_4724bf89c3_0.get()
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
                value_6 = local_t2p_l4_683efe3e44_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = value_6.tag
                value_8 = value_7 == 7
                value_9 = value_8
                if value_8:
                    value_10 = local_t2p_l3_4724bf89c3_0.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l4_683efe3e44_1.get()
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
                        value_16 = local_t2p_l3_4724bf89c3_0.get()
                        _stmt_stack[-1].append(value_16)
                        if value_16 is None:
                            raise PortableFault(1, None)
                        value_17 = value_16.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l4_683efe3e44_1.get()
                        _stmt_stack[-1].append(value_19)
                        if value_19.tag != 7:
                            raise PortableFault(1, None)
                        value_20 = value_19._read(0)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_21, value_22, True, value_23))
                                local_t2p_l5_b0cb50bf84_24 = _roots.bind(_Cell(value_24))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l5_b0cb50bf84_24)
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
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_31)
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
                        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_33, value_34, True, value_35))
                        local_t2p_l6_67104717c4_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l6_67104717c4_36)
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
def fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987(state, local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3):
    "Generated function: fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987"
    global _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987, unit_232313f05355, unit_51fda80c043a, unit_6ec0dbd18efc, unit_8a4da01f0481, unit_94fcf8ebe408, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_electron.runtime.units.runtime_source.electron_menu_a8f051ad6c.functions import part_f as unit_94fcf8ebe408
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987 = True
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0, local_t2p_l8_73d7c64049_1, local_t2p_l9_48b1474cb7_2, local_t2p_l10_bfb1783f2d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7_cf2c831fd4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l8_73d7c64049_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = fn_t2p_rt_electron_tray_ts_slot_2086____830f3b3a47(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l11_3de17e38ad_9 = value_9
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l9_48b1474cb7_2.get()
                value_12 = value_11 == "isDestroyed"
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l11_3de17e38ad_9
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsBoolean_15966____fc4f739ec8(state, value_16)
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
                value_18 = local_t2p_l9_48b1474cb7_2.get()
                value_19 = value_18 == "destroy"
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l11_3de17e38ad_9
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[2].get() if value_21._addressed & (1 << 2) else value_21._fields[2])
                        value_23 = not (value_22)
                        if value_23:
                            try:
                                value_24 = None
                                try:
                                    value_26 = local_t2p_l11_3de17e38ad_9
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    value_25 = value_27
                                except PortableFault as value_28:
                                    value_24 = value_28
                                    value_25 = None
                                if value_24 is not None:
                                    raise value_24
                                value_25._cell(2).value = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = None
                                try:
                                    value_31 = local_t2p_l11_3de17e38ad_9
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_30 = value_32
                                except PortableFault as value_33:
                                    value_29 = value_33
                                    value_30 = None
                                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                _stmt_stack[-1].append(value_34)
                                if value_29 is not None:
                                    raise value_29
                                value_30._cell(3).value = value_34
                            except (_Return, _Thrown) as _stmt_error:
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
                                    local_t2p_l12_ce5cecb714_34 = 0.0
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_36 = local_t2p_l12_ce5cecb714_34
                                            value_37 = local_t2p_l7_cf2c831fd4_0.get()
                                            if value_37 is None:
                                                raise PortableFault(1, None)
                                            value_38 = value_37.get()
                                            value_39 = (value_38._fields[4].get() if value_38._addressed & (1 << 4) else value_38._fields[4])
                                            if value_39 is None:
                                                raise PortableFault(1, None)
                                            value_40 = value_39.get()
                                            value_41 = len(value_40.cells)
                                            value_42 = int(value_41) & ((1 << 64) - 1)
                                            value_43 = float(value_42)
                                            value_44 = value_36 < value_43
                                            value_45 = value_44
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_45:
                                            break
                                        try:
                                            def value_46():
                                                nonlocal local_t2p_l12_ce5cecb714_34
                                                with _roots.heap.statement_context:
                                                    value_47 = local_t2p_l7_cf2c831fd4_0.get()
                                                    _stmt_stack[-1].append(value_47)
                                                    if value_47 is None:
                                                        raise PortableFault(1, None)
                                                    value_48 = value_47.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                                                    _stmt_stack[-1].append(value_49)
                                                    if value_49 is None:
                                                        raise PortableFault(1, None)
                                                    value_50 = value_49.get()
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = local_t2p_l12_ce5cecb714_34
                                                    value_52 = value_51
                                                    if math.isnan(value_52):
                                                        value_52 = 0
                                                    elif math.isinf(value_52):
                                                        value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                                    else:
                                                        value_52 = int(value_52)
                                                    value_53 = int(value_52) & ((1 << 64) - 1)
                                                    if value_53 < 0 or value_53 >= len(value_50.cells):
                                                        raise PortableFault(1, None)
                                                    value_54 = value_50.cells[value_53].get()
                                                    _stmt_stack[-1].append(value_54)
                                                    if value_54 is None:
                                                        raise PortableFault(1, None)
                                                    value_55 = value_54.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = local_t2p_l8_73d7c64049_1.get()
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_57, value_59)
                                                    if value_60:
                                                        with _roots.heap.statement_context:
                                                            try:
                                                                value_61 = local_t2p_l12_ce5cecb714_34
                                                                local_t2p_l13_7c5e0b83ce_61 = value_61
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_63 = local_t2p_l13_7c5e0b83ce_61
                                                                        value_64 = value_63 + 1.0
                                                                        value_65 = local_t2p_l7_cf2c831fd4_0.get()
                                                                        if value_65 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_66 = value_65.get()
                                                                        value_67 = (value_66._fields[4].get() if value_66._addressed & (1 << 4) else value_66._fields[4])
                                                                        if value_67 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_68 = value_67.get()
                                                                        value_69 = len(value_68.cells)
                                                                        value_70 = int(value_69) & ((1 << 64) - 1)
                                                                        value_71 = float(value_70)
                                                                        value_72 = value_64 < value_71
                                                                        value_73 = value_72
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_73:
                                                                        break
                                                                    try:
                                                                        try:
                                                                            value_74 = None
                                                                            try:
                                                                                value_76 = local_t2p_l7_cf2c831fd4_0.get()
                                                                                if value_76 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_77 = value_76.get()
                                                                                value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                                                                                if value_78 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_79 = value_78.get()
                                                                                value_75 = value_79
                                                                            except PortableFault as value_80:
                                                                                value_74 = value_80
                                                                                value_75 = None
                                                                            value_81 = local_t2p_l13_7c5e0b83ce_61
                                                                            value_82 = value_81
                                                                            if math.isnan(value_82):
                                                                                value_82 = 0
                                                                            elif math.isinf(value_82):
                                                                                value_82 = ((1 << 64) - 1) if value_82 > 0 else 0
                                                                            else:
                                                                                value_82 = int(value_82)
                                                                            value_83 = int(value_82) & ((1 << 64) - 1)
                                                                            value_84 = local_t2p_l7_cf2c831fd4_0.get()
                                                                            if value_84 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_85 = value_84.get()
                                                                            value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                                                                            if value_86 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_87 = value_86.get()
                                                                            value_88 = local_t2p_l13_7c5e0b83ce_61
                                                                            value_89 = value_88 + 1.0
                                                                            value_90 = value_89
                                                                            if math.isnan(value_90):
                                                                                value_90 = 0
                                                                            elif math.isinf(value_90):
                                                                                value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                                                            else:
                                                                                value_90 = int(value_90)
                                                                            value_91 = int(value_90) & ((1 << 64) - 1)
                                                                            if value_91 < 0 or value_91 >= len(value_87.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_92 = value_87.cells[value_91].get()
                                                                            if value_74 is not None:
                                                                                raise value_74
                                                                            if value_83 < 0 or value_83 >= len(value_75.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_75.cells[value_83].value = value_92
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
                                                                            value_93 = local_t2p_l13_7c5e0b83ce_61
                                                                            value_94 = value_93 + 1.0
                                                                            local_t2p_l13_7c5e0b83ce_61 = value_94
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
                                                            value_95 = local_t2p_l7_cf2c831fd4_0.get()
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
                                                            value_99 = len(value_98.cells)
                                                            value_100 = int(value_99) & ((1 << 64) - 1)
                                                            value_101 = value_100 > 0
                                                            if value_101:
                                                                with _roots.heap.statement_context:
                                                                    value_102 = local_t2p_l7_cf2c831fd4_0.get()
                                                                    _stmt_stack[-1].append(value_102)
                                                                    if value_102 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_103 = value_102.get()
                                                                    _stmt_stack[-1].append(value_103)
                                                                    value_104 = (value_103._fields[4].get() if value_103._addressed & (1 << 4) else value_103._fields[4])
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = local_t2p_l7_cf2c831fd4_0.get()
                                                                    _stmt_stack[-1].append(value_105)
                                                                    if value_105 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_106 = value_105.get()
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = (value_106._fields[4].get() if value_106._addressed & (1 << 4) else value_106._fields[4])
                                                                    _stmt_stack[-1].append(value_107)
                                                                    if value_107 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_108 = value_107.get()
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = len(value_108.cells)
                                                                    value_110 = int(value_109) & ((1 << 64) - 1)
                                                                    value_111 = value_110 - 1
                                                                    value_112 = int(value_111) & ((1 << 64) - 1)
                                                                    if value_104 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_113 = value_104.get()
                                                                    _stmt_stack[-1].append(value_113)
                                                                    if value_112 < 0 or value_112 > len(value_113.cells):
                                                                        raise PortableFault(1, None)
                                                                    for value_114 in value_113.cells[value_112:]:
                                                                        value_114.clear()
                                                                    del value_113.cells[value_112:]
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                            value_46()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_115():
                                                nonlocal local_t2p_l12_ce5cecb714_34
                                                try:
                                                    value_116 = local_t2p_l12_ce5cecb714_34
                                                    value_117 = value_116 + 1.0
                                                    local_t2p_l12_ce5cecb714_34 = value_117
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_115()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l7_cf2c831fd4_0.get()
                                _stmt_stack[-1].append(value_118)
                                if value_118 is None:
                                    raise PortableFault(1, None)
                                value_119 = value_118.get()
                                _stmt_stack[-1].append(value_119)
                                value_120 = (value_119._fields[6].get() if value_119._addressed & (1 << 6) else value_119._fields[6])
                                _stmt_stack[-1].append(value_120)
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = (value_121._fields[3].get() if value_121._addressed & (1 << 3) else value_121._fields[3])
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l11_3de17e38ad_9
                                if value_123 is None:
                                    raise PortableFault(1, None)
                                value_124 = value_123.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = (value_124._fields[1].get() if value_124._addressed & (1 << 1) else value_124._fields[1])
                                _stmt_stack[-1].append(value_125)
                                if value_122 is None:
                                    raise PortableFault(1, None)
                                value_126 = value_122.invoke(value_125)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_127)
                        _roots.operands[0].append(value_127)
                        return value_127
                    except (_Return, _Thrown) as _stmt_error:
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
                value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_128)
                local_t2p_l14_1e0578a88a_128 = _roots.bind(_Cell(value_128))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_130 = local_t2p_l9_48b1474cb7_2.get()
                value_131 = value_130 == "setToolTip"
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l10_bfb1783f2d_3.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(0.0)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(False)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4b45c86f97(state, value_136, value_137)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l14_1e0578a88a_128.value = value_140
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_141 = local_t2p_l9_48b1474cb7_2.get()
                        value_142 = value_141 == "setImage"
                        value_143 = value_142
                        if not value_142:
                            value_144 = local_t2p_l9_48b1474cb7_2.get()
                            value_145 = value_144 == "setContextMenu"
                            value_143 = value_145
                        if value_143:
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l10_bfb1783f2d_3.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(0.0)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_147, value_148)
                                _stmt_stack[-1].append(value_149)
                                local_t2p_l14_1e0578a88a_128.value = value_149
                            except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l11_3de17e38ad_9
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150.get()
                _stmt_stack[-1].append(value_151)
                value_152 = (value_151._fields[2].get() if value_151._addressed & (1 << 2) else value_151._fields[2])
                if value_152:
                    _stmt_stack.append([])
                    try:
                        value_153 = _Cell("Tray is destroyed")
                        _stmt_stack[-1].append(value_153)
                        value_154 = fn_t2p_rt_electron_tray_ts_error_1995____b0f3732786(state, value_153)
                        _stmt_stack[-1].append(value_154)
                        _roots.operands[0].append(value_154)
                        return value_154
                    except (_Return, _Thrown) as _stmt_error:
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
                value_155 = local_t2p_l9_48b1474cb7_2.get()
                value_156 = value_155 == "setImage"
                if value_156:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_157 = local_t2p_l7_cf2c831fd4_0.get()
                            _stmt_stack[-1].append(value_157)
                            if value_157 is None:
                                raise PortableFault(1, None)
                            value_158 = value_157.get()
                            _stmt_stack[-1].append(value_158)
                            value_159 = (value_158._fields[2].get() if value_158._addressed & (1 << 2) else value_158._fields[2])
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l14_1e0578a88a_128.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, value_160, value_162)
                            _stmt_stack[-1].append(value_163)
                            local_t2p_l15_c11a0aeb31_163 = value_163
                            _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_163)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_165 = local_t2p_l7_cf2c831fd4_0.get()
                            _stmt_stack[-1].append(value_165)
                            if value_165 is None:
                                raise PortableFault(1, None)
                            value_166 = value_165.get()
                            _stmt_stack[-1].append(value_166)
                            value_167 = (value_166._fields[6].get() if value_166._addressed & (1 << 6) else value_166._fields[6])
                            _stmt_stack[-1].append(value_167)
                            if value_167 is None:
                                raise PortableFault(1, None)
                            value_168 = value_167.get()
                            _stmt_stack[-1].append(value_168)
                            value_169 = (value_168._fields[2].get() if value_168._addressed & (1 << 2) else value_168._fields[2])
                            _stmt_stack[-1].append(value_169)
                            value_170 = local_t2p_l9_48b1474cb7_2.get()
                            value_171 = local_t2p_l11_3de17e38ad_9
                            if value_171 is None:
                                raise PortableFault(1, None)
                            value_172 = value_171.get()
                            _stmt_stack[-1].append(value_172)
                            value_173 = (value_172._fields[1].get() if value_172._addressed & (1 << 1) else value_172._fields[1])
                            _stmt_stack[-1].append(value_173)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_174 = local_t2p_l7_cf2c831fd4_0.get()
                                    _stmt_stack[-1].append(value_174)
                                    if value_174 is None:
                                        raise PortableFault(1, None)
                                    value_175 = value_174.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = (value_175._fields[2].get() if value_175._addressed & (1 << 2) else value_175._fields[2])
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = local_t2p_l15_c11a0aeb31_163
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_177, value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _roots.keep(_Vector([value_181], 1))
                                    local_t2p_l16_0ee134e0ea_182 = _roots.bind(_Cell(value_182))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_184 = _roots.keep(local_t2p_l16_0ee134e0ea_182)
                                value_185 = value_184
                            if value_169 is None:
                                raise PortableFault(1, None)
                            value_186 = value_169.invoke(value_170, value_173, value_185)
                            _stmt_stack[-1].append(value_186)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_187)
                            _roots.operands[0].append(value_187)
                            return value_187
                        except (_Return, _Thrown) as _stmt_error:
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
                value_188 = local_t2p_l9_48b1474cb7_2.get()
                value_189 = value_188 == "setToolTip"
                if value_189:
                    _stmt_stack.append([])
                    try:
                        value_190 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_190)
                        if value_190 is None:
                            raise PortableFault(1, None)
                        value_191 = value_190.get()
                        _stmt_stack[-1].append(value_191)
                        value_192 = (value_191._fields[6].get() if value_191._addressed & (1 << 6) else value_191._fields[6])
                        _stmt_stack[-1].append(value_192)
                        if value_192 is None:
                            raise PortableFault(1, None)
                        value_193 = value_192.get()
                        _stmt_stack[-1].append(value_193)
                        value_194 = (value_193._fields[2].get() if value_193._addressed & (1 << 2) else value_193._fields[2])
                        _stmt_stack[-1].append(value_194)
                        value_195 = local_t2p_l9_48b1474cb7_2.get()
                        value_196 = local_t2p_l11_3de17e38ad_9
                        if value_196 is None:
                            raise PortableFault(1, None)
                        value_197 = value_196.get()
                        _stmt_stack[-1].append(value_197)
                        value_198 = (value_197._fields[1].get() if value_197._addressed & (1 << 1) else value_197._fields[1])
                        _stmt_stack[-1].append(value_198)
                        with _roots.heap.scope_context:
                            try:
                                value_199 = local_t2p_l14_1e0578a88a_128.get()
                                value_200 = _Cell(value_199)
                                value_201 = _Vector([value_200], 1)
                                local_t2p_l17_abcbcd630c_201 = _roots.bind(_Cell(value_201))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_203 = _roots.keep(local_t2p_l17_abcbcd630c_201)
                            value_204 = value_203
                        if value_194 is None:
                            raise PortableFault(1, None)
                        value_205 = value_194.invoke(value_195, value_198, value_204)
                        _stmt_stack[-1].append(value_205)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_206)
                        _roots.operands[0].append(value_206)
                        return value_206
                    except (_Return, _Thrown) as _stmt_error:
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
                value_207 = local_t2p_l9_48b1474cb7_2.get()
                value_208 = value_207 == "setContextMenu"
                if value_208:
                    _stmt_stack.append([])
                    try:
                        value_209 = local_t2p_l14_1e0578a88a_128.get()
                        _stmt_stack[-1].append(value_209)
                        value_210 = value_209.tag
                        value_211 = value_210 != 1
                        value_212 = value_211
                        if value_211:
                            value_213 = local_t2p_l7_cf2c831fd4_0.get()
                            _stmt_stack[-1].append(value_213)
                            if value_213 is None:
                                raise PortableFault(1, None)
                            value_214 = value_213.get()
                            _stmt_stack[-1].append(value_214)
                            value_215 = (value_214._fields[3].get() if value_214._addressed & (1 << 3) else value_214._fields[3])
                            _stmt_stack[-1].append(value_215)
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = local_t2p_l14_1e0578a88a_128.get()
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_94fcf8ebe408.fn_t2p_rt_electron_menu_ts_jsElectronMenuIs_135824a993(state, value_216, value_218)
                            value_220 = not (value_219)
                            value_212 = value_220
                        if value_212:
                            _stmt_stack.append([])
                            try:
                                value_221 = _Cell("Must pass Menu or null")
                                _stmt_stack[-1].append(value_221)
                                value_222 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_221)
                                _stmt_stack[-1].append(value_222)
                                _roots.operands[0].append(value_222)
                                return value_222
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_223 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_223)
                        if value_223 is None:
                            raise PortableFault(1, None)
                        value_224 = value_223.get()
                        _stmt_stack[-1].append(value_224)
                        value_225 = (value_224._fields[6].get() if value_224._addressed & (1 << 6) else value_224._fields[6])
                        _stmt_stack[-1].append(value_225)
                        if value_225 is None:
                            raise PortableFault(1, None)
                        value_226 = value_225.get()
                        _stmt_stack[-1].append(value_226)
                        value_227 = (value_226._fields[2].get() if value_226._addressed & (1 << 2) else value_226._fields[2])
                        _stmt_stack[-1].append(value_227)
                        value_228 = local_t2p_l9_48b1474cb7_2.get()
                        value_229 = local_t2p_l11_3de17e38ad_9
                        if value_229 is None:
                            raise PortableFault(1, None)
                        value_230 = value_229.get()
                        _stmt_stack[-1].append(value_230)
                        value_231 = (value_230._fields[1].get() if value_230._addressed & (1 << 1) else value_230._fields[1])
                        _stmt_stack[-1].append(value_231)
                        with _roots.heap.scope_context:
                            try:
                                value_232 = local_t2p_l14_1e0578a88a_128.get()
                                value_233 = _Cell(value_232)
                                value_234 = _Vector([value_233], 1)
                                local_t2p_l18_8601e4b9fd_234 = _roots.bind(_Cell(value_234))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_236 = _roots.keep(local_t2p_l18_8601e4b9fd_234)
                            value_237 = value_236
                        if value_227 is None:
                            raise PortableFault(1, None)
                        value_238 = value_227.invoke(value_228, value_231, value_237)
                        _stmt_stack[-1].append(value_238)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_239 = None
                        try:
                            value_241 = local_t2p_l11_3de17e38ad_9
                            if value_241 is None:
                                raise PortableFault(1, None)
                            value_242 = value_241.get()
                            value_240 = value_242
                        except PortableFault as value_243:
                            value_239 = value_243
                            value_240 = None
                        value_244 = local_t2p_l14_1e0578a88a_128.get()
                        if value_239 is not None:
                            raise value_239
                        value_240._cell(3).value = value_244
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_245)
                        _roots.operands[0].append(value_245)
                        return value_245
                    except (_Return, _Thrown) as _stmt_error:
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
                value_246 = local_t2p_l9_48b1474cb7_2.get()
                value_247 = value_246 == "getBounds"
                if value_247:
                    _stmt_stack.append([])
                    try:
                        value_248 = local_t2p_l7_cf2c831fd4_0.get()
                        _stmt_stack[-1].append(value_248)
                        if value_248 is None:
                            raise PortableFault(1, None)
                        value_249 = value_248.get()
                        _stmt_stack[-1].append(value_249)
                        value_250 = (value_249._fields[6].get() if value_249._addressed & (1 << 6) else value_249._fields[6])
                        _stmt_stack[-1].append(value_250)
                        if value_250 is None:
                            raise PortableFault(1, None)
                        value_251 = value_250.get()
                        _stmt_stack[-1].append(value_251)
                        value_252 = (value_251._fields[2].get() if value_251._addressed & (1 << 2) else value_251._fields[2])
                        _stmt_stack[-1].append(value_252)
                        value_253 = local_t2p_l9_48b1474cb7_2.get()
                        value_254 = local_t2p_l11_3de17e38ad_9
                        if value_254 is None:
                            raise PortableFault(1, None)
                        value_255 = value_254.get()
                        _stmt_stack[-1].append(value_255)
                        value_256 = (value_255._fields[1].get() if value_255._addressed & (1 << 1) else value_255._fields[1])
                        _stmt_stack[-1].append(value_256)
                        with _roots.heap.scope_context:
                            try:
                                value_257 = _Vector([], 0)
                                local_t2p_l19_4c1a73dcb3_257 = _roots.bind(_Cell(value_257))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_259 = _roots.keep(local_t2p_l19_4c1a73dcb3_257)
                            value_260 = value_259
                        if value_252 is None:
                            raise PortableFault(1, None)
                        value_261 = value_252.invoke(value_253, value_256, value_260)
                        _stmt_stack[-1].append(value_261)
                        _roots.operands[0].append(value_261)
                        return value_261
                    except (_Return, _Thrown) as _stmt_error:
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
                value_262 = local_t2p_l9_48b1474cb7_2.get()
                value_263 = value_262 == "getGUID"
                if value_263:
                    _stmt_stack.append([])
                    try:
                        value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                        _stmt_stack[-1].append(value_264)
                        _roots.operands[0].append(value_264)
                        return value_264
                    except (_Return, _Thrown) as _stmt_error:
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
                value_265 = local_t2p_l9_48b1474cb7_2.get()
                value_266 = "t2p: Tray." + value_265
                value_267 = value_266 + " requires its original native value protocol"
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_268)
                _stmt_stack[-1].append(value_269)
                _roots.operands[0].append(value_269)
                return value_269
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
def fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c(state, local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c"
    global _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c, unit_232313f05355, unit_6ec0dbd18efc, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_tray_ts_jsElectronTray_4_d03392aa3c = True
    with state._heap.frame(state, (local_t2p_l20_414de710bd_0, local_t2p_l21_5df930dc86_1, local_t2p_l22_ac72df1520_2, local_t2p_l23_70c7383ef8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l22_ac72df1520_2.get()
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
                local_t2p_l24_80c640f929_11 = value_11
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l24_80c640f929_11
                        value_15 = local_t2p_l20_414de710bd_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l21_5df930dc86_1.get()
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l25_e68f9c066f_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l25_e68f9c066f_17)
                            value_20 = value_19
                        value_21 = _roots.keep(_WeakMap(state._heap))
                        value_22 = fn_t2p_rt_electron_tray_ts_absent_1643____bf09a50d56(state)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l23_70c7383ef8_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsElectronTray_1_8f2cac13c2(value_13, value_14, value_15, value_16, value_20, value_21, value_22, value_23, True))
                        local_t2p_l26_3953cfda15_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l26_3953cfda15_24)
                    value_27 = value_26
                local_t2p_l27_bbe1d21ecf_27 = value_27
                _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = None
                try:
                    value_31 = local_t2p_l27_bbe1d21ecf_27
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_30 = value_32
                except PortableFault as value_33:
                    value_29 = value_33
                    value_30 = None
                value_34 = _Cell("Tray")
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l20_414de710bd_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l24_80c640f929_11
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l27_bbe1d21ecf_27
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture2.get()
                        value_48 = _Cell(value_47)
                        return value_41(value_43, value_46, value_48)
                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03), (state, capture0, capture1, capture2,))
                value_49 = _roots.keep(value_41(value_36, value_38, value_40))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_34, value_50)
                _stmt_stack[-1].append(value_51)
                if value_29 is not None:
                    raise value_29
                value_30._cell(0).value = value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l27_bbe1d21ecf_27
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = (value_53._fields[0].get() if value_53._addressed & (1 << 0) else value_53._fields[0])
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("prototype")
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l24_80c640f929_11
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(False)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_7ca92bb5b2(state, value_55, value_56, value_58, value_59, value_60, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l24_80c640f929_11
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("Tray.prototype")
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l27_bbe1d21ecf_27
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144(state, capture0, _Cell(argument1))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        return value_68(value_70)
                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144), (state, capture0,))
                value_71 = _roots.keep(value_68(value_67))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_8a9c6b7272(state, value_64, value_65, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l27_bbe1d21ecf_27
                _roots.operands[0].append(value_74)
                return value_74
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

def fn_t2p_rt_electron_tray_ts_jsElectronTrayBi_73024a6e88(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayBi_73024a6e88"
    with state._heap.frame(state, (local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l28_fa5f01525c_0.get()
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
                    value_8 = local_t2p_l28_fa5f01525c_0.get()
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    value_7 = value_9
                except PortableFault as value_10:
                    value_6 = value_10
                    value_7 = None
                value_11 = local_t2p_l29_4c5d1997b2_1.get()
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
def fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e"
    global _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e, unit_978244ecfe9e, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_3d1266d72e = True
    with state._heap.frame(state, (local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l30_f4b3324412_0.get()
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
            with _roots.heap.statement_context:
                try:
                    local_t2p_l33_2273933e52_8 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l33_2273933e52_8
                            value_11 = local_t2p_l30_f4b3324412_0.get()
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
                                    value_20 = local_t2p_l30_f4b3324412_0.get()
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = local_t2p_l33_2273933e52_8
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
                                    local_t2p_l34_ff37ecc8ca_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_29 = local_t2p_l34_ff37ecc8ca_27.get()
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l31_c45a39a612_1.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_32, value_34)
                                    value_36 = value_35
                                    if value_35:
                                        value_37 = local_t2p_l34_ff37ecc8ca_27.get()
                                        _stmt_stack[-1].append(value_37)
                                        if value_37 is None:
                                            raise PortableFault(1, None)
                                        value_38 = value_37.get()
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                        value_40 = not (value_39)
                                        value_36 = value_40
                                    if value_36:
                                        def value_41():
                                            nonlocal local_t2p_l33_2273933e52_8
                                            with _roots.heap.statement_context:
                                                value_42 = local_t2p_l30_f4b3324412_0.get()
                                                _stmt_stack[-1].append(value_42)
                                                if value_42 is None:
                                                    raise PortableFault(1, None)
                                                value_43 = value_42.get()
                                                _stmt_stack[-1].append(value_43)
                                                value_44 = (value_43._fields[7].get() if value_43._addressed & (1 << 7) else value_43._fields[7])
                                                _stmt_stack[-1].append(value_44)
                                                if value_44 is None:
                                                    raise PortableFault(1, None)
                                                value_45 = value_44.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = local_t2p_l32_adacdc6612_2.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = local_t2p_l34_ff37ecc8ca_27.get()
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                def value_51(capture0, capture1):
                                                    def invoke():
                                                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc(state, capture0, capture1)
                                                    def clone():
                                                        value_52 = capture0.get()
                                                        value_53 = _Cell(value_52)
                                                        value_54 = capture1.get()
                                                        value_55 = _Cell(value_54)
                                                        return value_51(value_53, value_55)
                                                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc), (state, capture0, capture1,))
                                                value_56 = _roots.keep(value_51(value_48, value_50))
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_57 = value_46.invoke(value_56)
                                                _stmt_stack[-1].append(value_57)
                                                raise _Return(value_57)
                                        value_41()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_58 = local_t2p_l33_2273933e52_8
                                value_59 = value_58 + 1.0
                                local_t2p_l33_2273933e52_8 = value_59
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
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

def fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, local_t2p_l35_b2aa569bbd_0):
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4"
    with state._heap.frame(state, (local_t2p_l35_b2aa569bbd_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l35_b2aa569bbd_0.get()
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
                    value_10 = local_t2p_l35_b2aa569bbd_0.get()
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
                value_13 = local_t2p_l35_b2aa569bbd_0.get()
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                value_15 = (value_14._fields[6].get() if value_14._addressed & (1 << 6) else value_14._fields[6])
                local_t2p_l36_817f2a98e4_15 = value_15
                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_15)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = None
                try:
                    value_19 = local_t2p_l35_b2aa569bbd_0.get()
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
                    value_25 = local_t2p_l35_b2aa569bbd_0.get()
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
                        local_t2p_l37_91a9f6584d_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l37_91a9f6584d_28)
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
                    value_34 = local_t2p_l35_b2aa569bbd_0.get()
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
                value_38 = local_t2p_l36_817f2a98e4_15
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

def fn_t2p_rt_electron_tray_ts_jsElectronTrayRe_fb55d53d53(state, local_t2p_l38_1ba6fabe56_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_jsElectronTrayRe_fb55d53d53"
    with state._heap.frame(state, (local_t2p_l38_1ba6fabe56_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l38_1ba6fabe56_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = fn_t2p_rt_electron_tray_ts_jsElectronTrayDe_dbafe8c7d4(state, value_3)
                _stmt_stack[-1].append(value_4)
                local_t2p_l39_f5e4bdac94_4 = value_4
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l39_f5e4bdac94_4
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_17_af7cfdb1fb"
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2,)) as _roots:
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91(state, local_t2p_l43_afdf41e8b9_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_18_243437cc91"
    with state._heap.frame(state, (local_t2p_l43_afdf41e8b9_0,)) as _roots:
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
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, local_t2p_l48_6e13c3f6c3_4):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03"
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03, unit_232313f05355, unit_6ec0dbd18efc, unit_8a4da01f0481, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        from pcc_electron.runtime.units.runtime_source import electron_native_image_f7016707c9 as unit_8a4da01f0481
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_44_25ca8ceb03 = True
    with state._heap.frame(state, (local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, local_t2p_l48_6e13c3f6c3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l46_1d7e83e9bb_2.get()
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
                value_9 = local_t2p_l48_6e13c3f6c3_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(0.0)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_4245fe8efc(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l49_dfa465f779_12 = value_12
                _roots.scopes[-1].append(local_t2p_l49_dfa465f779_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l46_1d7e83e9bb_2.get()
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
                value_23 = local_t2p_l48_6e13c3f6c3_4.get()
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
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_29)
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
                value_31 = local_t2p_l46_1d7e83e9bb_2.get()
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
                local_t2p_l50_a93244f920_36 = value_36
                _roots.scopes[-1].append(local_t2p_l50_a93244f920_36)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l51_495981ac44_37 = False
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
                                value_41 = local_t2p_l44_98e87f3811_0.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l49_dfa465f779_12
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_ea9c34a266(state, value_42, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l52_4223434bf1_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l52_4223434bf1_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l46_1d7e83e9bb_2.get()
                                _stmt_stack[-1].append(value_47)
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                                _stmt_stack[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = (value_50._fields[2].get() if value_50._addressed & (1 << 2) else value_50._fields[2])
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l50_a93244f920_36
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_53 = local_t2p_l44_98e87f3811_0.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l52_4223434bf1_45
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = unit_8a4da01f0481.fn_t2p_rt_electron_native_image_ts_jsElectr_45c0379e57(state, value_54, value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _roots.keep(_Vector([value_58], 1))
                                        local_t2p_l53_5fc9cb59f5_59 = _roots.bind(_Cell(value_59))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_61 = _roots.keep(local_t2p_l53_5fc9cb59f5_59)
                                    value_62 = value_61
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_51.invoke("setImage", value_52, value_62)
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
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l45_43479e4ff3_1.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_65, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l54_0591951947_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l54_0591951947_70)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l54_0591951947_70
                                value_73 = value_72.tag
                                value_74 = value_73 == 7
                                if value_74:
                                    try:
                                        value_75 = None
                                        try:
                                            value_77 = local_t2p_l54_0591951947_70
                                            if value_77.tag != 7:
                                                raise PortableFault(1, None)
                                            value_78 = value_77._read(0)
                                            if value_78 is None:
                                                raise PortableFault(1, None)
                                            value_79 = value_78.get()
                                            value_76 = value_79
                                        except PortableFault as value_80:
                                            value_75 = value_80
                                            value_76 = None
                                        if value_75 is not None:
                                            raise value_75
                                        value_76._cell(9).value = True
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
                                        value_81 = local_t2p_l54_0591951947_70
                                        value_82 = local_t2p_l50_a93244f920_36
                                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsNull_15725____3ddb6c8baf(state)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _roots.keep(Type_t2p_rt_electron_tray_ts_JsTraySlot_1239__55abaa9431(value_81, value_82, False, value_83))
                                        local_t2p_l55_88de113ff7_84 = _roots.bind(_Cell(value_84))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_86 = _roots.keep(local_t2p_l55_88de113ff7_84)
                                    value_87 = value_86
                                local_t2p_l56_3eec12e389_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l46_1d7e83e9bb_2.get()
                                _stmt_stack[-1].append(value_89)
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = (value_90._fields[4].get() if value_90._addressed & (1 << 4) else value_90._fields[4])
                                _stmt_stack[-1].append(value_91)
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l56_3eec12e389_87
                                value_94 = value_92.capacity
                                try:
                                    value_92.cells.append(_Cell(value_93))
                                    value_95 = len(value_92.cells)
                                    value_92.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                    if value_92.capacity != value_94:
                                        value_92.owner = object()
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
                                value_96 = local_t2p_l54_0591951947_70
                                value_97 = value_96.tag
                                value_98 = value_97 == 7
                                if value_98:
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = local_t2p_l46_1d7e83e9bb_2.get()
                                        _stmt_stack[-1].append(value_99)
                                        if value_99 is None:
                                            raise PortableFault(1, None)
                                        value_100 = value_99.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = (value_100._fields[5].get() if value_100._addressed & (1 << 5) else value_100._fields[5])
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = local_t2p_l54_0591951947_70
                                        if value_102.tag != 7:
                                            raise PortableFault(1, None)
                                        value_103 = value_102._read(0)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = local_t2p_l56_3eec12e389_87
                                        if not isinstance(value_101, _WeakMap):
                                            raise PortableFault(1, "t2p: invalid weak-table handle")
                                        value_101.check(state._heap, value_103, 1, "t2p: invalid weak-table handle")
                                        value_101.set_entry(value_103, value_104)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l51_495981ac44_37 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l54_0591951947_70
                                raise _Return(value_105)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_106 = local_t2p_l51_495981ac44_37
                                value_107 = not (value_106)
                                if value_107:
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = local_t2p_l46_1d7e83e9bb_2.get()
                                        _stmt_stack[-1].append(value_108)
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = (value_109._fields[6].get() if value_109._addressed & (1 << 6) else value_109._fields[6])
                                        _stmt_stack[-1].append(value_110)
                                        if value_110 is None:
                                            raise PortableFault(1, None)
                                        value_111 = value_110.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = (value_111._fields[3].get() if value_111._addressed & (1 << 3) else value_111._fields[3])
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = local_t2p_l50_a93244f920_36
                                        if value_112 is None:
                                            raise PortableFault(1, None)
                                        value_114 = value_112.invoke(value_113)
                                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1(state, local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1"
    with state._heap.frame(state, (local_t2p_l57_b6d032597d_0, local_t2p_l58_6c79e4146d_1, local_t2p_l59_1390630493_2, local_t2p_l60_9f8a8b22eb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l57_b6d032597d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l59_1390630493_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l58_6c79e4146d_1.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l60_9f8a8b22eb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_electron_tray_ts_invoke_2529____46a3747987(state, value_6, value_8, value_10, value_12)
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

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144 = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144(state, local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144"
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144, unit_6ec0dbd18efc
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144:
        from pcc_electron.runtime.units.runtime_source import electron_native_values_d8bf88a6be as unit_6ec0dbd18efc
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_53_860fda3144 = True
    with state._heap.frame(state, (local_t2p_l61_2f58a2b6a6_0, local_t2p_l62_b3013a9588_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l62_b3013a9588_1.get()
                value_4 = value_3 == "constructor"
                if value_4:
                    value_6 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                    _stmt_stack[-1].append(value_8)
                    value_5 = value_8
                else:
                    value_9 = local_t2p_l62_b3013a9588_1.get()
                    value_10 = "Tray.prototype." + value_9
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = local_t2p_l61_2f58a2b6a6_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = local_t2p_l62_b3013a9588_1.get()
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    def value_16(capture0, capture1):
                        def invoke(argument2, argument3):
                            return fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                        def clone():
                            value_17 = capture0.get()
                            value_18 = _Cell(value_17)
                            value_19 = capture1.get()
                            value_20 = _Cell(value_19)
                            return value_16(value_18, value_20)
                        return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_54_8db1f269e1), (state, capture0, capture1,))
                    value_21 = _roots.keep(value_16(value_13, value_15))
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_6ec0dbd18efc.fn_t2p_rt_electron_native_values_ts_jsDeskt_075c670f1b(state, value_11, value_22)
                    _stmt_stack[-1].append(value_23)
                    value_5 = value_23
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df(state, local_t2p_l63_db453540ac_0):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l63_db453540ac_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l63_db453540ac_0, _leaf_result))

_linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc = False
def fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1):
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc"
    global _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc, unit_9255054cf04b
    if not _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc:
        from pcc_node_runtime.runtime.units.runtime_source.node24_events_90811cbe3c.functions import part_9 as unit_9255054cf04b
        _linked_fn_t2p_rt_electron_tray_ts_t2p_static_fn_59_7259104edc = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l65_f9c133897b_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("emit")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10(capture0):
                    def invoke():
                        return fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df(state, capture0)
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        return value_10(value_12)
                    return _Function(fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df, invoke, clone, state._function_code(fn_t2p_rt_electron_tray_ts_t2p_static_fn_60_c35f98b9df), (state, capture0,))
                value_13 = _roots.keep(value_10(value_9))
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("native tray.emit")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_9255054cf04b.fn_t2p_rt_node24_events_ts_jsEmitterInvoke__bf40f9527c(state, value_6, value_7, value_14, value_15)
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

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3(state) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_61_43f4ed8cd3"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5(state, local_t2p_l66_5e235f308e_0) -> None:
    "Generated function: fn_t2p_rt_electron_tray_ts_t2p_static_fn_62_e91f65f7e5"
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
